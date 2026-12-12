"""FASE 0 — testes horarios: boias NDBC, ciclones oficiais e alertas CAP.

Os alertas CAP servem SO para validacao futura (nunca geram evento).
Para cada fonte registra: status HTTP, tamanho, tempo de resposta e uma
contagem simples do conteudo. Nao detecta eventos.
"""
import json
from datetime import timedelta
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from comum import (agora, anexar_jsonl, baixar, descomprimir_se_gzip, iso, mediana, regiao,  # noqa: E402
                   sem_conteudo)


def txt(r):
    return descomprimir_se_gzip(r["conteudo"]).decode("utf-8", "replace")


def p_ndbc(r):
    linhas = [l for l in txt(r).splitlines() if l.strip()]
    cab = linhas[0].lstrip("#").split()
    dados = [l.split() for l in linhas if not l.startswith("#")]
    ix = {c: i for i, c in enumerate(cab)}
    t0 = agora()
    idades, com_onda, com_rajada, regs, lista = [], 0, 0, {}, []
    for d in dados:
        try:
            from datetime import datetime, timezone
            dt = datetime(int(d[ix["YYYY"]]), int(d[ix["MM"]]), int(d[ix["DD"]]), int(d[ix["hh"]]), int(d[ix["mm"]]), tzinfo=timezone.utc)
            idades.append((t0 - dt).total_seconds() / 60)
            if d[ix["WVHT"]] != "MM":
                com_onda += 1
            if d[ix["GST"]] != "MM":
                com_rajada += 1
            la, lo = float(d[ix["LAT"]]), float(d[ix["LON"]])
            rg = regiao(la, lo)
            regs[rg] = regs.get(rg, 0) + 1
            lista.append([d[ix["STN"]], la, lo, d[ix["WVHT"]] != "MM"])
        except (KeyError, ValueError, IndexError):
            continue
    recentes = sum(1 for i in idades if i <= 180)
    return {"estacoes": len(dados), "com_onda": com_onda, "com_rajada": com_rajada,
            "ate_3h": recentes, "idade_med_min": round(mediana(idades), 0) if idades else None, "por_regiao": regs,
            "_lista": lista}


def p_json_lista(chave=None):
    def f(r):
        d = json.loads(txt(r))
        if chave:
            d = d.get(chave, [])
        return {"itens": len(d) if isinstance(d, (list, dict)) else None}
    return f


def p_nhc(r):
    d = json.loads(txt(r))
    st = d.get("activeStorms", [])
    return {"sistemas_ativos": len(st), "nomes": [s.get("name") for s in st][:10]}


def p_rss(r):
    t = txt(r)
    return {"itens": len(re.findall(r"<item[ >]", t)) or len(re.findall(r"<entry[ >]", t)),
            "titulos": [re.sub(r"\s+", " ", x)[:80] for x in re.findall(r"<title>(.*?)</title>", t, re.S)[1:6]]}


def p_ibtracs(r):
    linhas = txt(r).splitlines()
    cab = linhas[0].split(",")
    i_sid, i_t, i_nome, i_bacia = cab.index("SID"), cab.index("ISO_TIME"), cab.index("NAME"), cab.index("BASIN")
    sids, ult = {}, None
    for l in linhas[2:]:
        c = l.split(",")
        if len(c) <= i_t:
            continue
        sids[c[i_sid]] = (c[i_nome], c[i_bacia])
        ult = max(ult or c[i_t], c[i_t])
    return {"sistemas": len(sids), "ultimo_registro": ult, "amostra": list(sids.values())[-8:]}


def p_nws(r):
    d = json.loads(txt(r))
    ev = {}
    for f in d.get("features", []):
        e = (f.get("properties") or {}).get("event", "?")
        ev[e] = ev.get(e, 0) + 1
    interesse = {k: v for k, v in ev.items() if re.search(r"Heat|Cold|Freeze|Blizzard|Snow|Wind|Flood|Hurricane|Tropical|Ice", k)}
    return {"alertas": len(d.get("features", [])), "tipos": len(ev), "de_interesse": interesse}


def p_meteoalarm(r):
    d = json.loads(txt(r))
    w = d.get("warnings", d if isinstance(d, list) else [])
    return {"alertas": len(w)}


def p_usgs(r):
    d = json.loads(txt(r))
    fs = d.get("features", [])
    m7 = [f["properties"] for f in fs if (f["properties"].get("mag") or 0) >= 7.0]
    expl = [f["properties"] for f in fs if "explosion" in (f["properties"].get("type") or "")]
    return {"eventos": len(fs), "m7": len(m7), "m7_lista": [(p.get("mag"), p.get("place"), p.get("status"), p.get("tsunami")) for p in m7][:5],
            "tipos": sorted({f["properties"].get("type") for f in fs}), "explosoes": len(expl),
            "gerado": d.get("metadata", {}).get("generated"),
            "evento_mais_recente_min": round((agora().timestamp() * 1000 - max(f["properties"].get("time") or 0 for f in fs)) / 60000, 1) if fs else None}


def p_vulc(r):
    d = json.loads(txt(r))
    return {"chaves": list(d)[:10] if isinstance(d, dict) else None,
            "itens": len(d) if isinstance(d, list) else None}


def p_ftp_lista(r):
    t = txt(r)
    nomes = re.findall(r"(ID[A-Z]\d{5}\.\w+)", t)
    return {"arquivos": len(nomes), "amostra": sorted(set(nomes))[:12]}


def p_status(r):
    return {}


FONTES = [
    ("boias", "NDBC latest_obs", "https://www.ndbc.noaa.gov/data/latest_obs/latest_obs.txt", p_ndbc, {}),
    ("ciclones", "NHC CurrentStorms", "https://www.nhc.noaa.gov/CurrentStorms.json", p_nhc, {}),
    ("ciclones", "JTWC RSS", "https://www.metoc.navy.mil/jtwc/rss/jtwc.rss", p_rss, {}),
    ("ciclones", "JMA bosai targetTc", "https://www.jma.go.jp/bosai/typhoon/data/targetTc.json", p_json_lista(), {}),
    ("ciclones", "IBTrACS ACTIVE", "https://www.ncei.noaa.gov/data/international-best-track-archive-for-climate-stewardship-ibtracs/v04r01/access/csv/ibtracs.ACTIVE.list.v04r01.csv", p_ibtracs, {}),
    ("ciclones", "IMD RSMC Nova Delhi", "https://rsmcnewdelhi.imd.gov.in/", p_status, {}),
    ("ciclones", "Meteo-France La Reuniao", "https://meteofrance.re/fr/cyclone", p_status, {}),
    ("ciclones", "BoM ciclones", "https://www.bom.gov.au/cyclone/", p_status, {}),
    ("ciclones", "Fiji Met", "https://www.met.gov.fj/", p_status, {}),
    ("ciclones", "Marinha do Brasil CHM", "https://www.marinha.mil.br/chm/", p_status, {}),
    ("ciclones", "BoM FTP anonimo oficial (produtos fwo)", "ftp://ftp.bom.gov.au/anon/gen/fwo/", p_ftp_lista, {}),
    ("planetario", "USGS M4.0+ 30 dias (FDSN)", "USGS_FDSN", p_usgs, {}),
    ("planetario", "USGS feed 1 h (latencia)", "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_hour.geojson", p_usgs, {}),
    ("planetario", "PTWC Atom (tsunami.gov)", "https://www.tsunami.gov/events/xml/PHEBAtom.xml", p_rss, {}),
    ("planetario", "NTWC Atom (tsunami.gov)", "https://www.tsunami.gov/events/xml/PAAQAtom.xml", p_rss, {}),
    ("planetario", "Coletor proprio vulcoes.json", "https://raw.githubusercontent.com/paulofloripa2006-cloud/vista-da-terra-vulcoes/main/data/vulcoes.json", p_vulc, {}),
    ("planetario", "Coletor proprio VAAC (vaac-data)", "https://raw.githubusercontent.com/paulofloripa2006-cloud/vista-da-terra-vulcoes/vaac-data/vaac_experimental.json", p_vulc, {}),
    ("cap", "NWS EUA (CAP)", "https://api.weather.gov/alerts/active", p_nws, {"Accept": "application/geo+json"}),
    ("cap", "Meteoalarm Alemanha (CAP)", "https://feeds.meteoalarm.org/api/v1/warnings/feeds-germany", p_meteoalarm, {}),
    ("cap", "INMET Alert-AS (RSS)", "https://apiprevmet3.inmet.gov.br/avisos/rss", p_rss, {}),
    ("cap", "WMO SWIC (json)", "https://severeweather.wmo.int/v2/json/wmo_all.json", p_json_lista(), {}),
]


def main(dirdados):
    t0 = agora()
    out = {"utc": iso(t0), "fontes": []}
    for grupo, nome, url, parser, hdr in FONTES:
        if url == "USGS_FDSN":
            ini = (t0 - timedelta(days=30)).strftime("%Y-%m-%d")
            url = ("https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&minmagnitude=4"
                   "&starttime=%s&orderby=time" % ini)
        r = baixar(url, timeout=60, headers=hdr)
        item = {"grupo": grupo, "nome": nome}
        item.update(sem_conteudo(r))
        if r["status"] == 200 and r["conteudo"]:
            try:
                item["info"] = parser(r)
                item["ok"] = True
            except Exception as e:  # noqa: BLE001
                item["ok"] = False
                item["erro_leitura"] = "%s: %s" % (type(e).__name__, str(e)[:150])
        else:
            item["ok"] = False
        info = item.get("info")
        if isinstance(info, dict) and "_lista" in info:
            from comum import gravar_json
            gravar_json(os.path.join(dirdados, "estado", "ndbc_boias.json"), {"utc": iso(t0), "boias": info.pop("_lista")})
        out["fontes"].append(item)
        print("%-28s %s %s" % (nome, r["status"], r.get("erro") or ""))
    anexar_jsonl(os.path.join(dirdados, "logs", "horario", t0.strftime("%Y-%m-%d") + ".jsonl"), out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "dados"))
