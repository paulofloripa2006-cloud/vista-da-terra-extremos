"""Vista da Terra — Observatorio Mundial de Extremos — FASE 0 (so testes).
Funcoes comuns aos coletores de teste. Nenhum coletor desta fase detecta
eventos nem alimenta live alguma: so mede acesso, cobertura e latencia.
"""
import gzip
import io
import json
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

UA = "VistaDaTerra-Observatorio-Fase0/1.0 (+https://github.com/paulofloripa2006-cloud/vista-da-terra-extremos)"


def agora():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ") if dt else None


def parse_iso(s):
    """Aceita 2026-12-12T17:50:00Z, com milissegundos ou com offset."""
    if not s:
        return None
    s = str(s).strip().replace(" ", "T")
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        try:
            dt = datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S")
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def baixar(url, timeout=60, headers=None, metodo="GET", max_bytes=None):
    """Retorna dict com status, bytes, tempo e o conteudo (bytes) ou erro."""
    h = {"User-Agent": UA, "Accept-Encoding": "identity"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h, method=metodo)
    t0 = time.time()
    out = {"url": url, "status": None, "bytes": 0, "segundos": None, "erro": None, "conteudo": b""}
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            out["status"] = getattr(r, "status", None) or 200  # ftp nao informa status
            out["tipo"] = r.headers.get("Content-Type")
            out["last_modified"] = r.headers.get("Last-Modified")
            out["content_length"] = r.headers.get("Content-Length")
            out["cors"] = r.headers.get("Access-Control-Allow-Origin")
            if metodo != "HEAD":
                dados = r.read(max_bytes) if max_bytes else r.read()
                out["conteudo"] = dados
                out["bytes"] = len(dados)
    except urllib.error.HTTPError as e:
        out["status"] = e.code
        out["erro"] = "HTTP %s" % e.code
    except Exception as e:  # noqa: BLE001 — fase de teste: registrar tudo
        out["erro"] = "%s: %s" % (type(e).__name__, str(e)[:200])
    out["segundos"] = round(time.time() - t0, 2)
    return out


def descomprimir_se_gzip(b):
    if b[:2] == b"\x1f\x8b":
        return gzip.GzipFile(fileobj=io.BytesIO(b)).read()
    return b


def sem_conteudo(r):
    return {k: v for k, v in r.items() if k != "conteudo"}


def anexar_jsonl(caminho, obj):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n")


def ler_json(caminho, padrao):
    try:
        with open(caminho, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return padrao


def gravar_json(caminho, obj, linha_por_chave=False):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        if linha_por_chave and isinstance(obj, dict):
            # uma linha por chave: diffs pequenos no git
            f.write("{\n")
            chaves = sorted(obj)
            for i, k in enumerate(chaves):
                f.write(json.dumps(k) + ":" + json.dumps(obj[k], separators=(",", ":"), ensure_ascii=False))
                f.write(",\n" if i < len(chaves) - 1 else "\n")
            f.write("}\n")
        else:
            json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, caminho)


def mediana(v):
    v = sorted(x for x in v if x is not None)
    if not v:
        return None
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def percentil(v, p):
    v = sorted(x for x in v if x is not None)
    if not v:
        return None
    k = min(len(v) - 1, max(0, int(round(p / 100.0 * (len(v) - 1)))))
    return v[k]


def regiao(lat, lon):
    """Regiao aproximada (so para contagem de cobertura na Fase 0)."""
    if lat is None or lon is None:
        return "?"
    if lat < -60:
        return "Antartida"
    if -170 <= lon < -30:
        if lat >= 13:
            return "America do Norte"
        if lat >= 7 and lon < -77:
            return "America Central/Caribe"
        if lat >= 10:
            return "America Central/Caribe"
        return "America do Sul"
    if -30 <= lon < 60:
        if lat >= 35 and lon < 45:
            return "Europa"
        if lat >= 12 and lon >= 34:
            return "Oriente Medio"
        return "Africa"
    if 60 <= lon < 180 or lon < -170:
        if lat < -10 and lon >= 110:
            return "Oceania"
        if lat < 0 and lon > 150:
            return "Oceania"
        if lat >= 50:
            return "Asia Norte/Siberia"
        if lat >= 35 and lon < 90:
            return "Asia Central"
        return "Asia"
    return "?"
