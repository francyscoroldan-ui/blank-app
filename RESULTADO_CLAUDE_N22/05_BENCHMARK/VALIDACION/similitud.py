# Casi duplicados: Jaccard de 3-gramas de palabras + difflib ratio sobre texto normalizado del caso.
import json, re, os, sys, unicodedata, difflib, itertools
BASE = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(BASE, sys.argv[1] if len(sys.argv) > 1 else "salida")

def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()
    return re.findall(r"[a-z0-9]+", s)

def case_text(c):
    parts = [m["texto"] for m in c["entradas"]]
    if "datos_del_caso" in c:
        parts.append(json.dumps(c["datos_del_caso"], ensure_ascii=False))
    return " ".join(parts)

cases = [json.loads(l) for l in open(os.path.join(SAL, "CASOS.jsonl"), encoding="utf-8")]
toks = {c["id"]: norm(case_text(c)) for c in cases}
grams = {k: set(zip(v, v[1:], v[2:])) for k, v in toks.items()}
strs = {k: " ".join(v) for k, v in toks.items()}
meta = {c["id"]: c for c in cases}
ids = [c["id"] for c in cases]
rows = []
for a, b in itertools.combinations(ids, 2):
    ga, gb = grams[a], grams[b]
    j = len(ga & gb) / len(ga | gb) if (ga | gb) else 0.0
    sm = difflib.SequenceMatcher(None, strs[a], strs[b], autojunk=False)
    if sm.real_quick_ratio() < 0.3 and j < 0.1:
        r = sm.real_quick_ratio()
    else:
        r = sm.ratio()
    rows.append((j, r, a, b))
rows_sorted = sorted(rows, key=lambda x: (-x[0], -x[1]))
def par(a, b):
    return meta[a]["conjunto"] != meta[b]["conjunto"]
out = {"pares_totales": len(rows), "top20_jaccard": [], "top20_ratio": [],
       "dev_reserva_umbral": [], "umbral": {"jaccard": 0.35, "ratio": 0.6}}
for j, r, a, b in rows_sorted[:20]:
    out["top20_jaccard"].append({"a": a, "b": b, "conjuntos": f"{meta[a]['conjunto']}-{meta[b]['conjunto']}", "jaccard": round(j, 3), "ratio": round(r, 3)})
for j, r, a, b in sorted(rows, key=lambda x: -x[1])[:20]:
    out["top20_ratio"].append({"a": a, "b": b, "conjuntos": f"{meta[a]['conjunto']}-{meta[b]['conjunto']}", "jaccard": round(j, 3), "ratio": round(r, 3)})
for j, r, a, b in rows:
    if par(a, b) and (j > 0.35 or r > 0.6):
        out["dev_reserva_umbral"].append({"a": a, "b": b, "jaccard": round(j, 3), "ratio": round(r, 3),
                                          "marca_jaccard": j > 0.35, "marca_ratio": r > 0.6})
out["max_jaccard_dev_reserva"] = max((round(j,3), a, b) for j, r, a, b in rows if par(a, b))
out["max_ratio_dev_reserva"] = max((round(r,3), a, b) for j, r, a, b in rows if par(a, b))
out["n_pares_mismo_conjunto_sobre_umbral"] = sum(1 for j, r, a, b in rows if not par(a, b) and (j > 0.35 or r > 0.6))
json.dump(out, open(os.path.join(SAL, "similitud.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("pares", len(rows))
print("TOP20 jaccard"); [print(x) for x in out["top20_jaccard"]]
print("TOP20 ratio"); [print(x) for x in out["top20_ratio"]]
print("dev-reserva sobre umbral:", len(out["dev_reserva_umbral"])); [print(x) for x in out["dev_reserva_umbral"]]
print("max dev-res", out["max_jaccard_dev_reserva"], out["max_ratio_dev_reserva"])
print("mismo conjunto sobre umbral:", out["n_pares_mismo_conjunto_sobre_umbral"])
