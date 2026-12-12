"""FASE 0 — teste do METAR/SPECI global (NOAA Aviation Weather Center).

Mede: estacoes distintas, cobertura por regiao, intervalo real entre
relatorios, latencia (1a vez que a observacao aparece no cache menos o
horario da observacao, resolucao = intervalo do agendamento), SPECI,
rajadas, neve, temperatura valida e atraso do agendamento do GitHub.
Nao detecta eventos.
"""
import csv
import io
import os
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(__file__))
from comum import (agora, anexar_jsonl, baixar, descomprimir_se_gzip, gravar_json, iso,  # noqa: E402
                   ler_json, mediana, parse_iso, percentil, regiao, sem_conteudo)

FONTES = [
    ("csv", "https://aviationweather.gov/data/cache/metars.cache.csv.gz"),
    ("xml", "https://aviationweather.gov/data/cache/metars.cache.xml.gz"),
]
FAIXAS_INTERVALO = [(0, 20, "<20min"), (20, 40, "20-40"), (40, 70, "40-70"), (70, 130, "70-130"), (130, 10**9, ">130")]


def num(x):
    try:
        if x is None or x == "":
            return None
        return float(x)
    except ValueError:
        return None


def ler_csv(texto):
    linhas = texto.splitlines()
    ini = next((i for i, l in enumerate(linhas) if l.startswith("raw_text")), None)
    if ini is None:
        raise ValueError("cabecalho raw_text nao encontrado no CSV")
    leitor = csv.DictReader(io.StringIO("\n".join(linhas[ini:])))
    for r in leitor:
        yield {
            "id": r.get("station_id"), "t": r.get("observation_time"),
            "lat": num(r.get("latitude")), "lon": num(r.get("longitude")),
            "elev": num(r.get("elevation_m")), "temp": num(r.get("temp_c")),
            "gust": num(r.get("wind_gust_kt")), "wx": r.get("wx_string") or "",
            "tipo": (r.get("metar_type") or "").upper(),
            "pcp": any(num(r.get(k)) is not None for k in ("precip_in", "pcp3hr_in", "pcp6hr_in", "pcp24hr_in")),
            "snow_in": num(r.get("snow_in")),
        }


def ler_xml(texto):
    raiz = ET.fromstring(texto)
    for m in raiz.iter("METAR"):
        g = lambda k: (m.findtext(k) or "")  # noqa: E731
        yield {
            "id": g("station_id"), "t": g("observation_time"), "lat": num(g("latitude")), "lon": num(g("longitude")),
            "elev": num(g("elevation_m")), "temp": num(g("temp_c")), "gust": num(g("wind_gust_kt")),
            "wx": g("wx_string"), "tipo": g("metar_type").upper(),
            "pcp": any(num(g(k)) is not None for k in ("precip_in", "pcp3hr_in", "pcp6hr_in", "pcp24hr_in")),
            "snow_in": num(g("snow_in")),
        }


def tem_chuva(wx):
    # RA, DZ, SHRA, TSRA, FZRA, FZDZ, UP (precipitacao desconhecida)
    return any(("RA" in t or "DZ" in t or t.lstrip("+-") == "UP") for t in wx.split())


def tem_neve(wx):
    # SN, SHSN, +SN, -SN; exclui so neve soprada (BLSN/DRSN) sem precipitacao
    toks = wx.split()
    return any(("SN" in t and not t.startswith(("BL", "DR"))) or t.endswith("SG") for t in toks)


def main(dirdados):
    t0 = agora()
    agendado_min = (t0.minute // 15) * 15
    atraso_cron = (t0.minute - agendado_min) + t0.second / 60.0
    tentativas, linhas, formato = [], None, None
    for fmt, url in FONTES:
        r = baixar(url, timeout=90)
        tentativas.append(sem_conteudo(r))
        if r["status"] == 200 and r["bytes"] > 1000:
            try:
                texto = descomprimir_se_gzip(r["conteudo"]).decode("utf-8", "replace")
                linhas = list(ler_csv(texto) if fmt == "csv" else ler_xml(texto))
                formato = fmt
                break
            except Exception as e:  # noqa: BLE001
                tentativas[-1]["erro_leitura"] = "%s: %s" % (type(e).__name__, str(e)[:200])
    dia = t0.strftime("%Y-%m-%d")
    reg_path = os.path.join(dirdados, "estado", "metar_estacoes.json")
    reg = ler_json(reg_path, {})
    resumo = {"utc": iso(t0), "atraso_cron_min": round(atraso_cron, 1), "tentativas": tentativas, "formato": formato}
    if linhas is None:
        resumo["ok"] = False
        anexar_jsonl(os.path.join(dirdados, "logs", "metar", dia + ".jsonl"), resumo)
        print("METAR: falha em todas as fontes")
        return 1

    unicos = {}
    for l in linhas:
        if not l["id"]:
            continue
        dt = parse_iso(l["t"])
        if dt is None:
            continue
        l["dt"] = dt
        k = (l["id"], dt)
        unicos.setdefault(k, l)
    estacoes = {}
    for (sid, dt), l in unicos.items():
        if sid not in estacoes or dt > estacoes[sid]["dt"]:
            estacoes[sid] = l

    novas, latencias, idades = 0, [], []
    for (sid, dt), l in sorted(unicos.items(), key=lambda kv: kv[0][1]):
        e = reg.get(sid)
        ultimo = parse_iso(e["ult"]) if e else None
        if e is None:
            reg[sid] = e = {"lat": l["lat"], "lon": l["lon"], "elev": l["elev"], "ult": iso(dt),
                            "prim_visto": iso(t0), "n": 1, "speci": 0, "rajada": 0, "neve": 0, "temp_ok": 0,
                            "pcp": 0, "chuva_wx": 0, "wx_presente": 0, "int": {}}
            # primeira vez que vemos a estacao: sem latencia (carga inicial)
        elif dt > ultimo:
            novas += 1
            lat_min = (t0 - dt).total_seconds() / 60.0
            if 0 <= lat_min < 24 * 60:
                latencias.append(lat_min)
            intervalo = (dt - ultimo).total_seconds() / 60.0
            for a, b, nome in FAIXAS_INTERVALO:
                if a <= intervalo < b:
                    e["int"][nome] = e["int"].get(nome, 0) + 1
                    break
            e["ult"] = iso(dt)
            e["n"] += 1
        else:
            continue
        e["speci"] += 1 if l["tipo"] == "SPECI" else 0
        e["rajada"] += 1 if (l["gust"] or 0) > 0 else 0
        e["neve"] += 1 if tem_neve(l["wx"]) else 0
        e["temp_ok"] += 1 if l["temp"] is not None else 0
        e["pcp"] += 1 if l["pcp"] else 0
        e["chuva_wx"] = e.get("chuva_wx", 0) + (1 if tem_chuva(l["wx"]) else 0)
        e["wx_presente"] = e.get("wx_presente", 0) + (1 if l["wx"].strip() else 0)

    for sid, l in estacoes.items():
        idades.append((t0 - l["dt"]).total_seconds() / 60.0)

    # poda: estacoes sem relatorio ha mais de 3 dias
    limite = (t0.timestamp() - 3 * 86400)
    for sid in [s for s, e in reg.items() if parse_iso(e["ult"]).timestamp() < limite]:
        del reg[sid]

    por_regiao = {}
    for l in estacoes.values():
        rg = regiao(l["lat"], l["lon"])
        por_regiao[rg] = por_regiao.get(rg, 0) + 1
    resumo.update({
        "ok": True,
        "linhas": len(linhas), "obs_unicas": len(unicos), "estacoes": len(estacoes),
        "com_temp": sum(1 for l in estacoes.values() if l["temp"] is not None),
        "com_rajada": sum(1 for l in estacoes.values() if (l["gust"] or 0) > 0),
        "com_neve": sum(1 for l in estacoes.values() if tem_neve(l["wx"])),
        "speci": sum(1 for l in estacoes.values() if l["tipo"] == "SPECI"),
        "com_precip": sum(1 for l in estacoes.values() if l["pcp"]),
        "com_chuva_no_tempo_presente": sum(1 for l in estacoes.values() if tem_chuva(l["wx"])),
        "com_qualquer_tempo_presente": sum(1 for l in estacoes.values() if l["wx"].strip()),
        "novas_obs": novas,
        "latencia_med_min": round(mediana(latencias), 1) if latencias else None,
        "latencia_p90_min": round(percentil(latencias, 90), 1) if latencias else None,
        "idade_med_min": round(mediana(idades), 1) if idades else None,
        "idade_p90_min": round(percentil(idades, 90), 1) if idades else None,
        "por_regiao": por_regiao,
        "registro_estacoes": len(reg),
    })
    anexar_jsonl(os.path.join(dirdados, "logs", "metar", dia + ".jsonl"), resumo)
    gravar_json(reg_path, reg, linha_por_chave=True)
    print("METAR ok: %d estacoes, %d novas obs, latencia mediana %s min" % (
        resumo["estacoes"], novas, resumo["latencia_med_min"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "dados"))
