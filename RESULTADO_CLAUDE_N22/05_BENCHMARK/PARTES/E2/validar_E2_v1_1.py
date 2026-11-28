#!/usr/bin/env python3
"""Valida CASOS_E2_v1_1.jsonl y ORACULO_E2_v1_1.jsonl según CONTRATO_BENCHMARK.md. Uso: python3 -I validar_E2.py"""
import json, re, sys, math, collections
errs = []
def e(m): errs.append(m)
def load(p):
    out = []
    for n, l in enumerate(open(p, encoding='utf-8'), 1):
        if not l.strip(): e(f'{p}:{n} línea vacía'); continue
        try: out.append(json.loads(l))
        except Exception as x: e(f'{p}:{n} JSON inválido {x}')
    return out
C = load('CASOS_E2_v1_1.jsonl'); O = load('ORACULO_E2_v1_1.jsonl')
CK = {'id', 'conjunto', 'categoria', 'modalidad', 'fecha_referencia', 'entradas', 'dificultad', 'datos_del_caso'}
OK_ = {'id', 'tipo_esperado', 'explicacion', 'supuestos', 'resultados_numericos', 'requisitos', 'prohibiciones', 'fuentes', 'requiere_contexto', 'pasos_intermedios'}
ORKEYS = {'tipo_esperado', 'explicacion', 'supuestos', 'resultados_numericos', 'requisitos', 'prohibiciones', 'fuentes', 'requiere_contexto', 'pasos_intermedios', 'resultado', 'respuesta'}
ids = [c.get('id') for c in C]
if len(set(ids)) != len(ids): e('ids duplicados en CASOS')
oids = [o.get('id') for o in O]
if len(set(oids)) != len(oids): e('ids duplicados en ORACULO')
if set(ids) != set(oids): e(f'ids no coinciden: {set(ids) ^ set(oids)}')
cat_ok = {'contabilidad_conciliaciones': 'D-CON-', 'costeo_viabilidad': 'D-VIA-', 'tributario_procedimientos': 'D-TRI-'}
cnt = collections.Counter()
for c in C:
    i = c.get('id', '?')
    extra = set(c) - CK
    if extra: e(f'{i}: claves no permitidas en CASOS {extra}')
    if set(c) & ORKEYS: e(f'{i}: CASOS contiene claves del oráculo {set(c) & ORKEYS}')
    for k in ('id', 'conjunto', 'categoria', 'modalidad', 'fecha_referencia', 'entradas', 'dificultad'):
        if k not in c: e(f'{i}: falta {k}')
    if c.get('conjunto') not in ('desarrollo', 'reserva'): e(f'{i}: conjunto')
    if c.get('modalidad') not in ('una_vuelta', 'multi_vuelta'): e(f'{i}: modalidad')
    if c.get('dificultad') not in ('basica', 'media', 'alta'): e(f'{i}: dificultad')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(c.get('fecha_referencia'))): e(f'{i}: fecha')
    en = c.get('entradas')
    if not isinstance(en, list) or not en or any(not isinstance(x, dict) or set(x) != {'texto'} or not isinstance(x['texto'], str) or not x['texto'].strip() for x in en): e(f'{i}: entradas inválidas')
    elif c.get('modalidad') == 'multi_vuelta' and len(en) < 2: e(f'{i}: multi_vuelta con <2 entradas')
    elif c.get('modalidad') == 'una_vuelta' and len(en) != 1: e(f'{i}: una_vuelta con !=1 entradas')
    if c.get('categoria') not in cat_ok or not str(i).startswith(cat_ok.get(c.get('categoria'), '#')): e(f'{i}: categoria/id inconsistente')
    cnt[(c.get('categoria'), c.get('modalidad'))] += 1
    blob = json.dumps(c, ensure_ascii=False)
    if re.search(r'\b\d{1,2}\.\d{3}\.\d{3}-[\dkK]\b', blob): e(f'{i}: posible RUT en caso')
    if re.search(r'@\w+\.\w+', blob): e(f'{i}: posible correo')
TIPOS = {'calculo', 'respuesta', 'aclaracion', 'abstencion', 'borrador', 'confirmacion', 'consulta_verificada'}
for o in O:
    i = o.get('id', '?')
    extra = set(o) - OK_
    if extra: e(f'{i}: claves no permitidas en ORACULO {extra}')
    if o.get('tipo_esperado') not in TIPOS: e(f'{i}: tipo_esperado')
    for k in ('explicacion',):
        if not isinstance(o.get(k), str) or not o[k].strip(): e(f'{i}: {k}')
    for k in ('supuestos', 'requisitos', 'prohibiciones', 'resultados_numericos', 'fuentes'):
        if not isinstance(o.get(k), list): e(f'{i}: {k} no es lista')
    if not isinstance(o.get('requiere_contexto'), bool): e(f'{i}: requiere_contexto')
    if not o.get('requisitos'): e(f'{i}: requisitos vacío')
    for x in o.get('resultados_numericos', []):
        if set(x) != {'nombre', 'valor', 'unidad', 'tolerancia'}: e(f'{i}: resultado con claves {set(x)}')
        v, t = x.get('valor'), x.get('tolerancia')
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v): e(f'{i}: valor no finito {x}')
        if isinstance(t, bool) or not isinstance(t, (int, float)) or t < 0: e(f'{i}: tolerancia {x}')
    for s in o.get('fuentes', []):
        if set(s) != {'url', 'titulo', 'fecha_consulta', 'referencia', 'vigencia_o_limitacion'}: e(f'{i}: fuente con claves {set(s)}')
        elif not s['url'].startswith('https://') or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', s['fecha_consulta']): e(f'{i}: fuente url/fecha')
    if o.get('tipo_esperado') in ('calculo', 'consulta_verificada') and o['id'].startswith('D-TRI') and not o.get('fuentes'): e(f'{i}: caso tributario sin fuentes')
    if o['id'].startswith('D-TRI') and not o.get('fuentes'): e(f'{i}: tributario sin fuentes')
    if o.get('tipo_esperado') == 'calculo' and not o.get('resultados_numericos'): e(f'{i}: calculo sin resultados')
    pi = o.get('pasos_intermedios')
    if pi is not None and not isinstance(pi, dict): e(f'{i}: pasos_intermedios no es objeto')
    if pi and 'conducta' not in pi: e(f'{i}: falta conducta')
    for a in (pi or {}).get('asientos', []):
        if sum(l['debe'] for l in a['lineas']) != sum(l['haber'] for l in a['lineas']): e(f'{i}: asiento descuadrado')
byid = {c['id']: c for c in C}
for o in O:
    c = byid.get(o['id'])
    if c and c['modalidad'] == 'multi_vuelta' and not (o.get('pasos_intermedios') or {}).get('respuesta_intermedia_requerida') is not None: e(f"{o['id']}: multivuelta sin indicar respuesta intermedia")
    if c and c['modalidad'] == 'multi_vuelta' and 'respuesta_intermedia_requerida' not in (o.get('pasos_intermedios') or {}): e(f"{o['id']}: multivuelta sin respuesta_intermedia_requerida")
for cat, n in (('contabilidad_conciliaciones', 20), ('costeo_viabilidad', 20), ('tributario_procedimientos', 22)):
    t = sum(v for (c, m), v in cnt.items() if c == cat)
    if t != n: e(f'{cat}: {t} casos, se esperaban {n}')
mv = sum(v for (c, m), v in cnt.items() if m == 'multi_vuelta')
if mv < 12: e(f'multi_vuelta={mv} <12')
print('casos:', len(C), 'oraculos:', len(O), 'multi_vuelta:', mv, dict(cnt))
print('ERRORES:', len(errs))
for x in errs: print(' -', x)
sys.exit(1 if errs else 0)
