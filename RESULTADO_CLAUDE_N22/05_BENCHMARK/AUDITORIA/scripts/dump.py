import json,sys,glob,os
base=sys.argv[1]
mode=sys.argv[2]
ids=set(sys.argv[3:])
C={};O={}
for e in ['E1','E2','E3','E4']:
    for l in open(os.path.join(base,e,f'CASOS_{e}.jsonl'),encoding='utf-8'):
        if l.strip(): d=json.loads(l); C[d['id']]=d
    for l in open(os.path.join(base,e,f'ORACULO_{e}.jsonl'),encoding='utf-8'):
        if l.strip(): d=json.loads(l); O[d['id']]=d
if mode=='list':
    for k,c in C.items():
        o=O.get(k,{})
        print(k,c['categoria'][:12],c['modalidad'][:5],o.get('tipo_esperado'),len(o.get('fuentes',[])),'|',' / '.join(x['texto'] for x in c['entradas'])[:150].replace('\n',' '))
else:
    for k in sorted(ids):
        print('='*30,k); print(json.dumps(C[k],ensure_ascii=False,indent=0)); print('--- ORACULO'); print(json.dumps(O[k],ensure_ascii=False,indent=0))
