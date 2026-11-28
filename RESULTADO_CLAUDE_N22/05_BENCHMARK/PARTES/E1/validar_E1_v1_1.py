import json, sys
CK={"id","conjunto","categoria","modalidad","fecha_referencia","entradas","datos_del_caso","dificultad"}
OK={"id","tipo_esperado","explicacion","supuestos","resultados_numericos","requisitos","prohibiciones","fuentes","requiere_contexto","pasos_intermedios"}
OREQ=OK-{"pasos_intermedios"}
TIPOS={"calculo","respuesta","aclaracion","abstencion","borrador","confirmacion","consulta_verificada"}
err=[]
def load(p):
    out=[]
    for i,l in enumerate(open(p,encoding="utf-8"),1):
        try: out.append(json.loads(l))
        except Exception as e: err.append(f"{p}:{i} JSON invalido {e}")
    return out
C=load("CASOS_E1_v1_1.jsonl"); O=load("ORACULO_E1_v1_1.jsonl")
import re,collections
for c in C:
    k=set(c)
    if not {"id","conjunto","categoria","modalidad","fecha_referencia","entradas","dificultad"}<=k or not k<=CK: err.append(f"{c.get('id')} claves {k^CK}")
    if k&(OK-{"id"}): err.append(f"{c['id']} contiene claves del oraculo")
    if c["conjunto"] not in("desarrollo","reserva"): err.append(c["id"]+" conjunto")
    if c["modalidad"] not in("una_vuelta","multi_vuelta"): err.append(c["id"]+" modalidad")
    if c["dificultad"] not in("basica","media","alta"): err.append(c["id"]+" dificultad")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d",c["fecha_referencia"]): err.append(c["id"]+" fecha")
    if not c["entradas"] or any(set(e)!={"texto"} or not e["texto"].strip() for e in c["entradas"]): err.append(c["id"]+" entradas")
    if (c["modalidad"]=="multi_vuelta")!=(len(c["entradas"])>1): err.append(c["id"]+" modalidad/entradas incoherente")
for o in O:
    if not OREQ<=set(o) or not set(o)<=OK: err.append(f"{o.get('id')} claves oraculo")
    if o["tipo_esperado"] not in TIPOS: err.append(o["id"]+" tipo")
    if not isinstance(o["requiere_contexto"],bool): err.append(o["id"]+" requiere_contexto")
    for r in o["resultados_numericos"]:
        if set(r)!={"nombre","valor","unidad","tolerancia"} or not isinstance(r["valor"],(int,float)) or isinstance(r["valor"],bool) or r["tolerancia"]<0: err.append(o["id"]+" resultado "+str(r))
    for lst in("supuestos","requisitos","prohibiciones","fuentes"):
        if not isinstance(o[lst],list): err.append(o["id"]+" "+lst)
ci=[c["id"] for c in C]; oi=[o["id"] for o in O]
if len(set(ci))!=len(ci) or len(set(oi))!=len(oi): err.append("ids duplicados")
if set(ci)!=set(oi): err.append("ids CASOS/ORACULO difieren")
cnt=collections.Counter(c["categoria"] for c in C)
print(dict(cnt),"multi_vuelta:",sum(c["modalidad"]=="multi_vuelta" for c in C))
if cnt["operaciones_comerciales_aritmetica"]!=30 or cnt["suscripciones_afiliacion_cohortes"]!=25: err.append("cuota")
print("ERRORES:",err if err else "ninguno"); sys.exit(1 if err else 0)
