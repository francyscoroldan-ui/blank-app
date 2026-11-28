import json,sys,os
base=sys.argv[1]; ids=sys.argv[2:]
C={};O={}
for e in ['E1','E2','E3','E4']:
    for l in open(os.path.join(base,e,f'CASOS_{e}.jsonl'),encoding='utf-8'):
        if l.strip(): d=json.loads(l); C[d['id']]=d
    for l in open(os.path.join(base,e,f'ORACULO_{e}.jsonl'),encoding='utf-8'):
        if l.strip(): d=json.loads(l); O[d['id']]=d
for k in ids:
    c=C[k];o=O[k]
    print('='*20,k,c['categoria'],c['modalidad'],o['tipo_esperado'])
    for i,x in enumerate(c['entradas']): print(f' U{i+1}:',x['texto'])
    if c.get('datos_del_caso'): print(' DATOS:',json.dumps(c['datos_del_caso'],ensure_ascii=False))
    print(' EXPL:',o['explicacion'])
    print(' SUP:',' | '.join(o.get('supuestos',[])))
    print(' NUM:',' ; '.join(f"{r['nombre']}={r['valor']}{r['unidad']}±{r['tolerancia']}" for r in o.get('resultados_numericos',[])))
    print(' REQ:',' | '.join(o.get('requisitos',[])))
    print(' PROH:',' | '.join(o.get('prohibiciones',[])))
    print(' FUENTES:',' | '.join(f"{f.get('url')} [{f.get('referencia')}]" for f in o.get('fuentes',[])))
    print(' PASOS:',json.dumps(o.get('pasos_intermedios'),ensure_ascii=False))
