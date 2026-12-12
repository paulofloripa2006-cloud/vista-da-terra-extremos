"""Vista da Terra — Extremos Globais — coletor da live V1 (experimental).

Gera UM arquivo compacto (painel_v1.json) com o estado ATUAL do planeta:
  - destaques instantaneos da rede METAR (maior/menor temperatura,
    maior rajada recente), globais e por continente, com local, valor e
    horario da observacao;
  - fenomenos significativos observados agora (neve, chuva forte,
    trovoada, granizo, chuva congelante, poeira/areia, funil);
  - ciclones tropicais oficiais em atividade (NHC; JTWC), sem duplicidade;
  - mensagens oficiais de tsunami (PTWC/NTWC), com emissao e ressalva;
  - destaques vulcanicos objetivos (VAAC cinzas observadas >= FL300;
    codigo vermelho USGS; nivel GeoNet >= 4).
Nada de maximos/minimos acumulados: tudo e recalculado a cada execucao.
Se uma fonte falhar, a secao anterior e mantida COM SEUS HORARIOS
ORIGINAIS e marcada como herdada (a live mostra a idade e esmaece).
Isolado da Fase 0. Open-Meteo: zero.
"""
import csv
import gzip
import io
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

VERSAO_ESQUEMA = 2
UA = "VistaDaTerra-ExtremosGlobais-V1/1.0 (+https://github.com/paulofloripa2006-cloud/vista-da-terra-extremos)"
REPO_RAW = "https://raw.githubusercontent.com/paulofloripa2006-cloud"
URL_ANTERIOR = REPO_RAW + "/vista-da-terra-extremos/live/painel_v1.json"
URL_METAR = "https://aviationweather.gov/data/cache/metars.cache.csv.gz"
URL_ESTACOES = "https://aviationweather.gov/data/cache/stations.cache.json.gz"
URL_NHC = "https://www.nhc.noaa.gov/CurrentStorms.json"
URL_JTWC = "https://www.metoc.navy.mil/jtwc/rss/jtwc.rss"
URL_TSU = [("PTWC", "https://www.tsunami.gov/events/xml/PHEBAtom.xml"),
           ("NTWC", "https://www.tsunami.gov/events/xml/PAAQAtom.xml")]
URL_VULC = REPO_RAW + "/vista-da-terra-vulcoes/main/data/vulcoes.json"
URL_VAAC = REPO_RAW + "/vista-da-terra-vulcoes/vaac-data/vaac_experimental.json"
URL_GVP = REPO_RAW + "/vista-da-terra-vulcoes/main/data/gvp_catalogo.json"

IDADE_MAX_OBS_MIN = 90        # observacao METAR considerada "atual"
RAIO_GRUPO_KM = 350           # agrupamento de fenomenos (um marcador por grupo)
KT_KMH = 1.852

CONTINENTES = ["America do Norte", "America Central e Caribe", "America do Sul", "Europa",
               "Africa", "Asia", "Oceania", "Antartida"]


def agora():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ") if dt else None


def parse_iso(s):
    if not s:
        return None
    s = str(s).strip().replace(" ", "T")
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        return None
    return (dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)).astimezone(timezone.utc)


def baixar(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            b = r.read()
        if b[:2] == b"\x1f\x8b":
            b = gzip.decompress(b)
        return b, None
    except urllib.error.HTTPError as e:
        return None, "HTTP %s" % e.code
    except Exception as e:  # noqa: BLE001
        return None, "%s: %s" % (type(e).__name__, str(e)[:120])


def num(x):
    try:
        return None if x in (None, "") else float(x)
    except ValueError:
        return None


def dist_km(a, b, c, d):
    p = math.pi / 180
    dl = (d - b + 540) % 360 - 180
    x = dl * p * math.cos((a + c) * p / 2)
    return 6371 * math.hypot(x, (c - a) * p)


def continente(lat, lon):
    """Continente para a apresentacao (America Central e Caribe como sub-regiao)."""
    if lat is None or lon is None:
        return None
    lon = (lon + 180) % 360 - 180
    if lat < -60:
        return "Antartida"
    if lat > 59 and -75 <= lon <= -10 and not (63 <= lat <= 67.5 and -25 <= lon <= -13):
        return "America do Norte"  # Groenlandia
    if lon < -120:
        return "America do Norte" if lat >= 24 else "Oceania"  # Alasca/costa oeste x Havai/Polinesia
    if lon >= 140:
        return "Asia" if lat >= 25 else "Oceania"
    if lon < -32:  # Americas
        if lat >= 24 or (lon < -92 and lat >= 14.5):
            return "America do Norte"
        if lat >= 15 or (lon <= -77 and lat >= 7) or (lat >= 12.0 and lon > -77):
            return "America Central e Caribe"
        return "America do Sul"
    if lon < 60:  # Europa / Africa / Oriente Medio
        if lat >= 36 and not (lat < 42 and lon > 26):
            return "Europa"
        if lat >= 40.9 and lon < 29.1:
            return "Europa"  # Istambul (lado europeu) e Tracia
        if lat >= 36:
            return "Asia"  # Anatolia
        if (lat >= 12 and lon >= 34) or (lat >= 30 and lon >= 32):
            return "Asia"
        return "Africa"
    return "Oceania" if lat < -10 else "Asia"


# ------------------------------------------------------------------ METAR
FENOMENOS = [  # (chave, rotulo, teste no token do tempo presente) — ordem = prioridade
    ("funil", "nuvem funil/tromba", lambda t: "FC" in t),
    ("granizo", "granizo", lambda t: "GR" in t or ("GS" in t and "TS" in t)),
    ("chuva_congelante", "chuva congelante", lambda t: "FZRA" in t or "FZDZ" in t),
    ("neve_forte", "neve forte", lambda t: t.startswith("+") and "SN" in t and not t.startswith(("+BL", "+DR"))),
    ("trovoada_forte", "trovoada com chuva forte", lambda t: t.startswith("+") and "TS" in t),
    ("chuva_forte", "chuva forte", lambda t: t.startswith("+") and ("RA" in t or "SH" in t) and "SN" not in t),
    ("poeira_areia", "tempestade de poeira/areia", lambda t: "SS" in t or "DS" in t),
    ("neve", "neve", lambda t: "SN" in t and not t.startswith(("BL", "DR"))),
    ("trovoada", "trovoada", lambda t: "TS" in t),
]


def fenomeno_principal(wx):
    toks = (wx or "").split()
    for chave, rot, f in FENOMENOS:
        if any(f(t) for t in toks):
            return chave, rot
    return None, None


def carregar_estacoes():
    b, err = baixar(URL_ESTACOES, timeout=90)
    if not b:
        return {}, err
    try:
        d = json.loads(b.decode("utf-8", "replace"))
    except ValueError as e:
        return {}, "json: %s" % e
    out = {}
    for s in d if isinstance(d, list) else d.get("features", []):
        p = s.get("properties", s) if isinstance(s, dict) else {}
        icao = p.get("icaoId") or p.get("id")
        if icao:
            out[icao] = {"nome": (p.get("site") or "").strip(), "pais": p.get("country") or "", "uf": p.get("state") or "",
                         "lat": num(p.get("lat")), "lon": num(p.get("lon")), "wmo": str(p.get("wmoId") or "").strip()}
    ESTACOES.clear()
    ESTACOES.update(out)
    return out, None


ESTACOES = {}           # cache de estacoes METAR (nome, pais, posicao, indicativo OMM) desta execucao
CHUVA_METAR = []        # candidatos de chuva do METAR desta execucao (para combinar com o SYNOP)


RX_LIMPA = re.compile(r"\b(Intl|Int'l|International|Arpt|Airport|Aeroporto|Aeropuerto|Aérodrome|Aerodrome|Airfield|Rgnl|Regional|Muni|Municipal|Fld|Field|AB|AFB|Air Base|Apt)\b\.?", re.I)


def limpar_nome(n):
    n = RX_LIMPA.sub("", n or "")
    n = re.sub(r"\s*/\s*", "/", n)
    return re.sub(r"\s{2,}", " ", n).strip(" ,-/") or None


def nome_local(icao, est, paises):
    e = est.get(icao) or {}
    nome = limpar_nome(e.get("nome")) or icao
    pais = paises.get(e.get("pais", ""), e.get("pais", ""))
    if e.get("pais") == "US" and e.get("uf"):
        pais = "%s, EUA" % e["uf"]
    return ("%s, %s" % (nome, pais)) if pais else nome


def secao_metar(t0, paises):
    b, err = baixar(URL_METAR, timeout=90)
    if not b:
        return None, err
    texto = b.decode("utf-8", "replace").splitlines()
    ini = next((i for i, l in enumerate(texto) if l.startswith("raw_text")), None)
    if ini is None:
        return None, "cabecalho do CSV nao encontrado"
    est, err_est = carregar_estacoes()
    obs = {}
    for r in csv.DictReader(io.StringIO("\n".join(texto[ini:]))):
        icao = r.get("station_id")
        dt = parse_iso(r.get("observation_time"))
        la, lo = num(r.get("latitude")), num(r.get("longitude"))
        if not icao or not re.fullmatch(r"[A-Z0-9]{4}", icao) or dt is None or la is None or lo is None:
            continue  # identificador invalido (ex.: "UNK") fica fora
        if not (-90 <= la <= 90 and -180 <= lo <= 180) or (la, lo) == (0.0, 0.0):
            continue  # coordenada de preenchimento (ex.: -99.99) — posicao desconhecida
        idade = (t0 - dt).total_seconds() / 60
        if idade > IDADE_MAX_OBS_MIN or idade < -15:
            continue  # validade individual do registro
        if icao in obs and obs[icao]["dt"] >= dt:
            continue
        obs[icao] = {"icao": icao, "dt": dt, "lat": la, "lon": lo, "elev": num(r.get("elevation_m")),
                     "t": num(r.get("temp_c")), "td": num(r.get("dewpoint_c")), "w": num(r.get("wind_speed_kt")),
                     "g": num(r.get("wind_gust_kt")), "wx": r.get("wx_string") or "", "c": continente(la, lo),
                     "slp": num(r.get("sea_level_pressure_mb")), "p1": num(r.get("precip_in")),
                     "p24": num(r.get("pcp24hr_in")), "pais": (est.get(icao) or {}).get("pais", "")}

    # controle de qualidade (registra, nao apaga)
    suspeitos = []
    validas = []
    grade = {}
    for o in obs.values():
        if o["t"] is not None and not (-90 <= o["t"] <= 60):
            o["t"] = None
            suspeitos.append({"icao": o["icao"], "motivo": "temperatura fora do limite fisico"})
        if o["g"] is not None and (o["g"] > 150 or (o["w"] is not None and o["g"] < o["w"])):
            suspeitos.append({"icao": o["icao"], "motivo": "rajada inconsistente", "g_kt": o["g"]})
            o["g"] = None
        if o["w"] is not None and not (0 <= o["w"] <= 150):
            suspeitos.append({"icao": o["icao"], "motivo": "vento fora do limite", "w_kt": o["w"]})
            o["w"] = None
        if o["slp"] is not None and not (850 <= o["slp"] <= 1090):
            suspeitos.append({"icao": o["icao"], "motivo": "pressao ao nivel do mar fora do limite", "slp": o["slp"]})
            o["slp"] = None
        o["p1"] = o["p1"] * 25.4 if o["p1"] is not None and 0 < o["p1"] * 25.4 <= 300 else None
        o["p24"] = o["p24"] * 25.4 if o["p24"] is not None and 0 < o["p24"] * 25.4 <= 1500 else None
        validas.append(o)
        grade.setdefault((int(o["lat"] // 3), int(o["lon"] // 3)), []).append(o)

    def vizinhos_t(o):
        v = []
        gi, gj = int(o["lat"] // 3), int(o["lon"] // 3)
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                for x in grade.get((gi + di, gj + dj), []):
                    if x is o or x["t"] is None:
                        continue
                    d = dist_km(o["lat"], o["lon"], x["lat"], x["lon"])
                    if d > 300:
                        continue
                    de = None if (x["elev"] is None or o["elev"] is None) else x["elev"] - o["elev"]
                    if de is not None and abs(de) > 1000:
                        continue  # vizinha em altitude muito diferente nao serve de referencia
                    v.append((x["t"] + 0.0065 * (de or 0), x["icao"], x["t"], x["elev"], round(d)))
        return v

    def fora_do_clima(o):
        """Faixa climatologica plausivel por latitude e altitude: pega estacoes isoladas (ilhas) sem vizinhas."""
        lat, t, ek = abs(o["lat"]), o["t"], max(0.0, (o["elev"] or 0) / 1000)
        if lat <= 20 and t < 8 - 6.5 * ek:
            return "temperatura implausivel para regiao tropical (%.1f C a %.0f m)" % (t, ek * 1000)
        if lat <= 30 and t < -8 - 6.5 * ek:
            return "temperatura implausivel para regiao subtropical (%.1f C a %.0f m)" % (t, ek * 1000)
        if o["lat"] < -60 and t > 20:
            return "temperatura implausivel para a Antartida (%.1f C)" % t
        if lat >= 60 and t > 35:
            return "temperatura implausivel para alta latitude (%.1f C)" % t
        return None

    def suspeita_temp(o):
        c = fora_do_clima(o)
        if c:
            return c
        v = vizinhos_t(o)
        if len(v) < 3:
            return None  # sem vizinhos suficientes para testar (ex.: Antartida) -> aceita
        v.sort()
        med = v[len(v) // 2][0]
        if abs(o["t"] - med) > 16:
            amostra = [{"icao": a[1], "t": a[2], "elev": a[3], "km": a[4]} for a in v[:: max(1, len(v) // 5)][:5]]
            return ("difere %.0f C da mediana de %d vizinhas (corrigida pela altitude)" % (o["t"] - med, len(v)), amostra)
        if o["td"] is not None and o["td"] > o["t"] + 2:
            return "ponto de orvalho maior que a temperatura"
        return None

    def suspeita_rajada(o):
        """Rajada isolada e desproporcional costuma ser erro de digitacao no METAR (ex.: G75 com vento de 10 kt)."""
        w = o["w"] or 0
        if o["g"] > max(2.5 * w, w + 25):
            return "rajada desproporcional ao vento medio (%.0f kt com vento de %.0f kt)" % (o["g"], w)
        if o["g"] >= 49:  # >= ~90 km/h: exige alguma confirmacao espacial quando ha vizinhas
            gi, gj = int(o["lat"] // 3), int(o["lon"] // 3)
            viz = [max(x["w"] or 0, x["g"] or 0) for di in (-1, 0, 1) for dj in (-1, 0, 1)
                   for x in grade.get((gi + di, gj + dj), []) if x is not o and x["w"] is not None
                   and dist_km(o["lat"], o["lon"], x["lat"], x["lon"]) <= 300]
            if len(viz) >= 3 and max(viz) < o["g"] / 2.5:
                return "rajada sem confirmacao nas %d vizinhas (maximo vizinho %.0f kt)" % (len(viz), max(viz))
        return None

    def registro(o, tipo, valor, unidade):
        return {"tipo": tipo, "valor": valor, "unidade": unidade, "icao": o["icao"],
                "local": nome_local(o["icao"], est, paises), "continente": o["c"],
                "lat": round(o["lat"], 3), "lon": round(o["lon"], 3), "obs_utc": iso(o["dt"])}

    def escolher(lista, chave, maior, tipo, unidade, conv=lambda x: x):
        cand = sorted([o for o in lista if o[chave] is not None], key=lambda o: o[chave], reverse=maior)
        for o in cand[:25]:
            if chave == "t":
                s = suspeita_temp(o)
                if s:
                    motivo, amostra = s if isinstance(s, tuple) else (s, None)
                    suspeitos.append({"icao": o["icao"], "motivo": motivo, "valor": o["t"], "elev": o["elev"],
                                      "candidato_a": tipo, "vizinhas_amostra": amostra})
                    continue
            if chave == "g":
                s = suspeita_rajada(o)
                if s:
                    suspeitos.append({"icao": o["icao"], "motivo": s, "valor": o["g"], "candidato_a": tipo})
                    continue
            return registro(o, tipo, round(conv(o[chave]), 1), unidade)
        return None

    def bloco(lista):
        return {
            "estacoes_validas": len(lista),
            "com_temperatura": sum(1 for o in lista if o["t"] is not None),
            "com_rajada": sum(1 for o in lista if o["g"]),
            "maior_temp": escolher(lista, "t", True, "maior_temp", "C"),
            "menor_temp": escolher(lista, "t", False, "menor_temp", "C"),
            "maior_rajada": escolher(lista, "g", True, "maior_rajada", "km/h", lambda kt: kt * KT_KMH),
            "maior_vento": escolher(lista, "w", True, "maior_vento", "km/h", lambda kt: kt * KT_KMH),
            "maior_slp": escolher(lista, "slp", True, "maior_slp", "hPa"),
            "menor_slp": escolher(lista, "slp", False, "menor_slp", "hPa"),
            "chuva_1h": escolher(lista, "p1", True, "chuva_1h", "mm"),
            "chuva_24h": escolher(lista, "p24", True, "chuva_24h", "mm"),
            "com_slp": sum(1 for o in lista if o["slp"] is not None),
            "com_chuva_1h": sum(1 for o in lista if o["p1"] is not None),
        }

    globais = bloco(validas)
    por_cont = {c: bloco([o for o in validas if o["c"] == c]) for c in CONTINENTES}
    br = [o for o in validas if o["pais"] == "BR"]
    brasil = {"estacoes_validas": len(br), "maior_temp": escolher(br, "t", True, "maior_temp", "C"),
              "menor_temp": escolher(br, "t", False, "menor_temp", "C"),
              "maior_rajada": escolher(br, "g", True, "maior_rajada", "km/h", lambda kt: kt * KT_KMH),
              "maior_vento": escolher(br, "w", True, "maior_vento", "km/h", lambda kt: kt * KT_KMH)}

    # fenomenos: um grupo por proximidade, por tipo
    grupos = []
    for o in validas:
        chave, rot = fenomeno_principal(o["wx"])
        if not chave:
            continue
        for g in grupos:
            if g["tipo"] == chave and dist_km(g["lat"], g["lon"], o["lat"], o["lon"]) <= RAIO_GRUPO_KM:
                g["n"] += 1
                g["estacoes"].append(o["icao"])
                if o["dt"] > parse_iso(g["obs_utc"]):
                    g["obs_utc"] = iso(o["dt"])
                break
        else:
            grupos.append({"tipo": chave, "rotulo": rot, "lat": round(o["lat"], 2), "lon": round(o["lon"], 2),
                           "n": 1, "estacoes": [o["icao"]], "local": nome_local(o["icao"], est, paises),
                           "continente": o["c"], "obs_utc": iso(o["dt"])})
    for g in grupos:
        g["estacoes"] = g["estacoes"][:8]
    resumo_fen = {}
    for g in grupos:
        resumo_fen[g["tipo"]] = resumo_fen.get(g["tipo"], 0) + g["n"]

    CHUVA_METAR.clear()
    for o in validas:
        for janela, chave in (("1h", "p1"), ("24h", "p24")):
            if o[chave]:
                CHUVA_METAR.append({"chave": "M:" + o["icao"], "janela": janela, "valor": round(o[chave], 1),
                                    "lat": round(o["lat"], 3), "lon": round(o["lon"], 3), "obs_utc": iso(o["dt"]),
                                    "local": nome_local(o["icao"], est, paises), "icao": o["icao"],
                                    "chuva_no_tempo": bool(re.search(r"RA|SH|TS|DZ|SN|GR|GS|UP", o["wx"] or "")),
                                    "fonte": "METAR"})

    pontos = sorted({(round(o["lat"] * 10), round(o["lon"] * 10)) for o in validas})
    obs_mais_recente = max((o["dt"] for o in validas), default=None)
    sec = {
        "ok": True, "consulta_utc": iso(t0), "obs_mais_recente_utc": iso(obs_mais_recente),
        "idade_max_obs_min": IDADE_MAX_OBS_MIN, "nomes_estacoes": "ok" if est else ("falha: %s" % err_est),
        "global": globais, "continentes": por_cont, "brasil": brasil, "fenomenos": grupos, "fenomenos_resumo": resumo_fen,
        "suspeitos": list({(x["icao"], x["motivo"]): x for x in suspeitos}.values())[:40], "pontos_estacoes": pontos,
    }
    return sec, None


# ------------------------------------------------------------------ CICLONES
def nhc(t0):
    b, err = baixar(URL_NHC)
    if not b:
        return None, err
    d = json.loads(b.decode("utf-8", "replace"))
    out = []
    for s in d.get("activeStorms", []):
        dt = parse_iso(s.get("lastUpdate"))
        kt = num(s.get("intensity"))
        la, lo = num(s.get("latitudeNumeric")), num(s.get("longitudeNumeric"))
        if dt is None or la is None or lo is None:
            continue
        if (t0 - dt).total_seconds() > 12 * 3600:
            continue  # aviso vencido nao e "em atividade"
        out.append({"fonte": "NHC", "id": s.get("id"), "nome": (s.get("name") or "").title(),
                    "classe": s.get("classification"), "vento_kt": kt,
                    "vento_kmh": round(kt * KT_KMH) if kt else None, "pressao_hpa": num(s.get("pressure")),
                    "lat": la, "lon": lo, "aviso_utc": iso(dt), "media_vento": "1 min"})
    return out, None


RX_POS = re.compile(r"(\d{6})Z\s*---\s*NEAR\s+(\d+\.\d)([NS])\s+(\d+\.\d)([EW])")
RX_VENTO = re.compile(r"MAX SUSTAINED WINDS\s*-\s*(\d+)\s*KT")
RX_NOME = re.compile(r"(TROPICAL DEPRESSION|TROPICAL STORM|TYPHOON|SUPER TYPHOON|TROPICAL CYCLONE|HURRICANE|CYCLONE)\s+(\d+[A-Z])\s*(?:\(([A-Z\-]+)\))?\s*WARNING")


def jtwc(t0):
    b, err = baixar(URL_JTWC)
    if not b:
        return None, err
    texto = b.decode("utf-8", "replace")
    links = sorted(set(re.findall(r"https?://[^\s\"'<>]+?web\.txt", texto)))
    out = []
    for url in links[:12]:
        w, e2 = baixar(url, timeout=30)
        if not w:
            continue
        t = w.decode("utf-8", "replace")
        mp, mv, mn = RX_POS.search(t), RX_VENTO.search(t), RX_NOME.search(t)
        if not mp:
            continue
        dtg = mp.group(1)
        try:
            dt = t0.replace(day=int(dtg[:2]), hour=int(dtg[2:4]), minute=int(dtg[4:6]), second=0, microsecond=0)
        except ValueError:
            continue
        if dt > t0 + timedelta(hours=1):  # aviso do mes anterior
            dt = (dt.replace(day=1) - timedelta(days=1)).replace(day=int(dtg[:2]))
        if (t0 - dt).total_seconds() > 12 * 3600:
            continue
        la = float(mp.group(2)) * (-1 if mp.group(3) == "S" else 1)
        lo = float(mp.group(4)) * (-1 if mp.group(5) == "W" else 1)
        kt = float(mv.group(1)) if mv else None
        out.append({"fonte": "JTWC", "id": mn.group(2) if mn else None,
                    "nome": (mn.group(3) or mn.group(2)).title() if mn else "Sistema tropical",
                    "classe": mn.group(1).title() if mn else None, "vento_kt": kt,
                    "vento_kmh": round(kt * KT_KMH) if kt else None, "pressao_hpa": None,
                    "lat": la, "lon": lo, "aviso_utc": iso(dt), "media_vento": "1 min"})
    return out, None


def secao_ciclones(t0):
    res, erros = [], {}
    for nome, f in (("NHC", nhc), ("JTWC", jtwc)):
        try:
            lst, err = f(t0)
        except Exception as e:  # noqa: BLE001
            lst, err = None, "%s: %s" % (type(e).__name__, str(e)[:120])
        if lst is None:
            erros[nome] = err
            continue
        for c in lst:  # sem duplicidade: NHC tem prioridade na propria area
            if any(dist_km(c["lat"], c["lon"], x["lat"], x["lon"]) < 300 for x in res):
                continue
            res.append(c)
    if len(erros) == 2:
        return None, "; ".join("%s: %s" % kv for kv in erros.items())
    res.sort(key=lambda c: -(c["vento_kt"] or 0))
    return {"ok": True, "consulta_utc": iso(agora()), "ativos": res, "mais_intenso": res[0] if res else None,
            "erros_parciais": erros, "nota": "Ventos em media de 1 min (NHC/JTWC). Bacias sem fonte operacional nesta versao: Australia (BoM) e Atlantico Sul."}, None


# ------------------------------------------------------------------ TSUNAMI
NS = {"a": "http://www.w3.org/2005/Atom", "geo": "http://www.w3.org/2003/01/geo/wgs84_pos#"}


def secao_tsunami(t0):
    msgs, erros = [], {}
    for centro, url in URL_TSU:
        b, err = baixar(url)
        if not b:
            erros[centro] = err
            continue
        try:
            raiz = ET.fromstring(b)
        except ET.ParseError as e:
            erros[centro] = "xml: %s" % e
            continue
        for e in raiz.findall("a:entry", NS):
            titulo = (e.findtext("a:title", "", NS) or "").strip()
            upd = parse_iso(e.findtext("a:updated", "", NS))
            resumo = re.sub(r"<[^>]+>", " ", ET.tostring(e, encoding="unicode"))
            resumo = re.sub(r"\s+", " ", resumo)
            cat = None
            for k, rot in (("Warning", "ALERTA"), ("Advisory", "AVISO"), ("Watch", "VIGILANCIA"),
                           ("Threat", "AMEACA"), ("Cancel", "CANCELAMENTO"), ("Information", "INFORMATIVO")):
                if re.search(r"Category:\s*%s" % k, resumo, re.I) or re.search(r"Tsunami %s" % k, resumo, re.I):
                    cat = rot
                    break
            la = num(e.findtext("geo:lat", None, NS))
            lo = num(e.findtext("geo:long", None, NS))
            link = e.find("a:link", NS)
            if upd and (t0 - upd).total_seconds() <= 24 * 3600:
                msgs.append({"centro": centro, "titulo": titulo, "categoria": cat or "NAO IDENTIFICADA",
                             "emitido_utc": iso(upd), "lat": la, "lon": lo,
                             "link": link.get("href") if link is not None else None})
    if len(erros) == len(URL_TSU):
        return None, "; ".join("%s: %s" % kv for kv in erros.items())
    return {"ok": True, "consulta_utc": iso(agora()), "mensagens_24h": msgs, "erros_parciais": erros,
            "ressalva": "Informativo. Nao e sistema oficial de alerta. Atualizacao a cada ~15 min, sujeita a atraso."}, None


# ------------------------------------------------------------------ VULCOES
def secao_vulcoes(t0):
    destaques, erros, plumas = [], {}, []
    cat = {}
    bc, _ = baixar(URL_GVP, timeout=90)
    if bc:
        try:
            cat = {i["vnum"]: i for i in json.loads(bc).get("items", [])}
        except (ValueError, TypeError, KeyError):
            cat = {}
    PAIS_GVP = {"United States": "EUA", "Mexico": "México", "Guatemala": "Guatemala", "Ecuador": "Equador", "Colombia": "Colômbia",
                "Peru": "Peru", "Chile": "Chile", "Argentina": "Argentina", "Costa Rica": "Costa Rica", "Nicaragua": "Nicarágua",
                "El Salvador": "El Salvador", "Russia": "Rússia", "Japan": "Japão", "Indonesia": "Indonésia", "Italy": "Itália",
                "Iceland": "Islândia", "Papua New Guinea": "Papua-Nova Guiné", "Philippines": "Filipinas", "Vanuatu": "Vanuatu",
                "New Zealand": "Nova Zelândia", "Tonga": "Tonga", "Montserrat": "Montserrat", "Saint Vincent and the Grenadines": "São Vicente e Granadinas"}

    def cat_pais(vnum):
        p = (cat.get(vnum) or {}).get("country")
        return PAIS_GVP.get(p, p)
    b, err = baixar(URL_VAAC)
    if b:
        try:
            d = json.loads(b)
            for r in (d.get("active") or {}).values():
                cl = r.get("cloud") or {}
                fim = parse_iso(cl.get("displayableUntilUtc"))
                if cl.get("kind") != "observada" or not cl.get("displayable") or not fim or fim < t0:
                    continue
                topo = max((l.get("upperFL") or 0) for l in cl.get("layers") or [{}])
                v0 = r.get("volcano") or {}
                if topo > 0 and v0.get("lat") is not None:
                    plumas.append({"nome": (v0.get("identity") or {}).get("catalogName") or v0.get("name"),
                                   "pais": (cat_pais(v0.get("gvp")) or ""), "lat": v0.get("lat"), "lon": v0.get("lon"),
                                   "continente": continente(v0.get("lat"), v0.get("lon")),
                                   "topo_fl": topo, "topo_km": round(topo * 30.48 / 1000, 1),
                                   "fonte": "VAAC %s" % (r.get("advisory") or {}).get("centre", "").title(),
                                   "obs_utc": (r.get("advisory") or {}).get("observationUtc"), "valido_ate_utc": iso(fim)})
                if topo >= 300:
                    v = r.get("volcano") or {}
                    nome = (v.get("identity") or {}).get("catalogName") or v.get("name")
                    destaques.append({"criterio": "cinzas_observadas_FL300", "nome": nome, "lat": v.get("lat"),
                                      "lon": v.get("lon"), "topo_fl": topo, "topo_km": round(topo * 30.48 / 1000, 1),
                                      "fonte": "VAAC %s" % (r.get("advisory") or {}).get("centre", ""),
                                      "obs_utc": (r.get("advisory") or {}).get("observationUtc"),
                                      "valido_ate_utc": iso(fim)})
        except (ValueError, TypeError) as e:
            erros["VAAC"] = "json: %s" % e
    else:
        erros["VAAC"] = err
    b, err = baixar(URL_VULC)
    if b:
        try:
            src = json.loads(b).get("sources", {})
            for it in (src.get("usgs_hans") or {}).get("items", []):
                dt = parse_iso(it.get("sentUtc"))
                if (it.get("colorCode") or "").upper() == "RED" and dt and (t0 - dt).days <= 7:
                    g = cat.get(it.get("vnum")) or {}
                    destaques.append({"criterio": "codigo_vermelho_aviacao", "nome": it.get("name"),
                                      "lat": g.get("lat"), "lon": g.get("lon"), "fonte": "USGS",
                                      "emitido_utc": iso(dt)})
            for it in (src.get("geonet_val") or {}).get("items", []):
                if (it.get("level") or 0) >= 4:
                    destaques.append({"criterio": "geonet_nivel_%d" % it["level"], "nome": it.get("name"),
                                      "lat": it.get("lat"), "lon": it.get("lon"), "fonte": "GeoNet",
                                      "atividade": it.get("activity")})
        except (ValueError, TypeError) as e:
            erros["vulcoes"] = "json: %s" % e
    else:
        erros["vulcoes"] = err
    if len(erros) == 2:
        return None, "; ".join("%s: %s" % kv for kv in erros.items())
    vistos, unicos = set(), []
    for x in destaques:
        k = (x.get("nome") or "").lower()
        if k not in vistos:
            vistos.add(k)
            unicos.append(x)
    return {"ok": True, "consulta_utc": iso(agora()), "destaques": unicos, "plumas": plumas, "erros_parciais": erros,
            "criterio": "Cinzas OBSERVADAS a FL300 (~9 km) ou mais (VAAC), codigo de cor VERMELHO para aviacao (USGS) ou nivel GeoNet >= 4. A altura da pluma nao mede a magnitude da erupcao."}, None


CHUVA_NA_TELA = False   # liga a cena de chuva na live (so depois de conferir a cobertura real do SYNOP/WIS2)
VALIDADE_CHUVA_MIN = {"1h": 130, "24h": 6 * 60}
LIMITE_CHUVA = {"1h": 150.0, "24h": 1000.0}
CONFIRMAR_ACIMA = {"1h": 20.0, "24h": 100.0}


def candidatos_synop(wis2, paises):
    """Observacoes SYNOP (WIS2) -> candidatos de chuva 1 h e 24 h, com nome e pais."""
    por_wmo = {e["wmo"]: (icao, e) for icao, e in ESTACOES.items() if e.get("wmo")}
    grade = {}
    for icao, e in ESTACOES.items():
        if e.get("lat") is not None and e.get("lon") is not None:
            grade.setdefault((int(e["lat"] // 2), int(e["lon"] // 2)), []).append(e)

    def pais_perto(la, lo):
        melhor, dmin = None, 150.0
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                for e in grade.get((int(la // 2) + di, int(lo // 2) + dj), []):
                    d = dist_km(la, lo, e["lat"], e["lon"])
                    if d < dmin:
                        melhor, dmin = e, d
        return melhor
    out = []
    for o in (wis2 or {}).get("obs", []):
        la, lo = o.get("lat"), o.get("lon")
        if la is None or lo is None or not (-90 <= la <= 90 and -180 <= lo <= 180):
            continue
        wmo = ("%02d%03d" % (o["bloco"], o["est"])) if o.get("bloco") is not None and o.get("est") is not None else ""
        e = (por_wmo.get(wmo) or (None, None))[1] or pais_perto(la, lo)
        cod = (e or {}).get("pais", "")
        pais = paises.get(cod, cod)
        if cod == "US" and (e or {}).get("uf"):
            pais = "%s, EUA" % e["uf"]
        nome = o.get("nome") or (limpar_nome((e or {}).get("nome")) if e else None) or ("estacao %s" % wmo if wmo else "estacao SYNOP")
        wx = o.get("wx")
        chuva_tempo = isinstance(wx, (int, float)) and (50 <= wx <= 99 or 20 <= wx <= 27 or 80 <= wx <= 99)
        chave = "S:" + (o.get("wsi") or wmo or "%.2f,%.2f" % (la, lo))
        for janela, k in (("1h", "p1"), ("24h", "p24")):
            v = o.get(k)
            if v is None or v <= 0:
                continue
            out.append({"chave": chave, "janela": janela, "valor": round(float(v), 1), "lat": round(la, 3), "lon": round(lo, 3),
                        "obs_utc": o.get("obs_utc"), "local": ("%s, %s" % (nome, pais)) if pais else nome,
                        "chuva_no_tempo": bool(chuva_tempo), "fonte": "SYNOP", "pais_cod": cod})
    return out


def combinar_chuva(sec, ant_m, wis2, paises, t0):
    """Junta METAR + SYNOP (WIS2) + memoria da execucao anterior; controle de qualidade; extremos por continente."""
    mem = {}
    for c in (ant_m.get("chuva_memoria") or []) + CHUVA_METAR + candidatos_synop(wis2, paises):
        dt = parse_iso(c.get("obs_utc"))
        if dt is None or (t0 - dt).total_seconds() / 60 > VALIDADE_CHUVA_MIN[c["janela"]] or dt > t0 + timedelta(minutes=15):
            continue
        k = (c["chave"], c["janela"])
        if k not in mem or parse_iso(mem[k]["obs_utc"]) <= dt:
            mem[k] = c
    validos = list(mem.values())
    suspeitos = []

    def confirmado(c):
        if c["valor"] > LIMITE_CHUVA[c["janela"]]:
            return "acima do limite fisico"
        if c["valor"] < CONFIRMAR_ACIMA[c["janela"]] or c.get("chuva_no_tempo"):
            return None
        viz = [x for x in validos if x is not c and x["janela"] == c["janela"] and x["valor"] >= 1
               and dist_km(c["lat"], c["lon"], x["lat"], x["lon"]) <= 300]
        return None if viz else "acumulado alto sem chuva no boletim nem em estacao vizinha"
    por_cont = {cn: {"1h": None, "24h": None, "n1h": 0, "n24h": 0} for cn in CONTINENTES}
    glob = {"1h": None, "24h": None}
    for c in sorted(validos, key=lambda x: -x["valor"]):
        motivo = confirmado(c)
        if motivo:
            if len(suspeitos) < 20:
                suspeitos.append({"local": c["local"], "fonte": c["fonte"], "janela": c["janela"], "valor": c["valor"], "motivo": motivo})
            continue
        cn = continente(c["lat"], c["lon"])
        if cn not in por_cont:
            continue
        reg = {"tipo": "chuva_" + c["janela"], "valor": c["valor"], "unidade": "mm", "icao": c.get("icao") or c["chave"],
               "local": c["local"], "continente": cn, "lat": c["lat"], "lon": c["lon"], "obs_utc": c["obs_utc"], "fonte": c["fonte"]}
        por_cont[cn]["n" + c["janela"]] += 1
        if por_cont[cn][c["janela"]] is None:
            por_cont[cn][c["janela"]] = reg
        if glob[c["janela"]] is None:
            glob[c["janela"]] = reg
    for cn in CONTINENTES:
        b = sec["continentes"].setdefault(cn, {})
        b["chuva_1h"], b["chuva_24h"], b["com_chuva_1h"] = por_cont[cn]["1h"], por_cont[cn]["24h"], por_cont[cn]["n1h"]
        b["com_chuva_24h"] = por_cont[cn]["n24h"]
    sec["global"]["chuva_1h"], sec["global"]["chuva_24h"] = glob["1h"], glob["24h"]
    sec["global"]["com_chuva_1h"] = sum(1 for c in validos if c["janela"] == "1h")
    sec["global"]["com_chuva_24h"] = sum(1 for c in validos if c["janela"] == "24h")
    fontes = {}
    for c in validos:
        fontes["%s_%s" % (c["fonte"], c["janela"])] = fontes.get("%s_%s" % (c["fonte"], c["janela"]), 0) + 1
    sec["chuva_diag"] = {"wis2": {k: v for k, v in (wis2 or {}).items() if k != "obs"} if wis2 else {"estado": "sem arquivo"},
                         "estacoes_com_chuva_por_fonte": fontes, "suspeitos": suspeitos,
                         "por_continente": {cn: {"1h": por_cont[cn]["n1h"], "24h": por_cont[cn]["n24h"]} for cn in CONTINENTES}}
    sec["chuva_memoria"] = validos


def retirar_chuva_da_tela(sec):
    """Move a chuva para 'chuva_estudo' (guardada para analise). A live pula a cena por falta de campos."""
    est = {"global": {}, "continentes": {}, "motivo": "em teste: cobertura do SYNOP/WIS2 sendo conferida"}
    for k in ("chuva_1h", "chuva_24h", "com_chuva_1h", "com_chuva_24h"):
        est["global"][k] = sec["global"].pop(k, None)
    for c, b in sec["continentes"].items():
        est["continentes"][c] = {k: b.pop(k, None) for k in ("chuva_1h", "chuva_24h", "com_chuva_1h", "com_chuva_24h")}
    sec["chuva_estudo"] = est


# ------------------------------------------------------------------ MONTAGEM
def main(saida):
    t0 = agora()
    pasta = os.path.dirname(os.path.abspath(__file__))
    try:
        paises = json.load(open(os.path.join(pasta, "paises_pt.json"), encoding="utf-8"))
    except (OSError, ValueError):
        paises = {}
    anterior = {}
    b, _ = baixar(URL_ANTERIOR + "?t=%d" % int(time.time()), timeout=30)
    if b:
        try:
            anterior = json.loads(b)
        except ValueError:
            anterior = {}
    out = {"versao_esquema": VERSAO_ESQUEMA, "produto": "Vista da Terra — Extremos Globais — V1 experimental",
           "gerado_utc": iso(t0), "fontes": {}}
    for nome, f in (("metar", lambda: secao_metar(t0, paises)), ("ciclones", lambda: secao_ciclones(t0)),
                    ("tsunami", lambda: secao_tsunami(t0)), ("vulcoes", lambda: secao_vulcoes(t0))):
        t1 = time.time()
        try:
            sec, err = f()
        except Exception as e:  # noqa: BLE001
            sec, err = None, "%s: %s" % (type(e).__name__, str(e)[:160])
        if sec is None:
            velho = anterior.get(nome)
            if velho:
                velho = dict(velho)
                velho["herdado"] = True
                velho["erro_atual"] = err
                out[nome] = velho
            else:
                out[nome] = {"ok": False, "erro_atual": err}
            out["fontes"][nome] = {"estado": "falha", "erro": err}
        else:
            if nome == "metar":
                wis2 = None
                caminho = os.environ.get("WIS2_CHUVA")
                if caminho and os.path.exists(caminho):
                    try:
                        wis2 = json.load(open(caminho, encoding="utf-8"))
                    except ValueError:
                        wis2 = {"erro": "arquivo WIS2 invalido"}
                combinar_chuva(sec, anterior.get("metar") or {}, wis2, paises, t0)
                if not CHUVA_NA_TELA:
                    retirar_chuva_da_tela(sec)
            out[nome] = sec
            out["fontes"][nome] = {"estado": "ok", "segundos": round(time.time() - t1, 1)}
        print("%-9s %s" % (nome, out["fontes"][nome]))
    tmp = saida + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fo:
        json.dump(out, fo, ensure_ascii=False, separators=(",", ":"))
    json.load(open(tmp, encoding="utf-8"))  # valida antes de substituir
    os.replace(tmp, saida)
    print("gerado", saida, os.path.getsize(saida), "bytes")
    # so falha o job se NADA foi gerado de novo (preserva o ultimo valido)
    return 0 if any(v["estado"] == "ok" for v in out["fontes"].values()) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "painel_v1.json"))
