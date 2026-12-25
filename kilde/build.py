import json,re
d=json.load(open('d.json'))
H={'70141b':'alp','9990de':'gar','820e3a':'bord','8657d6':'hal','6e9993':'lag'}
P=[]
def slug(u):
    p=[x for x in u.replace('d4s.no','').split('/') if x];return p[-1] if p else 'forside'
for n,info,b in d['pages']:
    u=info[1];P.append(dict(s=slug(u),n=n,u=u.replace('d4s.no',''),t=info[2].replace('Meta title: ',''),d=info[3].replace('Meta description: ',''),b=[[k,t,g,[H.get(x,x) for x in im]] for k,t,g,im in b]))
import guides
fs=next(x for p in P if p['s']=='bestille-fartsdress' for x in p['b'] if x[0]=='Forslag')
for p in P:
    if p['s'] in guides.MAP: p['g'],p['kw']=guides.MAP[p['s']];p['b'][0][1][0]=f"Guider / {p['g']}"
    if p['s']=='utstyrsavtale-idrettslag': p['b']=[x for x in p['b'] if x[0]!='Kunnskap'];p['n']='Guide: utstyrsavtale'
    if p['s']=='kunnskap':
        p['t']='Guider til klubbtøy, sortert etter idrett';p['d']='Guider til alpint, fotball, håndball, volleyball, innebandy, basketball, padel og løp. Om drakter, utstyr, størrelser og frister.'
P+=guides.pages(fs)
assert len({p['s'] for p in P})==len(P)
used={g for p in P for b in p['b'] for g in b[2]}|{k for k in d['svg'] if k.startswith('Plagg/')}|{'Plagg/Fartsdress Marine','Plagg/Alpinjakke Marine'}
S={}
for i,(k,v) in enumerate(d['svg'].items()):
    if k in used:
        v=re.sub(r'((?:clip|mask|paint|filter)[\w-]*\d*_[\w]+)',lambda m:m[1]+'_'+str(i),v);S[k]=re.sub(r'\n','',v)
tpl=open('tpl.html').read()
out=tpl.replace('/*PAGES*/','[\n'+',\n'.join(json.dumps(p,ensure_ascii=False) for p in P)+'\n]').replace('/*SVG*/','{\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(v) for k,v in S.items())+'\n}').replace('</script><!--','</script><!--')
open('../index.html','w').write(out);print(len(out),[p['s'] for p in P])
