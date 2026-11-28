# Escribe PARTICION.json (ids por conjunto) y SHA256_EXAMEN.txt desde salida/.
import json, os, sys, collections, hashlib
BASE = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(BASE, sys.argv[1] if len(sys.argv) > 1 else "salida")
C = [json.loads(l) for l in open(os.path.join(SAL, "CASOS.jsonl"), encoding="utf-8")]
dev = [c["id"] for c in C if c["conjunto"] == "desarrollo"]
res = [c["id"] for c in C if c["conjunto"] == "reserva"]
assert not set(dev) & set(res)
cat = collections.Counter((c["conjunto"], c["categoria"]) for c in C)
part = {
    "fuente": "salida/CASOS.jsonl (union E1..E4)",
    "desarrollo": {"n": len(dev), "ids": dev},
    "reserva": {"n": len(res), "ids": res},
    "total": len(C),
    "conteo_por_conjunto_y_categoria": {
        cs: {cat_: cat[(cs, cat_)] for (c_, cat_) in set(cat) if c_ == cs} for cs in ["desarrollo", "reserva"]},
    "interseccion_vacia": True,
}
with open(os.path.join(SAL, "PARTICION.json"), "w", encoding="utf-8") as f:
    json.dump(part, f, ensure_ascii=False, indent=1)
    f.write("\n")
