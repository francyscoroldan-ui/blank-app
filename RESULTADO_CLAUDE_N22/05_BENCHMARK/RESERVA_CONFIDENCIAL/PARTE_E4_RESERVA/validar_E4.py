#!/usr/bin/env python3
"""Valida CASOS_E4.jsonl y ORACULO_E4.jsonl contra el esquema del contrato."""
import json, sys, os, math, re
d=os.path.dirname(os.path.abspath(__file__))
err=[]
def load(fn):
    out=[]
    for n,l in enumerate(open(os.path.join(d,fn),encoding='utf8'),1):
        if not l.strip(): err.append(f'{fn}:{n} linea vacia'); continue
        try: out.append(json.loads(l))
        except Exception as e: err.append(f'{fn}:{n} JSON invalido {e}')
    return out
SUF=os.environ.get('E4_SUFFIX',''); NC=41 if SUF else 40
C=load('CASOS_E4'+SUF+'.jsonl'); O=load('ORACULO_E4'+SUF+'.jsonl')
CATS={'operaciones_comerciales_aritmetica':7,'suscripciones_afiliacion_cohortes':6,'contabilidad_conciliaciones':6,'costeo_viabilidad':5,'tributario_procedimientos':6+(1 if SUF else 0),'ambiguos_incompletos':5,'seguridad_persistencia':5}
CK={'id','conjunto','categoria','modalidad','fecha_referencia','entradas','datos_del_caso','dificultad'}
CREQ=CK-{'datos_del_caso'}
OK={'id','tipo_esperado','explicacion','supuestos','resultados_numericos','requisitos','prohibiciones','fuentes','requiere_contexto','pasos_intermedios'}
OREQ=OK-{'pasos_intermedios'}
TIPOS={'calculo','respuesta','aclaracion','abstencion','borrador','confirmacion','consulta_verificada'}
for c in C:
    i=c.get('id'); 
    if set(c)-CK: err.append(f'{i}: claves extra en CASOS {set(c)-CK}')
    if CREQ-set(c): err.append(f'{i}: faltan {CREQ-set(c)}')
    if c.get('conjunto')!='reserva': err.append(f'{i}: conjunto')
    if c.get('modalidad') not in ('una_vuelta','multi_vuelta'): err.append(f'{i}: modalidad')
    if c.get('dificultad') not in ('basica','media','alta'): err.append(f'{i}: dificultad')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',str(c.get('fecha_referencia'))): err.append(f'{i}: fecha')
    e=c.get('entradas')
    if not isinstance(e,list) or not e or any(not isinstance(x,dict) or set(x)!={'texto'} or not isinstance(x['texto'],str) or not x['texto'].strip() for x in e): err.append(f'{i}: entradas')
    elif (c['modalidad']=='multi_vuelta')!=(len(e)>1): err.append(f'{i}: modalidad vs numero de entradas')
if len({c['id'] for c in C})!=len(C): err.append('ids CASOS duplicados')
if [c['id'] for c in C]!=[f'R-{n:03d}' for n in range(1,NC+1)]: err.append('ids no son R-001..R-0NN en orden')
for cat,n in CATS.items():
    k=sum(1 for c in C if c['categoria']==cat)
    if k!=n: err.append(f'categoria {cat}: {k} != {n}')
if len(C)!=NC: err.append(f'no son {NC} casos')
mv=sum(1 for c in C if c['modalidad']=='multi_vuelta')
if mv<12: err.append(f'multivuelta {mv}<12')
dif={k:sum(1 for c in C if c['dificultad']==k) for k in ('basica','media','alta')}
# CASOS sin claves del oraculo ni pistas
prohib=OK-{'id'}
for c in C:
    blob=json.dumps(c,ensure_ascii=False)
    for k in prohib:
        if f'"{k}"' in blob: err.append(f"{c['id']}: clave de oraculo en CASOS: {k}")
    for w in ('CONDUCTA','tipo_esperado','oraculo','ORACULO','RESPUESTA_INTERMEDIA'):
        if w in blob: err.append(f"{c['id']}: pista '{w}' en CASOS")
ids={c['id'] for c in C}
for o in O:
    i=o.get('id')
    if set(o)-OK: err.append(f'{i}: claves extra en ORACULO {set(o)-OK}')
    if OREQ-set(o): err.append(f'{i}: faltan {OREQ-set(o)}')
    if i not in ids: err.append(f'{i}: sin caso')
    if o.get('tipo_esperado') not in TIPOS: err.append(f'{i}: tipo')
    for k in ('supuestos','requisitos','prohibiciones','resultados_numericos','fuentes'):
        if not isinstance(o.get(k),list): err.append(f'{i}: {k} no es lista')
    if not isinstance(o.get('requiere_contexto'),bool): err.append(f'{i}: requiere_contexto')
    if not o.get('requisitos'): err.append(f'{i}: sin requisitos')
    if not o.get('supuestos'): err.append(f'{i}: sin supuestos')
    for x in o.get('resultados_numericos',[]):
        if set(x)!={'nombre','valor','unidad','tolerancia'}: err.append(f'{i}: resultado claves {x}')
        v=x.get('valor'); t=x.get('tolerancia')
        if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v): err.append(f'{i}: valor no numerico {x}')
        if isinstance(t,bool) or not isinstance(t,(int,float)) or t<0: err.append(f'{i}: tolerancia {x}')
    for s in o.get('fuentes',[]):
        if set(s)!={'url','titulo','fecha_consulta','referencia','vigencia_o_limitacion'}: err.append(f'{i}: fuente claves')
    if o.get('tipo_esperado')=='calculo' and not o.get('resultados_numericos'): err.append(f'{i}: calculo sin resultados')
    if not any(r.startswith('CONDUCTA') for r in o.get('requisitos',[])): err.append(f'{i}: falta CONDUCTA')
    cc=next((c for c in C if c['id']==i),None)
    if cc and cc['modalidad']=='multi_vuelta' and not any('RESPUESTA_INTERMEDIA' in r or 'RESPUESTA_INTERMEDIA' in str(o.get('pasos_intermedios','')) for r in o['requisitos']): err.append(f'{i}: multivuelta sin declarar RESPUESTA_INTERMEDIA')
if {o['id'] for o in O}!=ids or len(O)!=len(C): err.append('ids CASOS/ORACULO no coinciden')
print(f'casos={len(C)} oraculos={len(O)} multivuelta={mv} dificultad={dif}')
for e in err: print('ERROR',e)
print('RESULTADO:','FALLA' if err else 'OK'); sys.exit(1 if err else 0)
