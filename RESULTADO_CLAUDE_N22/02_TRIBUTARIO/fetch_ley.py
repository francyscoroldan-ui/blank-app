import sys, re, subprocess, xml.etree.ElementTree as ET
# uso: python3 -I fetch_ley.py idNorma salida_base
idn, out = sys.argv[1], sys.argv[2]
url = f"https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma={idn}"
subprocess.run(["curl","-sS","-m","90","-A","Mozilla/5.0","-L","-o",out+".xml",url],check=True)
t = ET.parse(out+".xml").getroot()
ns={'n':'http://www.leychile.cl/esquemas'}
tit = t.find('.//n:TituloNorma',ns)
print(idn, t.get('fechaVersion'), tit.text if tit is not None else '')
parts=[]
for e in t.iter('{http://www.leychile.cl/esquemas}Texto'):
    if e.text and e.text.strip(): parts.append(e.text.strip())
open(out+".txt","w").write("\n".join(parts))
print(len(parts))
