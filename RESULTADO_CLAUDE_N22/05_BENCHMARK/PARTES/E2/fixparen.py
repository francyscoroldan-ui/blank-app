import re,sys
f=sys.argv[1]; s=open(f).read()
parts=re.split(r'(?m)^(?=# \d{3})',s)
out=[]
for p in parts:
    if not re.match(r'# \d{3}',p): out.append(p); continue
    body=p.rstrip('\n'); tail=p[len(body):]
    ok=False
    for extra in range(0,4):
        t=body+')'*extra
        try: compile('from common_E2 import *\n'+t,'x','exec'); ok=True; break
        except SyntaxError: pass
    if not ok: print('NO FIX',p[:8])
    elif extra: print('fixed',p[:7],extra)
    out.append((body+')'*extra if ok else body)+tail)
open(f,'w').write(''.join(out))
