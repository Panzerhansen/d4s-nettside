import re,json,os,shutil,html,sys
from playwright.sync_api import sync_playwright as PW
from PIL import Image
import guides,edit
OUT=sys.argv[1] if len(sys.argv)>1 else 'out';BASE='https://panzerhansen.github.io/d4s-nettside'
W=os.path.dirname(os.path.abspath(__file__))
# 1) sideinnhold
d=json.load(open('d.json'));P=[]
H={'70141b':'alp','9990de':'gar','820e3a':'bord','8657d6':'hal','6e9993':'lag'}
for n,info,b in d['pages']:
    u=info[1].replace('d4s.no','');x=[y for y in u.split('/') if y]
    P.append(dict(s=x[-1] if x else 'forside',n=n,u=u or '/',t=info[2].replace('Meta title: ',''),d=info[3].replace('Meta description: ',''),b=[[k,t,g,[H.get(i,i) for i in im]] for k,t,g,im in b]))
fs=next(x for p in P if p['s']=='bestille-fartsdress' for x in p['b'] if x[0]=='Forslag')
for p in P:
    if p['s'] in guides.MAP:p['g'],p['kw']=guides.MAP[p['s']]
    if p['s']=='utstyrsavtale-idrettslag':p['b']=[x for x in p['b'] if x[0]!='Kunnskap'];p['n']='Guide: utstyrsavtale'
    if p['s']=='kunnskap':p['t']='Guider til klubbtøy, sortert etter idrett';p['d']='Guider til alpint, fotball, håndball, volleyball, innebandy, basketball, padel og løp. Om drakter, utstyr, størrelser og frister.'
P+=guides.pages(fs);P=json.loads(json.dumps(P));P=edit.sett(P)
assert len({p['s'] for p in P})==len(P)==len({p['t'] for p in P})==len({p['d'] for p in P})
S={}
for i,(k,v) in enumerate(d['svg'].items()):S[k]=re.sub(r'((?:clip|mask|paint|filter)[\w-]*\d*_[\w]+)',lambda m:m[1]+'_'+str(i),v).replace('\n','')
tpl=open('tpl.html').read()
g_=tpl.replace('/*PAGES*/',json.dumps(P,ensure_ascii=False)).replace('/*SVG*/',json.dumps(S))
open('_gen.html','w').write(g_)
fonts=''.join(f"@font-face{{font-family:'{f}';font-style:normal;font-weight:{w};font-display:swap;src:url(fonts/{s}-{w}.woff2) format('woff2')}}\n" for f,s,ws in (('Saira Condensed','saira-condensed',(700,)),('Schibsted Grotesk','schibsted-grotesk',(400,500,700))) for w in ws)
with PW() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page()
    er=[];g.on('pageerror',lambda e:er.append(str(e)));g.route(re.compile('fonts.g'),lambda r:r.abort());g.goto('file://'+W+'/_gen.html');g.wait_for_timeout(400)
    G=g.evaluate('GEN()');SH=g.evaluate('SHELL()');assert not er,er
    # 2) filer
    os.makedirs(OUT+'/assets/fonts',exist_ok=True);os.makedirs(OUT+'/assets/og',exist_ok=True);os.makedirs(OUT+'/img',exist_ok=True)
    for f in os.listdir('fonter'):shutil.copy('fonter/'+f,OUT+'/assets/fonts/')
    for f in os.listdir('bilder'):shutil.copy('bilder/'+f,OUT+'/img/')
    css='\n'.join(re.findall(r'<style>\n([\s\S]*?)</style>',tpl))
    open(OUT+'/assets/site.css','w').write(fonts+css)
    # delt skript
    L=tpl.split('\n');pick=lambda *n:'\n'.join(l for l in L if any(l.startswith(('const ','let ','function ')) and re.match(r'(?:const|let|function) '+re.escape(x)+r'\b',l) for x in n))
    blk=lambda a,z:tpl[tpl.index(a):tpl.index(z,tpl.index(a))]
    js="(()=>{const $=s=>document.querySelector(s);const SVG="+json.dumps({'Plagg/Alpinjakke Marine':S['Plagg/Alpinjakke Marine']})+";const F={};\n"+blk('const COL=','const ext=')+pick('NA','un','at','L4','FLP','FLS','flagg','flaggSvg','teltSvg')+'\n'+blk('const telt=','const teltSvg')+blk('function plagg()',"// ramme")
    js=js.replace("location.hash='forslag';if(location.hash==='#forslag')show();return","try{sessionStorage.setItem('valg',F.valg)}catch(e){}location.href=$('#pk').closest('.pk').dataset.to;return").replace("window.claude?.hot?.snapshot?.(()=>({F,K}))","")
    js+="""
const pk=$('.pk');if(pk){K.p=pk.dataset.p;K.m=PL[K.p][0];K.d=K.p==='Fartsdress'?3:2;pick()}
try{const v=sessionStorage.getItem('valg'),f=$('#fo');if(v&&f&&document.body.dataset.s==='forslag'){const m=document.createElement('p');m.className='msg';m.textContent='Valgte farger: '+v;f.insertBefore(m,f.querySelector('button'))}}catch(e){}
const nav=$('#nav'),mb=$('#mb'),lukk=()=>{nav.classList.remove('on');mb.setAttribute('aria-expanded',false);nav.querySelectorAll('details').forEach(d=>d.open=false)};
mb.onclick=()=>mb.setAttribute('aria-expanded',nav.classList.toggle('on'));
$('#bseo').onclick=()=>{const s=$('#seo'),on=s.hidden;s.hidden=!on;$('#bseo').setAttribute('aria-expanded',on);$('#bseo').textContent=on?'Skjul SEO':'Vis SEO for siden'};
addEventListener('keydown',e=>{if(e.key==='Escape')lukk()});addEventListener('click',e=>{if(!e.target.closest('#nav details'))nav.querySelectorAll('details').forEach(d=>d.open=false)});
const fi=$('.fi');if(fi){const vis=()=>{const h=location.hash.slice(1),ok=h&&document.getElementById(h);document.querySelectorAll('.gs').forEach(x=>x.hidden=!!ok&&x.id!==h&&x.id!=='alle-idretter');fi.querySelectorAll('a').forEach(a=>{const c=a.hash.slice(1)===(ok?h:'');c?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});if(ok)scrollTo(0,0)};addEventListener('hashchange',vis);vis();lukk()}
})();"""
    open(OUT+'/assets/site.js','w').write(js)
    U={x['s']:x['u'].strip('/') for x in G};U['alle-sider']='alle-sider'
    esc=lambda s:html.escape(s,quote=True)
    def rel(h,u):
        pre='../'*len([x for x in u.split('/') if x]) or './'
        def f(m):
            s=m[1]
            if s.startswith('kunnskap-'):return f'href="{pre}kunnskap/#{s[9:]}"'
            assert s in U,s
            return f'href="{pre}{U[s]+"/" if U[s] else ""}"'
        h=re.sub(r'href="#([a-z0-9-]+)"',f,h)
        return re.sub(r'<img src="img/(\w+)\.jpg"',lambda m:f'<img src="{pre}img/{m[1]}.webp" loading="lazy" decoding="async"',h),pre
    ORG={'@type':'Organization','@id':'https://www.d4s.no/#org','name':'Design4Sport','legalName':'Design4sport AS','url':'https://www.d4s.no/','foundingDate':'2008','email':'post@d4s.no','telephone':'+4792404550','contactPoint':[{'@type':'ContactPoint','name':n,'telephone':t,'email':m,'contactType':'sales','areaServed':'NO','availableLanguage':'no'} for n,t,m in (('Sven Hamnes','+4792404550','sven@d4s.no'),('Christian Hamnes Johnson','+4741555809','christian@d4s.no'))]}
    def rens(h):
        n=[0];mp={}
        def f(m):
            if m[1]:n[0]+=1;mp[m[2]]=f'u{n[0]}';return m[1]+mp[m[2]]+'"'
            return f'url(#{mp.get(m[3],m[3])})'
        h=re.sub(r'(<(?:mask|clipPath) id=")([^"]+)"|url\(#([^)]+)\)',f,h)
        return re.sub(r'<svg (?![^>]*(?:role=|aria-hidden))','<svg aria-hidden="true" ',h)
    def page(x,main,robots='noindex,nofollow'):
        u=x['u'].strip('/');full=f'{BASE}/{u}/' if u else BASE+'/'
        main,pre=rel(rens(main),x['u']);nav=rel(SH['nav'],x['u'])[0];ft=rel(SH['ft'],x['u'])[0]
        me=f'href="{pre}{u+"/" if u else ""}"'
        nav=re.sub(r' aria-current="page"','',nav).replace(me,me+' aria-current="page"')
        main=main.replace('class="pk dk"',f'class="pk dk" data-to="{pre}forslag/"')
        if x['s']=='forside':main=main.replace('loading="lazy" decoding="async"','fetchpriority="high"',1)
        ld=[ORG,{'@type':'WebPage','@id':full,'url':full,'name':x['t'],'description':x['d'],'inLanguage':'nb-NO','about':{'@id':ORG['@id']}}]
        if len(x.get('crumb',[]))>1:ld.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':f"{BASE}/{'kunnskap/#'+s[9:] if s.startswith('kunnskap-') else (U[s]+'/' if U[s] else '')}"} for i,(n,s) in enumerate(x['crumb'])]})
        q=x.get('faq',[])
        if q:ld.append({'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q[i],'acceptedAnswer':{'@type':'Answer','text':q[i+1]}} for i in range(0,len(q)-1,2)]})
        if x.get('g'):ld.append({'@type':'Article','headline':x['h1'],'description':x['d'],'image':f"{BASE}/assets/og/{x['s']}.jpg",'dateModified':'2026-12-25','inLanguage':'nb-NO','articleSection':x['g'],'mainEntityOfPage':full,'publisher':{'@id':ORG['@id']}})
        elif x['u'].startswith('/idretter/') and x['s']!='idretter' or x['s'] in('klaer-med-logo','beachflagg','telt-med-logo'):ld.append({'@type':'Service','name':x['h1'],'description':x['d'],'provider':{'@id':ORG['@id']},'areaServed':'NO','url':full})
        kw=f"<dt>Søkeord</dt><dd>{esc(x['kw'])}, søk per måned i Norge (Ahrefs)</dd>" if x.get('kw') else ''
        seo=f"<dl><dt>URL</dt><dd>d4s.no{x['u']}</dd><dt>Tittel</dt><dd>{esc(x['t'])} ({len(x['t'])} tegn)</dd><dt>Beskrivelse</dt><dd>{esc(x['d'])} ({len(x['d'])} tegn)</dd>{kw}<dt>Strukturerte data</dt><dd>{', '.join(dict.fromkeys(z['@type'] for z in ld))}</dd></dl>"
        red='<script>{const m='+json.dumps({k:v+'/' for k,v in U.items() if v},separators=(',',':'))+';const h=location.hash.slice(1);if(m[h])location.replace("./"+m[h]);else if(h.startsWith("kunnskap-"))location.replace("./kunnskap/#"+h.slice(9))}</script>' if x['s']=='forside' else ''
        return f'''<!DOCTYPE html>
<html lang="nb"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(x['t'])}</title>
<meta name="description" content="{esc(x['d'])}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{full}">
<meta property="og:type" content="{'article' if x.get('g') else 'website'}"><meta property="og:locale" content="nb_NO"><meta property="og:site_name" content="Design4Sport"><meta property="og:title" content="{esc(x['t'])}"><meta property="og:description" content="{esc(x['d'])}"><meta property="og:url" content="{full}"><meta property="og:image" content="{BASE}/assets/og/{x['s']}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}assets/ikon.svg" type="image/svg+xml"><meta name="theme-color" content="#1b2a49">
<link rel="preload" href="{pre}assets/fonts/saira-condensed-700.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{pre}assets/fonts/schibsted-grotesk-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/site.css">{red}
<script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':ld},ensure_ascii=False).replace('</','<\\/')}</script>
</head><body data-s="{x['s']}">
<a class="hopp" href="#m">Hopp til innhold</a>
<div id="note"><div><span>Designforslag. Dette er ikke den offisielle nettsiden til D4S.</span><button id="bseo" aria-expanded="false" aria-controls="seo">Vis SEO for siden</button><a href="{pre}alle-sider/">Alle sider</a></div></div>
<div id="seo" hidden>{seo}</div>
<header><div><a class="logo" href="{pre}" aria-label="D4S, til forsiden">{SH['logo']}</a><nav id="nav" aria-label="Hovedmeny">{nav}</nav><button id="mb" class="b" aria-expanded="false" aria-controls="nav">Meny</button></div></header>
<main id="m">{main}</main>
<footer>{ft}</footer>
<script src="{pre}assets/site.js" defer></script>
</body></html>
'''
    def skriv(u,h):
        q=os.path.join(OUT,u.strip('/'));os.makedirs(q,exist_ok=True);open(q+'/index.html','w').write(h)
    for x in G:skriv(x['u'],page(x,x['main']))
    allx=dict(s='alle-sider',u='/alle-sider/',t='Alle sider på nettsiden til Design4Sport',d='Oversikt over alle sidene i designforslaget for Design4Sport: idretter, merker, klubbutstyr og guider sortert etter idrett.',crumb=[['Forside','forside'],['Alle sider','alle-sider']])
    skriv('alle-sider',page(allx,f'<section><div class="w"><h1>Alle {len(G)} sider</h1><div class="cols">{SH["all"].replace("h3>","h2>")}</div></div></section>'))
    e4=page(dict(s='404',u='/404/',t='Fant ikke siden',d='Siden finnes ikke. Gå til forsiden, eller se alle sidene.'),'<section class="k"><div class="w"><h1>Denne siden finnes ikke</h1><p class="lead" style="margin-bottom:28px">Lenken kan være gammel eller skrevet feil.</p><div class="bs"><a class="b" href="#forside">Til forsiden</a><a class="b g" href="#alle-sider">Se alle sider</a></div></div></section>')
    open(OUT+'/404.html','w').write(e4.replace('"../','"/d4s-nettside/').replace(f'<link rel="canonical" href="{BASE}/404/">\n',''))
    open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f"<url><loc>{BASE}/{U[x['s']]+'/' if U[x['s']] else ''}</loc><lastmod>2026-12-25</lastmod></url>\n" for x in G)+'</urlset>\n')
    open(OUT+'/assets/ikon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#1b2a49"/><g transform="translate(32,32) scale(.245) translate(-163,-92)"><path fill="#fff" fill-rule="evenodd" d="'+re.search(r"const four='([^']+)'",tpl)[1]+'"/></g></svg>')
    # 3) delingsbilder
    if '--og' in sys.argv:
        o=b.new_page(viewport={'width':1200,'height':630});o.goto('file://'+os.path.abspath(OUT)+'/404.html')
        fc=fonts.replace('url(fonts/','url(file://'+os.path.abspath(OUT)+'/assets/fonts/')
        for x in G+[allx|{'h1':'Alle sidene samlet','art':''},{'s':'404','h1':'Design4Sport','art':''}]:
            art=x.get('art') or next(z['art'] for z in G if z['s']=='idretter')
            o.set_content(f'<style>{fc}body{{margin:0;width:1200px;height:630px;background:#1b2a49;color:#fff;display:grid;grid-template-columns:520px 680px;overflow:hidden}}.a{{padding:56px;display:flex;flex-direction:column;justify-content:space-between}}.a svg{{height:88px;width:124px}}h1{{font:700 62px/1.05 "Saira Condensed";margin:0;text-wrap:balance}}.b{{background:#e4e7ed;height:630px;display:grid;place-items:center;overflow:hidden}}.b svg{{{"width:945px;height:630px" if "0 0 600 400" in art[:60] else "width:600px;height:500px"}}}</style><div class=a>{SH["logo"].replace("#000","#fff")}<h1>{esc(x["h1"])}</h1></div><div class=b>{art}</div>')
            o.evaluate('document.fonts.ready');o.screenshot(path=f"{OUT}/assets/og/{x['s']}.jpg",type='jpeg',quality=78)
print(len(G),'sider')
