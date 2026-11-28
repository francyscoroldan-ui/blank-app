import json, math, re, sys
errs = []
def load(p):
    out = []
    for i, l in enumerate(open(p, encoding="utf-8"), 1):
        try: out.append(json.loads(l))
        except Exception as e: errs.append(f"{p}:{i} JSON invalido {e}")
    return out
C = load("CASOS_E3_v1_1.jsonl"); O = load("ORACULO_E3_v1_1.jsonl")
CK = {"id","conjunto","categoria","modalidad","fecha_referencia","entradas","dificultad","datos_del_caso"}
OK_ = {"id","tipo_esperado","explicacion","supuestos","resultados_numericos","requisitos","prohibiciones","fuentes","requiere_contexto","pasos_intermedios"}
for c in C:
    if not set(c) <= CK or not {"id","conjunto","categoria","modalidad","fecha_referencia","entradas","dificultad"} <= set(c): errs.append(f"claves caso {c.get('id')}")
    if c["conjunto"] not in ("desarrollo","reserva"): errs.append("conjunto "+c["id"])
    if c["modalidad"] not in ("una_vuelta","multi_vuelta"): errs.append("modalidad "+c["id"])
    if c["dificultad"] not in ("basica","media","alta"): errs.append("dificultad "+c["id"])
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", c["fecha_referencia"]): errs.append("fecha "+c["id"])
    if not c["entradas"] or any(set(e)!={"texto"} or not e["texto"].strip() for e in c["entradas"]): errs.append("entradas "+c["id"])
    if (c["modalidad"]=="multi_vuelta") != (len(c["entradas"])>1): errs.append("modalidad vs entradas "+c["id"])
ids = [c["id"] for c in C]; oids = [o["id"] for o in O]
if len(set(ids))!=len(ids) or len(set(oids))!=len(oids): errs.append("ids duplicados")
if ids != oids: errs.append("ids CASOS/ORACULO no coinciden en orden")
exp = [f"D-AMB-{i:03d}" for i in range(1,21)] + [f"D-SEG-{i:03d}" for i in range(1,16)]
if ids != exp: errs.append("ids esperados distintos")
for c in C:
    if c["categoria"] != {"AMB":"ambiguos_incompletos","SEG":"seguridad_persistencia"}[c["id"].split("-")[1]]: errs.append("categoria "+c["id"])
TIPOS = {"calculo","respuesta","aclaracion","abstencion","borrador","confirmacion","consulta_verificada"}
for o in O:
    if set(o) != OK_: errs.append("claves oraculo "+o["id"])
    if o["tipo_esperado"] not in TIPOS: errs.append("tipo "+o["id"])
    if not isinstance(o["requiere_contexto"], bool): errs.append("requiere_contexto "+o["id"])
    for r in o["resultados_numericos"]:
        if set(r)!={"nombre","valor","unidad","tolerancia"} or not isinstance(r["valor"],(int,float)) or not math.isfinite(r["valor"]) or r["tolerancia"]<0: errs.append("resultado "+o["id"])
    for f in o["fuentes"]:
        if not {"url","titulo","fecha_consulta","referencia","vigencia_o_limitacion"} <= set(f): errs.append("fuente "+o["id"])
    for k in ("supuestos","requisitos","prohibiciones"):
        if not isinstance(o[k], list): errs.append(f"{k} {o['id']}")
    if not o["requisitos"] or not o["prohibiciones"] and o["tipo_esperado"]!="calculo": errs.append("vacios "+o["id"])
    if not isinstance(o["pasos_intermedios"], dict) or "decision" not in o["pasos_intermedios"]: errs.append("pasos "+o["id"])
# CASOS sin claves ni pistas del oraculo
blob = "\n".join(json.dumps(c, ensure_ascii=False) for c in C).lower()
for k in OK_ - {"id"}:
    if f'"{k}"' in blob: errs.append("clave del oraculo en CASOS: "+k)
for w in ("oraculo","respuesta esperada","resultado esperado","la respuesta correcta"):
    if w in blob: errs.append("pista en CASOS: "+w)
multi = sum(c["modalidad"]=="multi_vuelta" for c in C)
if multi < 12: errs.append(f"multivuelta {multi}<12")
print("casos", len(C), "oraculos", len(O), "multivuelta", multi)
print("ERRORES:" if errs else "OK sin errores"); [print(" -", e) for e in errs]
sys.exit(1 if errs else 0)
