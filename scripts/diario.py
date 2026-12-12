"""FASE 0 — testes diarios: OISST, Coral Reef Watch, GHCNd/GHCNh e IMERG.

- OISST/CRW: ultimo arquivo disponivel e atraso em dias.
- GHCNd: quantas estacoes ativas (METAR/WIS2 vistos pela Fase 0) tem serie
  diaria longa a ate 10 km, e cobertura REAL de TMAX/TMIN em 1991-2020
  numa amostra de estacoes (viabilidade da climatologia).
- GHCNh: acesso a lista de estacoes e aos arquivos por estacao.
- IMERG Early/Final: acesso (exige conta NASA Earthdata; token opcional no
  segredo EARTHDATA_TOKEN) e atraso do arquivo mais recente.
Nao detecta eventos.
"""
import csv
import io
import math
import os
import random
import re
import sys
from datetime import timedelta

sys.path.insert(0, os.path.dirname(__file__))
from comum import (agora, anexar_jsonl, baixar, descomprimir_se_gzip, iso, ler_json, mediana,  # noqa: E402
                   percentil, sem_conteudo)

OISST = "https://www.ncei.noaa.gov/data/sea-surface-temperature-optimum-interpolation/v2.1/access/avhrr/"
CRWS = [
    "https://www.star.nesdis.noaa.gov/pub/sod/mecb/crw/data/5km/v3.1_op/nc/v1.0/daily/ssta/{Y}/ct5km_ssta_v3.1_{Y}{M}{D}.nc",
    "https://coralreefwatch.noaa.gov/product/5km/v3.1_op/nc/v1.0/daily/ssta/{Y}/ct5km_ssta_v3.1_{Y}{M}{D}.nc",
]
CRW_ERDDAP = "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D"
GHCND_BASES = ["https://noaa-ghcn-pds.s3.amazonaws.com/", "https://www.ncei.noaa.gov/pub/data/ghcn/daily/"]
GHCNH_TESTES = [
    "https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt",
    "https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv",
    "https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/",
    "https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html",
]
IMERG_E = "https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/"
IMERG_F = "https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/"
PPS_NRT = "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/"


def txt(r):
    return descomprimir_se_gzip(r["conteudo"]).decode("utf-8", "replace")


def teste_oisst(t0):
    res = {"tentativas": []}
    datas = []
    for meses_atras in (0, 1):
        d = (t0.replace(day=1) - timedelta(days=1)) if meses_atras else t0
        url = OISST + d.strftime("%Y%m") + "/"
        r = baixar(url, timeout=60)
        res["tentativas"].append(sem_conteudo(r))
        if r["status"] == 200:
            for m in re.finditer(r"oisst-avhrr-v02r01\.(\d{8})(_preliminary)?\.nc", txt(r)):
                datas.append((m.group(1), bool(m.group(2))))
    if datas:
        ult = max(datas)
        dt = ult[0]
        atraso = (t0.date() - t0.date().replace(year=int(dt[:4]), month=int(dt[4:6]), day=int(dt[6:]))).days
        res.update({"ok": True, "ultimo": dt, "preliminar": ult[1], "atraso_dias": atraso})
        nome = "oisst-avhrr-v02r01.%s%s.nc" % (dt, "_preliminary" if ult[1] else "")
        h = baixar(OISST + dt[:6] + "/" + nome, metodo="HEAD", timeout=60)
        res["tamanho_bytes"] = h.get("content_length")
    else:
        res["ok"] = False
    return res


def teste_crw(t0):
    res = {"tentativas": [], "ok": False}
    for base in CRWS:
        for k in range(0, 7):
            d = t0 - timedelta(days=k)
            url = base.format(Y=d.strftime("%Y"), M=d.strftime("%m"), D=d.strftime("%d"))
            r = baixar(url, metodo="HEAD", timeout=60)
            res["tentativas"].append({"url": url, "status": r["status"], "erro": r["erro"]})
            if r["status"] == 200:
                res.update({"ok": True, "via": url.split("/")[2], "ultimo": d.strftime("%Y%m%d"), "atraso_dias": k,
                            "tamanho_bytes": r.get("content_length")})
                break
        if res["ok"]:
            break
    r = baixar(CRW_ERDDAP, timeout=90)
    item = {"url": CRW_ERDDAP, "status": r["status"], "erro": r["erro"]}
    if r["status"] == 200:
        m = re.search(r'"(\d{4}-\d{2}-\d{2})T', txt(r))
        item["ultimo"] = m.group(1) if m else None
    res["erddap_coastwatch"] = item
    return res


def dist_km(a, b, c, d):
    p = math.pi / 180
    x = (d - b) * p * math.cos((a + c) * p / 2)
    y = (c - a) * p
    return 6371 * math.hypot(x, y)


def teste_ghcnd(t0, dirdados):
    res = {"tentativas": []}
    est_txt = inv_txt = base_ok = None
    for base in GHCND_BASES:
        r1 = baixar(base + "ghcnd-stations.txt", timeout=180)
        r2 = baixar(base + "ghcnd-inventory.txt", timeout=180)
        res["tentativas"] += [sem_conteudo(r1), sem_conteudo(r2)]
        if r1["status"] == 200 and r2["status"] == 200:
            est_txt, inv_txt, base_ok = txt(r1), txt(r2), base
            break
    if not est_txt:
        res["ok"] = False
        return res
    coords, elev, wmo = {}, {}, {}
    for l in est_txt.splitlines():
        try:
            coords[l[0:11]] = (float(l[12:20]), float(l[21:30]))
            elev[l[0:11]] = float(l[31:37])
            w = l[80:85].strip()
            if w:
                wmo[w] = l[0:11]
        except ValueError:
            continue
    elems = {}
    for l in inv_txt.splitlines():
        p = l.split()
        if len(p) < 6 or p[3] not in ("TMAX", "TMIN", "PRCP", "SNWD"):
            continue
        elems.setdefault(p[0], {})[p[3]] = (int(p[4]), int(p[5]))
    ano = t0.year
    longas = {s for s, e in elems.items()
              if all(k in e and e[k][0] <= 1991 and e[k][1] >= ano - 1 for k in ("TMAX", "TMIN"))}
    # indice espacial 1 grau
    grade = {}
    for s in longas:
        la, lo = coords.get(s, (None, None))
        if la is None:
            continue
        grade.setdefault((int(math.floor(la)), int(math.floor(lo))), []).append(s)

    def mais_proxima(la, lo):
        melhor = None
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                for s in grade.get((int(math.floor(la)) + di, int(math.floor(lo)) + dj), []):
                    d = dist_km(la, lo, *coords[s])
                    if d <= 10 and (melhor is None or d < melhor[1]):
                        melhor = (s, d)
        return melhor

    casam = {}
    for nome in ("metar", "wis2"):
        reg = ler_json(os.path.join(dirdados, "estado", nome + "_estacoes.json"), {})
        tot = com = por_wmo = alt_ok = alt_ruim = 0
        for sid, e in reg.items():
            if e.get("lat") is None:
                continue
            tot += 1
            m = None
            if nome == "wis2" and sid.startswith("0-20000-0-"):
                g = wmo.get(sid.split("-")[-1][:5])
                if g in longas:
                    m = (g, dist_km(e["lat"], e["lon"], *coords[g]))
                    por_wmo += 1
            if m is None:
                m = mais_proxima(e["lat"], e["lon"])
            if m:
                com += 1
                casam[m[0]] = True
                if e.get("elev") is not None and elev.get(m[0], -9999) > -999:
                    if abs(e["elev"] - elev[m[0]]) <= 100:
                        alt_ok += 1
                    else:
                        alt_ruim += 1
        res["casamento_" + nome] = {"estacoes_ativas": tot, "com_serie_longa": com,
                                    "pct": round(100.0 * com / tot, 1) if tot else None,
                                    "casadas_por_id_wmo": por_wmo,
                                    "dif_altitude_ate_100m": alt_ok, "dif_altitude_acima_100m": alt_ruim}

    # cobertura real 1991-2020 numa amostra
    amostra = random.sample(sorted(casam), min(30, len(casam))) if casam else random.sample(sorted(longas), min(30, len(longas)))
    cobs, falhas = [], 0
    for s in amostra:
        r = baixar(GHCND_BASES[0] + "csv/by_station/%s.csv" % s, timeout=120)
        if r["status"] != 200:
            falhas += 1
            continue
        dias = {"TMAX": set(), "TMIN": set()}
        for row in csv.reader(io.StringIO(txt(r))):
            if len(row) < 4 or row[2] not in dias:
                continue
            dtx = row[1].replace("-", "")
            if "19910101" <= dtx <= "20201231" and (len(row) < 6 or row[5] == ""):  # sem flag de qualidade
                dias[row[2]].add(dtx)
        total = 10958  # dias de 1991-2020
        cobs.append(round(100.0 * min(len(dias["TMAX"]), len(dias["TMIN"])) / total, 1))
    res.update({
        "ok": True, "base": base_ok, "estacoes_ghcnd": len(coords),
        "com_tmax_tmin_desde_1991_ativas": len(longas),
        "amostra_cobertura_1991_2020": {"n": len(cobs), "falhas_download": falhas,
                                        "mediana_pct": mediana(cobs), "p25_pct": percentil(cobs, 25),
                                        "pct_estacoes_ge_80": round(100.0 * sum(1 for c in cobs if c >= 80) / len(cobs), 1) if cobs else None},
    })
    return res


def teste_ghcnh():
    out = []
    for url in GHCNH_TESTES:
        r = baixar(url, timeout=120, max_bytes=30_000_000)
        item = sem_conteudo(r)
        if r["status"] == 200 and r["conteudo"]:
            t = txt(r)
            item["linhas"] = t.count("\n")
            item["amostra"] = t[:300]
        out.append(item)
    return {"ok": any(i["status"] == 200 for i in out), "tentativas": out}


def teste_imerg(t0):
    tok = os.environ.get("EARTHDATA_TOKEN", "").strip()
    hdr = {"Authorization": "Bearer " + tok} if tok else {}
    res = {"token_configurado": bool(tok), "tentativas": []}
    arquivos = []
    for k in (0, 1):
        d = t0 - timedelta(days=k)
        url = IMERG_E + "%s/%03d/" % (d.strftime("%Y"), d.timetuple().tm_yday)
        r = baixar(url, timeout=90, headers=hdr)
        res["tentativas"].append(sem_conteudo(r))
        if r["status"] == 200:
            arquivos += re.findall(r"3B-HHR-E\.MS\.MRG\.3IMERG\.(\d{8})-S\d{6}-E(\d{6})\.\d{4}\.V\w+\.HDF5", txt(r))
    if arquivos:
        d8, fim = max(arquivos)
        from datetime import datetime, timezone
        dt = datetime.strptime(d8 + fim, "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc)
        res["early"] = {"ok": True, "ultimo_fim_utc": iso(dt), "atraso_h": round((t0 - dt).total_seconds() / 3600, 1),
                        "arquivos_listados": len(arquivos)}
    else:
        res["early"] = {"ok": False}
    rf = baixar(IMERG_F, timeout=90, headers=hdr)
    res["tentativas"].append(sem_conteudo(rf))
    res["final"] = {"ok": False}
    if rf["status"] == 200:
        anos = sorted(set(re.findall(r'href="(\d{4})/"', txt(rf))))
        res["final"]["anos"] = anos[-3:]
        if anos:
            rm = baixar(IMERG_F + anos[-1] + "/", timeout=90, headers=hdr)
            res["tentativas"].append(sem_conteudo(rm))
            if rm["status"] == 200:
                meses = sorted(set(re.findall(r'href="(\d{2})/"', txt(rm))))
                res["final"].update({"ok": True, "ultimo_ano": anos[-1], "ultimo_mes": meses[-1] if meses else None})
    rp = baixar(PPS_NRT, timeout=60)
    res["pps_nrt_sem_cadastro"] = sem_conteudo(rp)
    return res


def main(dirdados):
    t0 = agora()
    out = {"utc": iso(t0)}
    for nome, f in (("oisst", lambda: teste_oisst(t0)), ("crw", lambda: teste_crw(t0)),
                    ("ghcnd", lambda: teste_ghcnd(t0, dirdados)), ("ghcnh", teste_ghcnh),
                    ("imerg", lambda: teste_imerg(t0))):
        try:
            out[nome] = f()
        except Exception as e:  # noqa: BLE001
            out[nome] = {"ok": False, "erro": "%s: %s" % (type(e).__name__, str(e)[:200])}
        print(nome, "ok" if out[nome].get("ok", out[nome].get("early", {}).get("ok")) else "FALHA")
    anexar_jsonl(os.path.join(dirdados, "logs", "diario", t0.strftime("%Y-%m-%d") + ".jsonl"), out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "dados"))
