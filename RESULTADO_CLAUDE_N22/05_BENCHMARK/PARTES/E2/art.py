import re,sys,html
def arts(f):
    t=open(f,encoding='utf-8').read()
    out=[]
    for m in re.finditer(r'<EstructuraFuncional[^>]*tipoParte="Art&#237;culo"[^>]*fechaVersion="([^"]*)"[^>]*>\s*<Texto>(.*?)</Texto>',t,re.S):
        out.append((m.group(1),html.unescape(m.group(2))))
    return out
if __name__=='__main__':
    f,pat=sys.argv[1],sys.argv[2]
    for v,x in arts(f):
        if re.match(r'\s*'+pat,x): print('[versión %s]'%v); print(x[:int(sys.argv[3]) if len(sys.argv)>3 else 2500]); print('-----')
