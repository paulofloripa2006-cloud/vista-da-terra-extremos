"""FASE 0 — gera relatorio/fase0.md com os numeros medidos ate agora."""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from comum import agora, iso, ler_json, mediana, percentil  # noqa: E402


def ler(dirdados, nome):
    regs = []
    for p in sorted(glob.glob(os.path.join(dirdados, "logs", nome, "*.jsonl"))):
        with open(p, encoding="utf-8") as f:
            for l in f:
                try:
                    regs.append(json.loads(l))
                except ValueError:
                    pass
    return regs


def f(x, nd=1):
    return "—" if x is None else (("%." + str(nd) + "f") % x if isinstance(x, float) else str(x))


def main(dirdados):
    t0 = agora()
    L = ["# Vista da Terra — Observatório Mundial de Extremos — Fase 0", "",
         "Relatório gerado automaticamente em %s (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado." % iso(t0), ""]

    m = ler(dirdados, "metar")
    L += ["## 1. METAR/SPECI (NOAA AWC)", ""]
    if m:
        ok = [r for r in m if r.get("ok")]
        L.append("- Execuções: %d | sucesso: %d (%.1f%%)" % (len(m), len(ok), 100.0 * len(ok) / len(m)))
        L.append("- Atraso do agendamento do GitHub: mediana %s min, p90 %s min" % (
            f(mediana([r["atraso_cron_min"] for r in m])), f(percentil([r["atraso_cron_min"] for r in m], 90))))
        if ok:
            u = ok[-1]
            L.append("- Última execução: %d estações | com temperatura %d | com rajada %d | com neve %d | SPECI %d | com precipitação %d" % (
                u["estacoes"], u["com_temp"], u["com_rajada"], u["com_neve"], u["speci"], u["com_precip"]))
            L.append("- Formato lido: %s | linhas no cache %d | observações únicas %d" % (u["formato"], u["linhas"], u["obs_unicas"]))
            L.append("- Latência (1ª aparição − horário da obs., resolução 15 min): mediana %s min, p90 %s min (medianas das execuções)" % (
                f(mediana([r["latencia_med_min"] for r in ok])), f(mediana([r["latencia_p90_min"] for r in ok]))))
            L.append("- Estações distintas vistas no período: %d" % max(r["registro_estacoes"] for r in ok))
            L.append("- Por região (última execução): " + ", ".join("%s %d" % kv for kv in sorted(u["por_regiao"].items(), key=lambda kv: -kv[1])))
        reg = ler_json(os.path.join(dirdados, "estado", "metar_estacoes.json"), {})
        if reg:
            freq = {}
            for e in reg.values():
                ints = e.get("int", {})
                if sum(ints.values()) >= 3:
                    dom = max(ints, key=ints.get)
                    freq[dom] = freq.get(dom, 0) + 1
            L.append("- Intervalo dominante entre relatórios (estações com ≥3 intervalos): " + ", ".join("%s: %d" % kv for kv in sorted(freq.items())))
            L.append("- Estações que emitiram SPECI no período: %d" % sum(1 for e in reg.values() if e.get("speci")))
    else:
        L.append("- Sem execuções ainda.")
    L.append("")

    w = ler(dirdados, "wis2")
    L += ["## 2. WMO WIS 2.0 (SYNOP/BUFR)", ""]
    if w:
        con = {}
        for r in w:
            for c in r.get("conexoes", []):
                k = c["host"]
                con.setdefault(k, [0, 0])
                con[k][0] += 1
                con[k][1] += 1 if c["conectou"] else 0
        L.append("- Conexão com Global Brokers: " + "; ".join("%s %d/%d" % (k, v[1], v[0]) for k, v in con.items()))
        ok = [r for r in w if r.get("ok")]
        L.append("- Escutas bem-sucedidas: %d de %d" % (len(ok), len(w)))
        if ok:
            u = ok[-1]
            L.append("- Última escuta (%s min via %s): %d mensagens únicas, %d estações distintas, %d centros publicadores" % (
                f(u["minutos_escuta"]), u["broker"], u["mensagens_unicas"], u["estacoes_distintas"], u["centros"]))
            L.append("- Subtópicos: " + ", ".join("%s %d" % kv for kv in sorted(u["por_subtopico"].items(), key=lambda kv: -kv[1])[:8]))
            L.append("- Latência (pubtime − datetime): mediana %s min, p90 %s min" % (f(u["latencia_med_min"]), f(u["latencia_p90_min"])))
            L.append("- Por região (estações da última escuta): " + ", ".join("%s %d" % kv for kv in sorted(u["por_regiao"].items(), key=lambda kv: -kv[1])))
            L.append("- Estações WIS2 distintas acumuladas: %d" % max(r["registro_estacoes"] for r in ok))
            b = u.get("amostra_bufr")
            if b:
                L.append("- Amostra BUFR SYNOP: baixados %d, decodificados %d; presença: %s" % (
                    b["baixados"], b["decodificados"], ", ".join("%s %d" % kv for kv in b["presenca"].items())))
                if b["falhas"]:
                    L.append("  - Falhas: %s" % "; ".join(b["falhas"][:5]))
        else:
            erros = [r.get("erro") for r in w if r.get("erro")]
            if erros:
                L.append("- Erro: %s" % erros[-1])
    else:
        L.append("- Sem execuções ainda.")
    L.append("")

    h = ler(dirdados, "horario")
    L += ["## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP", ""]
    if h:
        agg = {}
        for r in h:
            for it in r["fontes"]:
                a = agg.setdefault(it["nome"], {"n": 0, "ok": 0, "seg": [], "ult": None, "erro": None, "cors": None})
                if it.get("cors"):
                    a["cors"] = it["cors"]
                a["n"] += 1
                a["ok"] += 1 if it.get("ok") else 0
                if it.get("segundos") is not None:
                    a["seg"].append(it["segundos"])
                if it.get("ok"):
                    a["ult"] = it.get("info")
                else:
                    a["erro"] = it.get("erro") or it.get("erro_leitura") or ("HTTP %s" % it.get("status"))
        L.append("| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |")
        L.append("|---|---|---|---|---|")
        for k, a in agg.items():
            info = json.dumps(a["ult"], ensure_ascii=False)[:160] if a["ult"] is not None else (a["erro"] or "")
            L.append("| %s | %d/%d | %s | %s | %s |" % (k, a["ok"], a["n"], f(mediana(a["seg"])), a["cors"] or "não", info.replace("|", "/")))
    else:
        L.append("- Sem execuções ainda.")
    L.append("")

    d = ler(dirdados, "diario")
    L += ["## 4. Oceano, climatologia e satélite (testes diários)", ""]
    if d:
        u = d[-1]
        for k in ("oisst", "crw", "ghcnd", "ghcnh", "imerg"):
            v = dict(u.get(k, {}))
            v.pop("tentativas", None)
            L.append("- **%s**: `%s`" % (k.upper(), json.dumps(v, ensure_ascii=False)[:700]))
            if k in ("ghcnh", "imerg"):
                for t in (u.get(k, {}).get("tentativas") or [])[:4]:
                    L.append("  - %s → %s %s" % (t.get("url"), t.get("status"), t.get("erro") or ""))
    else:
        L.append("- Sem execuções ainda.")
    L.append("")

    os.makedirs(os.path.join(dirdados, "relatorio"), exist_ok=True)
    with open(os.path.join(dirdados, "relatorio", "fase0.md"), "w", encoding="utf-8") as fo:
        fo.write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "dados"))
