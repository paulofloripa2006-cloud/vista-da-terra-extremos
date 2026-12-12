"""Vista da Terra — Extremos Globais — chuva MEDIDA pelas estacoes sinoticas (WMO WIS 2.0).

Escuta os Global Brokers do WIS2 (MQTT/TLS, usuario publico) por alguns minutos, baixa os
boletins SYNOP em BUFR e extrai a precipitacao medida (1, 3, 6, 12 e 24 h), com local,
horario da observacao e tempo presente. Grava um JSON compacto lido pelo painel.py.
Nao calcula extremos: so coleta. Open-Meteo: zero. Isolado da Fase 0.
"""
import json
import random
import ssl
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

BROKERS = [("globalbroker.meteo.fr", 8883), ("globalbroker.inmet.gov.br", 8883),
           ("gb.wis.cma.cn", 8883), ("wis2globalbroker.nws.noaa.gov", 8883)]
TOPICOS = ["cache/a/wis2/+/data/core/weather/surface-based-observations/synop",
           "cache/a/wis2/+/data/core/weather/surface-based-observations/synop/#"]
UA = "VistaDaTerra-ExtremosGlobais/1.0 (+https://github.com/paulofloripa2006-cloud/vista-da-terra-extremos)"
FALTA = None


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def escutar(minutos):
    import paho.mqtt.client as mqtt
    for host, porta in BROKERS:
        msgs, estado = {}, {"rc": None}
        try:
            c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="vdt-live-%d" % random.randint(0, 10**7))
        except AttributeError:
            c = mqtt.Client(client_id="vdt-live-%d" % random.randint(0, 10**7))
        c.username_pw_set("everyone", "everyone")
        c.tls_set(cert_reqs=ssl.CERT_REQUIRED)

        def on_connect(cl, ud, flags, rc, props=None):
            estado["rc"] = str(rc)
            for t in TOPICOS:
                cl.subscribe(t, qos=0)

        def on_message(cl, ud, m):
            try:
                d = json.loads(m.payload.decode("utf-8"))
            except Exception:  # noqa: BLE001
                return
            p = d.get("properties") or {}
            did = p.get("data_id") or d.get("id")
            href = next((lk.get("href") for lk in d.get("links") or [] if lk.get("rel") in ("canonical", "update")), None)
            if did and href and did not in msgs:
                msgs[did] = {"href": href, "wsi": p.get("wigos_station_identifier"), "centro": m.topic.split("/")[3]}
        c.on_connect = on_connect
        c.on_message = on_message
        try:
            c.connect(host, porta, keepalive=60)
            c.loop_start()
            t0 = time.time()
            while time.time() - t0 < 20 and estado["rc"] is None:
                time.sleep(0.3)
            if estado["rc"] not in ("0", "Success"):
                c.loop_stop()
                c.disconnect()
                continue
            time.sleep(minutos * 60)
            c.loop_stop()
            c.disconnect()
            return host, list(msgs.values()), None
        except Exception as e:  # noqa: BLE001
            ultimo = "%s: %s" % (type(e).__name__, str(e)[:120])
            continue
    return None, [], "nenhum broker aceitou a conexao"


def baixar(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read(2_000_000)
    except Exception:  # noqa: BLE001
        return None


def decodificar(conteudo):
    """Um boletim SYNOP (BUFR) -> lista de observacoes (uma por subconjunto nao comprimido)."""
    import eccodes as ec
    out = []
    try:
        h = ec.codes_new_from_message(conteudo)
    except Exception:  # noqa: BLE001
        return out
    try:
        if ec.codes_get(h, "numberOfSubsets") != 1:
            return out  # mensagens com varios subconjuntos ficam fora nesta versao
        ec.codes_set(h, "unpack", 1)
        it = ec.codes_bufr_keys_iterator_new(h)
        chaves = []
        while ec.codes_bufr_keys_iterator_next(it):
            chaves.append(ec.codes_bufr_keys_iterator_get_name(it))
        ec.codes_bufr_keys_iterator_delete(it)

        def val(k):
            try:
                v = ec.codes_get(h, k)
            except Exception:  # noqa: BLE001
                return FALTA
            if isinstance(v, (int, float)) and (v == ec.CODES_MISSING_DOUBLE or v == ec.CODES_MISSING_LONG):
                return FALTA
            return v

        def primeiro(nome):
            for k in chaves:
                if k.split("#")[-1] == nome:
                    v = val(k)
                    if v is not FALTA:
                        return v
            return FALTA

        o = {"lat": primeiro("latitude"), "lon": primeiro("longitude"), "nome": primeiro("stationOrSiteName"),
             "elev": primeiro("heightOfStationGroundAboveMeanSeaLevel"), "wx": primeiro("presentWeather"),
             "bloco": primeiro("blockNumber"), "est": primeiro("stationNumber")}
        a, me, d, hh, mi = (primeiro(k) for k in ("year", "month", "day", "hour", "minute"))
        if FALTA in (o["lat"], o["lon"], a, me, d, hh):
            return out
        o["obs_utc"] = iso(datetime(int(a), int(me), int(d), int(hh), int(mi or 0), tzinfo=timezone.utc))
        # precipitacao: cada valor vem logo depois do seu "timePeriod" (horas, negativo)
        periodo, chuva = None, {}
        for k in chaves:
            base = k.split("#")[-1]
            if base == "timePeriod":
                periodo = val(k)
            elif base == "totalPrecipitationOrTotalWaterEquivalent" and periodo is not None:
                v = val(k)
                if v is not FALTA and int(abs(periodo)) in (1, 3, 6, 12, 24):
                    chuva.setdefault("p%d" % int(abs(periodo)), round(float(v), 1))
            elif base == "totalPrecipitationPast24Hours":
                v = val(k)
                if v is not FALTA:
                    chuva.setdefault("p24", round(float(v), 1))
        for k, v in list(chuva.items()):
            if v < 0:  # -0.1 = "traco" em algumas codificacoes
                chuva[k] = 0.0
        o.update(chuva)
        if isinstance(o["nome"], str):
            o["nome"] = o["nome"].strip().title()
        out.append(o)
    except Exception:  # noqa: BLE001
        pass
    finally:
        ec.codes_release(h)
    return out


def main(saida, minutos=5.0):
    t0 = datetime.now(timezone.utc)
    host, msgs, err = escutar(float(minutos))
    res = {"gerado_utc": iso(t0), "broker": host, "erro": err, "notificacoes": len(msgs),
           "baixados": 0, "decodificados": 0, "com_chuva": 0, "obs": []}
    if msgs:
        with ThreadPoolExecutor(max_workers=12) as ex:
            conteudos = list(ex.map(lambda m: baixar(m["href"]), msgs))
        for m, b in zip(msgs, conteudos):
            if not b:
                continue
            res["baixados"] += 1
            for o in decodificar(b):
                res["decodificados"] += 1
                o["wsi"] = m["wsi"]
                o["centro"] = m["centro"]
                if any(k in o for k in ("p1", "p3", "p6", "p12", "p24")):
                    res["com_chuva"] += 1
                    res["obs"].append(o)
    json.dump(res, open(saida, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("WIS2:", host, "notificacoes", res["notificacoes"], "baixados", res["baixados"],
          "decodificados", res["decodificados"], "com chuva", res["com_chuva"], err or "")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 5))
