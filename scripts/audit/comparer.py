#!/usr/bin/env python3
"""Compare les valeurs retenues au relevé brut du vérificateur. Aucun modèle de langage.

Usage : comparer.py valeurs-retenues.json releve-verificateur-brut.md rapport.md
Règle : un relevé absent ou non lu vaut « non vérifiable » ; tout écart vaut « divergent ».
Valeur ponctuelle : le document cite un seul nombre (min = max au relevé). Il concorde
avec une borne haute seule si le nombre est identique ; le rapport le signale.
Limite : les conditions d'application sont affichées, pas jugées par le script.
"""
import json, re, sys

UNITES = {"% HR": "%", "% de certitude": "%"}
norm = lambda u: UNITES.get(u, u)

def verdict(r, v):
    if v is None or v.get("status") != "lu" or not v.get("quote"):
        return "non vérifiable", "source non lue par le vérificateur"
    if "keywords" in r:
        manque = [k for k in r["keywords"] if k.lower() not in (v.get("text") or "").lower()]
        return ("divergent", "absent du relevé : " + ", ".join(manque)) if manque else ("concordant", "")
    if norm(r["unit"]) != norm(v.get("unit")):
        return "divergent", f"unité {r['unit']} / {v.get('unit')}"
    if (r["min"], r["max"]) == (v["min"], v["max"]):
        return "concordant", ""
    if r["min"] is None and v["min"] == v["max"] == r["max"]:
        return "concordant", "valeur ponctuelle dans la source"
    return "divergent", "valeurs différentes"

def main(fr, fv, out):
    retenues = json.load(open(fr, encoding="utf8"))
    brut = open(fv, encoding="utf8").read()
    releve = {x["id"]: x for x in json.loads(re.search(r"```json\s*(.*?)```", brut, re.S).group(1))}
    aff = lambda x: x.get("text") if x.get("min") is None and x.get("max") is None else f"{x['min']} à {x['max']} {x['unit']}"
    L = ["# Comparaison par script", "", "Généré par `scripts/audit/comparer.py`. Ne pas modifier à la main.", "",
         "| Id | Paramètre | Retenu | Relevé à l'aveugle | Verdict | Remarque | Conditions relevées |", "|---|---|---|---|---|---|---|"]
    n = {}
    for r in retenues:
        v = releve.get(r["id"])
        d, m = verdict(r, v)
        n[d] = n.get(d, 0) + 1
        L.append(f"| {r['id']} | `{r['param']}` | {aff(r)} | {aff(v) if v else '—'} | **{d}** | {m} | {(v or {}).get('conditions', '')} |")
    L += ["", "Total : " + ", ".join(f"{k} {c}" for k, c in sorted(n.items())) + f", sur {len(retenues)}."]
    open(out, "w", encoding="utf8").write("\n".join(L).replace("None à ", "max ") + "\n")
    print(L[-1])
    return 0 if set(n) == {"concordant"} else 1

if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
