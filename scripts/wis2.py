"""FASE 0 — teste do WMO WIS 2.0 (observacoes de superficie: SYNOP/BUFR).

1) Testa a conexao com varios Global Brokers (MQTT sobre TLS, usuario publico).
2) Escuta as notificacoes de observacoes de superficie por N minutos.
3) Mede: estacoes distintas (WIGOS), centros publicadores, cobertura por
   regiao, latencia (pubtime - datetime) e tipos de dado.
4) Baixa uma amostra de BUFR SYNOP e verifica, com ecCodes, se trazem
   temperatura, Tmax/Tmin, rajada, neve e precipitacao.
Nao detecta eventos.
"""
import json
import os
import random
import ssl
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(__file__))
from comum import (agora, anexar_jsonl, baixar, gravar_json, iso, ler_json, mediana,  # noqa: E402
                   parse_iso, percentil, regiao, sem_conteudo)

import paho.mqtt.client as mqtt  # noqa: E402

BROKERS = [
    ("globalbroker.meteo.fr", 8883),       # Meteo-France
    ("globalbroker.inmet.gov.br", 8883),   # INMET (Brasil)
    ("gb.wis.cma.cn", 8883),               # CMA (China)
    ("wis2globalbroker.nws.noaa.gov", 8883),  # NOAA (EUA)
]
USUARIO, SENHA = "everyone", "everyone"
TOPICOS = [
    "cache/a/wis2/+/data/core/weather/surface-based-observations/#",
    "origin/a/wis2/+/data/core/weather/surface-based-observations/#",
]
CHAVES_BUFR = {
    "temperatura": ["airTemperature"],
    "tmax_tmin": ["maximumTemperatureAtHeightAndOverPeriodSpecified", "minimumTemperatureAtHeightAndOverPeriodSpecified"],
    "rajada": ["maximumWindGustSpeed"],
    "neve": ["totalSnowDepth", "depthOfFreshSnow"],
    "precipitacao": ["totalPrecipitationOrTotalWaterEquivalent", "totalPrecipitationPast24Hours", "totalPrecipitationPast6Hours"],
    "tempo_presente": ["presentWeather"],
}


def cliente(id_sufixo):
    try:
        c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="vdt-fase0-%s-%d" % (id_sufixo, random.randint(0, 10**6)))
    except AttributeError:  # paho < 2
        c = mqtt.Client(client_id="vdt-fase0-%s-%d" % (id_sufixo, random.randint(0, 10**6)))
    c.username_pw_set(USUARIO, SENHA)
    c.tls_set(cert_reqs=ssl.CERT_REQUIRED)
    return c


def testar_conexao(host, porta, espera=15):
    estado = {"host": host, "conectou": False, "rc": None, "erro": None}
    c = cliente("t")

    def on_connect(cl, ud, flags, rc, props=None):
        estado["rc"] = str(rc)
        estado["conectou"] = (str(rc) in ("0", "Success"))
    c.on_connect = on_connect
    t0 = time.time()
    try:
        c.connect(host, porta, keepalive=30)
        c.loop_start()
        while time.time() - t0 < espera and estado["rc"] is None:
            time.sleep(0.3)
        c.loop_stop()
        c.disconnect()
    except Exception as e:  # noqa: BLE001
        estado["erro"] = "%s: %s" % (type(e).__name__, str(e)[:150])
    estado["segundos"] = round(time.time() - t0, 1)
    return estado


def escutar(host, porta, minutos):
    msgs = {}
    contagem = {"total": 0, "json_invalido": 0}

    def on_connect(cl, ud, flags, rc, props=None):
        for t in TOPICOS:
            cl.subscribe(t, qos=0)

    def on_message(cl, ud, m):
        contagem["total"] += 1
        try:
            d = json.loads(m.payload.decode("utf-8"))
        except Exception:  # noqa: BLE001
            contagem["json_invalido"] += 1
            return
        p = d.get("properties", {}) or {}
        did = p.get("data_id") or d.get("id")
        if did in msgs:
            return
        partes = m.topic.split("/")
        geo = d.get("geometry") or {}
        coords = geo.get("coordinates") if isinstance(geo, dict) else None
        lat = lon = None
        if isinstance(coords, list) and len(coords) >= 2 and all(isinstance(x, (int, float)) for x in coords[:2]):
            lon, lat = coords[0], coords[1]
        href = None
        for lk in d.get("links", []) or []:
            if lk.get("rel") in ("canonical", "update") and lk.get("href"):
                href = lk["href"]
                break
        msgs[did] = {
            "canal": partes[0], "centro": partes[3] if len(partes) > 3 else "?",
            "sub": "/".join(partes[8:]) if len(partes) > 8 else "?",
            "wsi": p.get("wigos_station_identifier"), "lat": lat, "lon": lon,
            "datetime": p.get("datetime") or p.get("start_datetime"), "pubtime": p.get("pubtime"),
            "recebido": iso(agora()), "href": href,
        }

    c = cliente("l")
    c.on_connect = on_connect
    c.on_message = on_message
    c.connect(host, porta, keepalive=60)
    c.loop_start()
    time.sleep(minutos * 60)
    c.loop_stop()
    c.disconnect()
    return msgs, contagem


def checar_bufr(amostra):
    res = {"baixados": 0, "decodificados": 0, "falhas": [], "presenca": {k: 0 for k in CHAVES_BUFR}}
    for m in amostra:
        r = baixar(m["href"], timeout=30, max_bytes=2_000_000)
        if r["status"] != 200 or not r["conteudo"]:
            res["falhas"].append(r.get("erro") or "status %s" % r["status"])
            continue
        res["baixados"] += 1
        with tempfile.NamedTemporaryFile(suffix=".bufr", delete=False) as f:
            f.write(r["conteudo"])
            nome = f.name
        try:
            out = subprocess.run(["bufr_dump", "-jf", nome], capture_output=True, text=True, timeout=60)
            if out.returncode != 0:
                res["falhas"].append("bufr_dump rc=%d" % out.returncode)
                continue
            res["decodificados"] += 1
            txt = out.stdout
            for k, chaves in CHAVES_BUFR.items():
                if any('"%s"' % ch in txt for ch in chaves):
                    res["presenca"][k] += 1
        except Exception as e:  # noqa: BLE001
            res["falhas"].append("%s" % type(e).__name__)
        finally:
            os.unlink(nome)
    res["falhas"] = res["falhas"][:10]
    return res


def main(dirdados, minutos):
    t0 = agora()
    conexoes = [testar_conexao(h, p) for h, p in BROKERS]
    dia = t0.strftime("%Y-%m-%d")
    resumo = {"utc": iso(t0), "conexoes": conexoes, "minutos_escuta": minutos}
    alvo = next(((h, p) for (h, p), c in zip(BROKERS, conexoes) if c["conectou"]), None)
    if not alvo:
        resumo["ok"] = False
        anexar_jsonl(os.path.join(dirdados, "logs", "wis2", dia + ".jsonl"), resumo)
        print("WIS2: nenhum broker aceitou a conexao")
        return 1
    try:
        msgs, contagem = escutar(alvo[0], alvo[1], minutos)
    except Exception as e:  # noqa: BLE001
        resumo.update({"ok": False, "broker": alvo[0], "erro": "%s: %s" % (type(e).__name__, str(e)[:200])})
        anexar_jsonl(os.path.join(dirdados, "logs", "wis2", dia + ".jsonl"), resumo)
        return 1

    reg_path = os.path.join(dirdados, "estado", "wis2_estacoes.json")
    reg = ler_json(reg_path, {})
    latencias, por_sub, por_centro, por_regiao, estacoes = [], {}, {}, {}, set()
    for m in msgs.values():
        por_sub[m["sub"]] = por_sub.get(m["sub"], 0) + 1
        por_centro[m["centro"]] = por_centro.get(m["centro"], 0) + 1
        dt, pt = parse_iso(m["datetime"]), parse_iso(m["pubtime"])
        if dt and pt:
            lmin = (pt - dt).total_seconds() / 60.0
            if -60 < lmin < 48 * 60:
                latencias.append(lmin)
        if m["wsi"]:
            if m["wsi"] not in estacoes:
                rg = regiao(m["lat"], m["lon"])
                por_regiao[rg] = por_regiao.get(rg, 0) + 1
            estacoes.add(m["wsi"])
            e = reg.setdefault(m["wsi"], {"lat": m["lat"], "lon": m["lon"], "centro": m["centro"], "n": 0,
                                          "subs": [], "prim_visto": iso(t0)})
            e["n"] += 1
            e["ult"] = m["datetime"]
            if m["sub"] not in e["subs"]:
                e["subs"].append(m["sub"])
            if e.get("lat") is None and m["lat"] is not None:
                e["lat"], e["lon"] = m["lat"], m["lon"]

    synop = [m for m in msgs.values() if "synop" in m["sub"] and m["href"]]
    amostra = random.sample(synop, min(25, len(synop))) if synop else []
    bufr = checar_bufr(amostra) if amostra else None

    resumo.update({
        "ok": True, "broker": alvo[0], "mensagens_recebidas": contagem["total"],
        "mensagens_unicas": len(msgs), "json_invalido": contagem["json_invalido"],
        "estacoes_distintas": len(estacoes), "por_subtopico": por_sub,
        "centros": len(por_centro), "top_centros": dict(sorted(por_centro.items(), key=lambda kv: -kv[1])[:25]),
        "por_regiao": por_regiao,
        "latencia_med_min": round(mediana(latencias), 1) if latencias else None,
        "latencia_p90_min": round(percentil(latencias, 90), 1) if latencias else None,
        "amostra_bufr": bufr, "registro_estacoes": len(reg),
    })
    anexar_jsonl(os.path.join(dirdados, "logs", "wis2", dia + ".jsonl"), resumo)
    gravar_json(reg_path, reg, linha_por_chave=True)
    print("WIS2 ok via %s: %d msgs unicas, %d estacoes" % (alvo[0], len(msgs), len(estacoes)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "dados", float(sys.argv[2]) if len(sys.argv) > 2 else 20))
