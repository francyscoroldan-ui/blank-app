import json, sys
sys.path.insert(0, '.')
import part_con, part_via, part_tri
casos, orac = [], []
for part in (part_con, part_via, part_tri):
    for c, o in part.CASES:
        assert c['id'] == o['id']
        casos.append(c); orac.append(o)
with open('CASOS_E2.jsonl', 'w', encoding='utf-8') as f:
    for c in casos: f.write(json.dumps(c, ensure_ascii=False) + '\n')
with open('ORACULO_E2.jsonl', 'w', encoding='utf-8') as f:
    for o in orac: f.write(json.dumps(o, ensure_ascii=False) + '\n')
print(len(casos), len(orac))
