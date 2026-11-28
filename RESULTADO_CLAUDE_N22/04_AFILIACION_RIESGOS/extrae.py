import sys,re,html
from xml.etree import ElementTree as ET
ns={'n':'http://www.leychile.cl/esquemas'}
def txt(f):
    t=ET.parse(f).getroot()
    out=[]
    for e in t.iter('{http://www.leychile.cl/esquemas}EstructuraFuncional'):
        tipo=e.get('tipoParte');num=e.find('n:Texto',ns)
        out.append((tipo,e.get('idParte'),e.get('fechaVersion'),(num.text or '') if num is not None else ''))
    return out
if __name__=='__main__':
    for tipo,i,fv,t in txt(sys.argv[1]):
        print(f"[{tipo} {i} v{fv}] {t}")
