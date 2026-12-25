import json,os,re,html,sys,shutil
import innhold as I,tegn
OUT=sys.argv[1];BASE='https://panzerhansen.github.io/d4s-nettside/stetindprofil';D4='https://panzerhansen.github.io/d4s-nettside/'
e=lambda s:html.escape(s,quote=True);L=json.load(open('logo.json'));N,G=tegn.N,tegn.G
def merke(c=G):return f'<svg viewBox="90 -8 728 512" aria-hidden="true"><path fill="{c}" fill-rule="evenodd" d="{L["fjell"]}"/></svg>'
def navn(a,b):return f'<svg viewBox="-4 578 914 222" aria-hidden="true"><path fill="{a}" fill-rule="evenodd" d="{L["navn"]}"/><path fill="{b}" fill-rule="evenodd" d="{L["profil"]}"/></svg>'
FULL=f'<svg viewBox="0 -4 908 804" aria-hidden="true"><path fill="{G}" fill-rule="evenodd" d="{L["fjell"]}"/><path fill="#fff" fill-rule="evenodd" d="{L["navn"]}"/><path fill="{G}" fill-rule="evenodd" d="{L["profil"]}"/></svg>'
# konturen: fjellprofilen i full bredde
LJ='M-300 566C-200 574 -100 570 0 560C120 548 210 540 300 556C420 576 520 530 620 520C700 512 742 470 790 430C850 380 872 300 892 214C900 180 912 172 934 164L992 142C1010 138 1014 156 1018 178C1026 226 1052 262 1062 300C1070 322 1108 336 1130 368C1160 410 1172 444 1214 480C1262 520 1300 534 1360 540C1430 548 1510 530 1600 544'
LI='M1006 146C1008 214 1014 262 992 304C968 350 906 402 840 432M980 322C972 400 930 470 820 512'
KON=f'<svg class="kontur" viewBox="0 0 1600 640" preserveAspectRatio="xMaxYMax slice" aria-hidden="true"><g transform="translate(265,0)"><path d="{LJ}V640H-300Z" fill="#14294a"/><path class="s" pathLength="1" d="{LJ}" fill="none" stroke="{G}" stroke-width="5" stroke-linecap="round"/><path class="s" pathLength="1" d="{LI}" fill="none" stroke="{G}" stroke-width="4" stroke-linecap="round"/></g></svg>'
KSM=KON.replace('class="s" ','')
HU={h['s']:h for h in I.H};PS=[];URL={}
def add(s,u,**k):PS.append(dict(s=s,u=u,**k));URL[s]=u
VERK=['tskjorte','hettegenser','caps','flaske','handlenett','rollup','beachflagg','telt'];VN=dict(tskjorte='T-skjorte',hettegenser='Hettegenser',caps='Caps',flaske='Flaske',handlenett='Handlenett',rollup='Roll-up',beachflagg='Beachflagg',telt='Telt')
KORT={'t-skjorter':'Til arrangement, lager og fritid.','pique':'Mellom T-skjorten og skjorten.','skjorter':'Til kontor, hotell og møter.','jakker':'Skall, fleece, vester og regntøy.','gensere':'College, strikk og cardigan.','hettegensere':'Den ansatte tar med hjem.','bukser':'Bukser, shorts, skjørt og kjoler.','caps-og-luer':'Også bager og sekker.','dress-og-blazer':'Til resepsjon og representasjon.'}
a_=lambda s,t,c='':f'<a{f" class=\"{c}\"" if c else ""} href="#{s}">{t}</a>'
art=lambda k,l='':tegn.svg(k).replace('<svg ',f'<svg role="img" aria-label="{e(l)}" ' if l else '<svg aria-hidden="true" ',1)
def crumb(p):
    o=[('Forside','forside')]
    if p.get('hub'):o.append((HU[p['hub']]['n'],p['hub']))
    o.append((p['n'],p['s']));p['cr']=o
    return '<nav class="cr" aria-label="Brødsmulesti">'+' / '.join(a_(s,e(n)) for n,s in o[:-1])+f' / <span aria-current="page">{e(o[-1][0])}</span></nav>'
def topp(p,btn='Få et tilbud'):return f'<section class="top t"><div class="w"><div>{crumb(p)}<h1>{e(p["h"])}</h1><p class="l">{e(p["l"])}</p><div class="bs">{a_("kontakt",btn,"b")}{p.get("btn2","")}</div></div><div class="art">{art(p["a"],"Tegning: "+p["n"].lower())}</div></div></section>'
fakta=lambda f:'<dl class="f">'+''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in f)+'</dl>'
ingr=lambda p:f'<section><div class="w to"><p class="ing">{e(p["i"])}</p>{fakta(p["f"])}</div></section>'
tips=lambda x,c='t':f'<section class="{c}"><div class="w to">'+''.join(f'<div><h2>{e(a)}</h2><p style="margin-top:14px;font-size:19px">{e(b)}</p></div>' for a,b in x)+'</div></section>'
faq=lambda q:'<section><div class="w to"><h2>Det bedrifter spør om</h2><div>'+''.join(f'<div class="q"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a,b in q)+'</div></div></section>'
def kat(ks,h='Se mer i katalogen'):
    ks=[I.K[k] for k in ks]
    return f'<section class="t"><div class="w"><h2>{h if len(ks)==1 else "Se mer i katalogene"}</h2><ul class="gr fire">'+''.join(f'<li class="ty"><h3>{e(n)}</h3><a href="{e(u)}" target="_blank" rel="noopener">Åpne {e(n)} (PDF)</a></li>' for n,u in ks)+f'<li class="ty"><h3>Alle kataloger</h3>{a_("kataloger","Se hele samlingen")}</li></ul></div></section>' if ks else ''
kort=lambda p,t=None:f'<li><a class="k" href="#{p["s"]}"><span class="art">{art(p["a"])}</span><span class="x"><h3>{e(p["n"])}</h3><p>{e(t or p["l"])}</p></span></a></li>'
FORM='<form id="fo">'+''.join(f'<label for="{i}">{l}<input id="{i}" name="{i}" autocomplete="{a}" placeholder="{h}"></label>' for i,l,a,h in (('f1','Hva trenger dere?','off','For eksempel jakker med logo'),('f2','Hvor mange?','off','For eksempel 25'),('f3','Når skal det brukes?','off','For eksempel til messe i mars'),('f4','E-post eller telefon','email','Så vi kan svare dere')))+'<button class="b">Send forespørsel</button><p class="msg" id="fm" role="status" hidden></p></form>'
def kontakt(h='Fortell oss hva dere vil kjennes igjen på'):return f'<section class="n kon">{KSM}<div class="w to"><div><h2>{h}</h2><p style="margin-top:16px;font-size:20px;max-width:520px">Et par linjer er nok. Vi svarer med forslag til produkter, merking og pris.</p><div class="pers"><div><b>Sven Hamnes</b><a href="tel:+4792404550">924 04 550</a><br>sven@d4s.no</div><div><b>Christian Hamnes Johnson</b><a href="tel:+4741555809">415 55 809</a><br>christian@d4s.no</div></div></div>{FORM}</div></section>'
prove=lambda k='tskjorte':f'<section class="pr n" data-k="{k}"><div><h2>Se logoen deres på produktet</h2><p style="margin-top:14px;max-width:520px">Last opp logoen og prøv den på åtte produkter. Bildet blir på maskinen din og sendes ikke noe sted.</p><fieldset><legend>Logo</legend><input type="file" id="lf" accept="image/png,image/jpeg,image/svg+xml,image/webp" aria-label="Velg logofil"></fieldset><div id="pv"></div></div><div class="vis" id="vis">{art(k,"Produkt med logo")}</div></section>'
# forside
ho=dict(profilklaer='Fra T-skjorte til blazer.',arbeidsklaer='ProJob og Jobman med logo.',**{'messe-og-event':'Roll-up, vegg, flagg og telt.'},profilartikler='Flasker, vesker og giveaways.',gaver='Til ansatte og kunder.',trening='Løping, sykkel, ski og alpint.')
add('forside','/',n='Forside',t='Profilklær, arbeidsklær og firmagaver med logo',d='Stetind Profil hjelper bedrifter med profilklær, arbeidsklær, messeutstyr, profilartikler og firmagaver med logo. Jessheim og Narvik.',kw='profilklær med logo (200)',h='Lett å kjenne igjen',l='Profilklær, arbeidsklær, messeutstyr og gaver med logoen deres.',a='jakke',cr=[('Forside','forside')],q=[('Hva hjelper Stetind Profil med?','Vi finner produktene, plasserer logoen, viser dere en skisse og følger bestillingen fram til levering.'),('Hvor mange må vi bestille?','Det varierer. Messeutstyr får dere som regel fra 1 stk, profilartikler fra 10 og arbeidsklær med trykk fra 10 plagg.'),('Hvem er vi?','Stetind Profil er en del av Design4sport AS, som ble etablert i 2008. Dere møter Sven og Christian.')])
def forside(p):return f'<section class="hero n">{KON}<div class="w"><h1>{p["h"]}</h1><p>{p["l"]} Vi hjelper dere å velge, merke og bestille.</p><div class="bs">{a_("kontakt","Få et tilbud","b g")}{a_("prov-logoen","Prøv logoen deres","b o")}</div></div></section><section><div class="w"><h2>Hva skal dere kjennes igjen på?</h2><ul class="gr">'+''.join(kort(h,ho[h['s']]) for h in I.H)+f'</ul></div></section>{prove()}<section class="t"><div class="w"><h2>Dette bør dere vite før dere spør</h2><ul class="gr fire">'+''.join(f'<li class="ty"><h3>{a}</h3><p>{b}</p></li>' for a,b in (('Fra 1 stk','Minste antall på det meste av messeutstyret.'),('Fra 10 stk','Vanlig minste antall på profilartikler, og på trykk hos ProJob.'),('Fra 4 virkedager','Levering av profilartikler etter godkjent skisse.'),('Siden 2008','Året Design4sport AS ble etablert.')))+f'</ul></div></section><section><div class="w"><h2>Dette søker bedrifter mest etter</h2><p style="margin-top:10px;max-width:640px">Fire produkter med mange søk i Norge hver måned.</p><ul class="gr">'+''.join(kort(next(x for x in I.P if x['s']==s)) for s in ('vernesko','beachflagg','roll-up','synlighetsklaer'))+'</ul></div></section>'+steg()+fjell(False)+faq(p['q'])+kontakt()
STEG=[('Vi tar en prat','Hva skal det brukes til, av hvem og når? Ta med logoen i vektorformat.'),('Dere får forslag','Vi finner produkter, kvaliteter og riktig merkemetode, med pris.'),('Dere godkjenner skissen','Logoen vises på produktet før noe settes i produksjon.'),('Vi leverer','Vi følger bestillingen og sier fra om noe endrer seg.')]
steg=lambda h='Fra logo til levering':f'<section class="t"><div class="w"><h2>{h}</h2><ol class="st">'+''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in STEG)+'</ol></div></section>'
def fjell(full=True):return f'<section class="n"><div class="w fjell"><div>{merke()}</div><div><h2>Oppkalt etter et fjell alle kjenner igjen</h2><p style="margin-top:16px;font-size:20px">Stetind i Narvik kommune ble kåret til Norges nasjonalfjell i 2002. Du kjenner det på profilen, lenge før du ser navnet på kartet. Slik bør det være med bedriften deres også.</p>'+('<p style="margin-top:14px" class="sm">Kilde: <a href="https://snl.no/Stetinden">Store norske leksikon</a></p>' if full else f'<p style="margin-top:24px">{a_("om-oss","Les om oss","b o")}</p>')+'</div></div></section>'
for h in I.H:
    add(h['s'],f'/{h["s"]}/',**{k:v for k,v in h.items() if k!='s'})
for p in I.P:
    add(p['s'] if p['s'] not in URL else p['s'],f'/{p["hub"]}/{p["s"]}/',**{k:v for k,v in p.items() if k!='s'})
def hubside(p):
    b=[x for x in I.P if x['hub']==p['s']]
    ex=f'<li><a class="k" href="{D4}"><span class="art">{art("tskjorte")}</span><span class="x"><h3>Klubb og idrettslag</h3><p>Drakter og fartsdresser hos Design4Sport.</p></span></a></li>' if p['s']=='trening' else ''
    return topp(p)+ingr(p)+f'<section class="t"><div class="w"><h2>Velg {dict(profilklaer="plaggtype",arbeidsklaer="etter jobben",gaver="type gave",trening="aktivitet").get(p["s"],"produkt")}</h2><ul class="gr">'+''.join(kort(x,KORT.get(x['s'])) for x in b)+ex+'</ul></div></section>'+tips(p['x'],'')+kat(p['k'])+faq(p['q'])+kontakt()
def landing(p):
    sib=[x for x in I.P if x['hub']==p['hub']];i=next(i for i,x in enumerate(sib) if x['s']==p['s']);rel=[sib[(i+j)%len(sib)] for j in range(1,min(4,len(sib)))]
    ty='<section class="t"><div class="w"><h2>'+dict(gaver='Velg type',trening='Dette finner dere').get(p['hub'],'Velg etter bruk')+'</h2><ul class="gr fire">'+''.join(f'<li class="ty"><h3>{e(u[0])}</h3><p>{e(u[1])}</p>'+(f'<a href="{e(u[2])}" target="_blank" rel="noopener">{"Last ned forslagene (PDF)" if u[2].endswith("pdf") else "Se utvalget"}</a>' if len(u)>2 and u[2] else '')+'</li>' for u in p['ut'])+'</ul></div></section>'
    sp=''
    if p['sp']:
        h,head,rows=p['sp'];sp=f'<section><div class="w" style="padding-top:0"><h2>{h}</h2><div class="tb" tabindex="0" role="region" aria-label="Tabell"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'+('<p style="margin-top:16px;color:var(--granitt)">Mål og leveringstid er hentet fra katalogen for 2026. Leveringstiden regnes fra godkjent skisse.</p>' if p['hub']=='messe-og-event' else '')+'</div></section>'
    return topp(p)+ingr(p)+sp+ty+(prove(p['a']) if p['a'] in VERK and p['s'] in('t-skjorter','hettegensere','caps-og-luer','drikkeflasker-og-kopper','vesker-og-handlenett','roll-up','beachflagg','eventtelt') else '')+tips(p['x'],'')+kat(p['k'])+faq(p['q'])+f'<section class="t"><div class="w"><h2>Mer innen {HU[p["hub"]]["n"].lower()}</h2><ul class="gr">'+''.join(kort(x,KORT.get(x['s'])) for x in rel)+'</ul></div></section>'+kontakt()
MET=[('Transfertrykk','Arbeidsklær, jakker og treningsklær','Skarpt på det meste, også vanntette plagg'),('Silketrykk','T-skjorter og handlenett i større antall','Klare farger, pris per farge'),('Brodering','Piqué, fleece, caps og pledd','Varer lenge, passer ikke til små detaljer'),('Lasergravering','Stål, tre og penner','En del av overflaten, uten farge'),('Tampongtrykk','Penner og små gjenstander','Godt på buede flater'),('Sublimasjon','Treningsklær og krus med helt eget design','Fargen går inn i materialet')]
SID=[
dict(s='logo-og-merking',n='Logo og merking',a='caps',t='Trykk eller brodering? Slik merkes logoen riktig',d='Trykk, transfer, brodering eller gravering? Se hvilken merkemetode som passer til plagget eller produktet, og hvilken logofil dere trenger.',kw='trykk på klær',h='Slik får dere logoen riktig',l='Metoden avgjør hvor lenge den varer.',i='Riktig merkemetode avhenger av stoffet, antallet og hvor detaljert logoen er. Trykk gir klare farger, brodering varer lenge og gravering blir en del av overflaten. Vi anbefaler metode når vi vet hvilket produkt dere velger.',f=[('Beste fil','PDF, EPS eller SVG'),('ProJob','Trykk fra 10 plagg'),('Skisse','Før produksjon'),('Profilartikler','Oppstart 540 kr per produkt')],q=[('Vi har bare logoen som bilde. Går det?','Send det dere har. Noen ganger kan vi bruke det, andre ganger må logoen tegnes opp på nytt.'),('Hvor mange farger kan logoen ha?','Det avhenger av metoden. Silketrykk og tampongtrykk prises per farge, mens digitale metoder tåler flere.'),('Kan logoen lages i én farge?','Det bør den. En god logo i én farge fungerer på alt fra penn til telt.')]),
dict(s='slik-bestiller-dere',n='Slik bestiller dere',a='notatbok',t='Slik bestiller dere klær og produkter med logo',d='Slik bestiller dere profilklær, messeutstyr og gaver med logo hos Stetind Profil, fra første prat til ferdig levering i fire steg.',kw='',h='Slik bestiller dere',l='Fire steg, og dere snakker med de samme folkene hele veien.',i='Dere trenger ikke kunne noe om trykk eller tekstil for å bestille. Fortell hva produktene skal brukes til, omtrent hvor mange dere trenger og når. Så kommer vi med forslag, pris og en skisse dere godkjenner.',f=[('Ha klart','Logo, antall og dato'),('Dere får','Forslag, pris og skisse'),('Messeutstyr','Ofte rundt 2 uker'),('Profilartikler','Fra 4 virkedager etter skisse')],q=[('Kan vi få vareprøver?','Spør oss om produktet dere vurderer. På klær anbefaler vi alltid å prøve størrelser.'),('Kan vi bestille mer senere?','Ja. Vi noterer produkt, farge og logo, så neste runde går raskere.'),('Er prisene med moms?','Prisene i katalogene våre er uten moms.')]),
dict(s='om-oss',n='Om oss',a='jakke',t='Om Stetind Profil, en del av Design4sport AS',d='Stetind Profil er en del av Design4sport AS på Jessheim og i Narvik. Møt Sven og Christian, og les hvorfor vi heter det vi gjør.',kw='stetind profil',h='Vi er Stetind Profil',l='Sven og Christian, på Jessheim og i Narvik.',i='Stetind Profil er en del av Design4sport AS, som ble etablert i 2008. Vi begynner med hva produktene skal brukes til, og hvem de er til. Så finner vi noe som fungerer i praksis, med riktig kvalitet og en logo som sitter.',f=[('Sven Hamnes','Daglig leder'),('Christian Hamnes Johnson','Salg og logistikk'),('Etablert','2008'),('Holder til','Jessheim og Narvik')],q=[('Hva er forskjellen på Stetind Profil og Design4Sport?','Stetind Profil er for bedrifter og organisasjoner. Design4Sport er sportsavdelingen, for klubber og lag. Folkene er de samme.'),('Leverer dere i hele landet?','Ta kontakt, så avklarer vi levering til der dere holder til.'),('Kan vi møtes?','Ja, avtal med Sven eller Christian.')])]
for x in SID:add(x['s'],f'/{x["s"]}/',**{k:v for k,v in x.items() if k!='s'})
def sid(p):
    m=''
    if p['s']=='logo-og-merking':m='<section class="t"><div class="w"><h2>Seks metoder og når de passer</h2><div class="tb" tabindex="0" role="region" aria-label="Tabell"><table><thead><tr><th scope="col">Metode</th><th scope="col">Passer til</th><th scope="col">Verdt å vite</th></tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in MET)+'</tbody></table></div></div></section>'+prove('caps')
    if p['s']=='slik-bestiller-dere':m=steg('Fire steg')
    if p['s']=='om-oss':m=fjell()+f'<section class="t"><div class="w"><h2>To navn, samme folk</h2><ul class="gr fire"><li class="ty"><h3>Stetind Profil</h3><p>For bedrifter og organisasjoner: profilklær, arbeidsklær, messeutstyr, profilartikler og gaver.</p></li><li class="ty"><h3>Design4Sport</h3><p>For klubber og lag: drakter, fartsdresser og treningstøy.</p><a href="{D4}">Gå til Design4Sport</a></li></ul></div></section>'
    return topp(p)+ingr(p)+m+faq(p['q'])+kontakt()
add('prov-logoen','/prov-logoen/',n='Prøv logoen',a='tskjorte',t='Prøv logoen deres på klær og messeutstyr',d='Last opp logoen og se den på T-skjorte, caps, flaske, roll-up, beachflagg og telt. Bildet blir på maskinen din og sendes ikke.',kw='',h='Prøv logoen deres',cr=[('Forside','forside'),('Prøv logoen','prov-logoen')])
add('kataloger','/kataloger/',n='Kataloger',a='notatbok',t='Kataloger: profilklær, arbeidstøy, gaver og messe',d='Alle katalogene fra Stetind Profil samlet: egne utvalg, julegaver, arbeidstøy, profilklær, interiør og profilartikler.',kw='',h='Alle katalogene',l='Bla i ro og mak, og ta kontakt når dere har funnet noe.',i='Her ligger våre egne utvalg øverst, og merkevarenes egne kataloger under. Vet dere allerede hva dere trenger, går det raskere å starte på produktsidene. Der står mål, minste antall og råd om merking.',f=[('Egne utvalg','8 kataloger'),('Julegaver','4 prisgrupper'),('Merkevarer','31 kataloger'),('Format','PDF eller nettvisning')])
add('kontakt','/kontakt/',n='Kontakt',a='notatbok',t='Kontakt Stetind Profil på Jessheim og i Narvik',d='Ring Sven på 924 04 550 eller Christian på 415 55 809, eller send en forespørsel om profilklær, messeutstyr og gaver.',kw='',h='Kontakt oss',cr=[('Forside','forside'),('Kontakt','kontakt')])
def innhold(p):
    s=p['s']
    if s=='forside':return forside(p)
    if s in HU:return hubside(p)
    if p.get('hub'):return landing(p)
    if s in [x['s'] for x in SID]:return sid(p)
    if s=='prov-logoen':return prove().replace('<h2>Se logoen deres på produktet</h2>','<h1>Prøv logoen deres</h1>')+steg('Liker dere det dere ser?')+kontakt()
    if s=='kontakt':return kontakt().replace('<h2>Fortell oss hva dere vil kjennes igjen på</h2>','<h1>Fortell oss hva dere trenger</h1>')+steg('Dette skjer etterpå')
    if s=='kataloger':return topp(p,'Få hjelp til å velge')+ingr(p)+'<section class="t"><div class="w"><h2>Alle kataloger etter tema</h2><div class="kl">'+''.join(f'<section><h3>{e(h)}</h3>'+''.join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n,u in l)+'</section>' for h,l in I.KAT)+'</div></div></section><section><div class="w"><h2>Heller rett til produktene?</h2><ul class="gr">'+''.join(kort(h,ho[h['s']]) for h in I.H)+'</ul></div></section>'+kontakt()
B=lambda h:[(x['n'],x['s']) for x in I.P if x['hub']==h]
MENY=[(h['n'],[('Alt innen '+h['n'].lower(),h['s'])]+B(h['s'])) for h in I.H[:5]]+[('Mer',[('Treningsklær','trening'),('Kataloger','kataloger'),('Prøv logoen','prov-logoen'),('Logo og merking','logo-og-merking'),('Slik bestiller dere','slik-bestiller-dere'),('Om oss','om-oss')])]
NAV=''.join(f'<details name="nav"><summary>{t}</summary><div>'+''.join(a_(s,e(n)) for n,s in l)+'</div></details>' for t,l in MENY)+a_('kontakt','Få et tilbud','b')
FOT=f'<div class="w"><div><div class="lg">{FULL}</div>Design4sport AS<br>Jessheim og Narvik<br>kontakt@d4s.no</div>'+''.join(f'<div><h2>{t}</h2>'+''.join(a_(s,e(n)) for n,s in l)+'</div>' for t,l in (('Klær',[('Profilklær','profilklaer'),('Arbeidsklær','arbeidsklaer'),('Treningsklær','trening'),('Vernesko','vernesko'),('Synlighetsklær','synlighetsklaer')]),('Messe',[('Alt til messe','messe-og-event'),('Roll-up','roll-up'),('Messevegg','messevegg'),('Beachflagg','beachflagg'),('Eventtelt','eventtelt')]),('Gaver',[('Firmagaver','gaver'),('Julegaver','julegaver-til-ansatte'),('Profilartikler','profilartikler'),('Flasker og kopper','drikkeflasker-og-kopper')])))+f'<div><h2>Stetind Profil</h2>{a_("om-oss","Om oss")}{a_("kataloger","Kataloger")}{a_("logo-og-merking","Logo og merking")}{a_("alle-sider","Alle sider")}<a href="{D4}">Design4Sport for klubber</a></div></div>'
URL['alle-sider']='/alle-sider/'
ORG={'@type':'Organization','@id':'https://www.stetindprofil.no/#org','name':'Stetind Profil','url':'https://www.stetindprofil.no/','email':'kontakt@d4s.no','telephone':'+4792404550','parentOrganization':{'@type':'Organization','name':'Design4sport AS','foundingDate':'2008','url':'https://www.d4s.no/'},'contactPoint':[{'@type':'ContactPoint','name':n,'telephone':t,'email':m,'contactType':'sales','areaServed':'NO','availableLanguage':'no'} for n,t,m in (('Sven Hamnes','+4792404550','sven@d4s.no'),('Christian Hamnes Johnson','+4741555809','christian@d4s.no'))]}
def side(p,main):
    u=p['u'].strip('/');pre='../'*len([x for x in u.split('/') if x]) or './';full=f'{BASE}/{u}/' if u else BASE+'/'
    def lk(h):
        def f(m):
            s=m[1];assert s in URL,s
            return f'href="{pre}{URL[s].strip("/")+"/" if URL[s]!="/" else ""}"'
        return re.sub(r'href="#([a-z0-9-]+)"',f,h)
    nav=lk(NAV);me=f'href="{pre}{u+"/" if u else ""}"';nav=nav.replace(me+'>',me+' aria-current="page">')
    ld=[ORG,{'@type':'CollectionPage' if p['s'] in HU else 'WebPage','@id':full,'url':full,'name':p['t'],'description':p['d'],'inLanguage':'nb-NO','about':{'@id':ORG['@id']}}]
    if len(p.get('cr',[]))>1:ld.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+URL[s]} for i,(n,s) in enumerate(p['cr'])]})
    if p.get('q'):ld.append({'@type':'FAQPage','mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':b}} for a,b in p['q']]})
    if p.get('hub'):ld.append({'@type':'Service','name':p['h'],'description':p['d'],'provider':{'@id':ORG['@id']},'areaServed':'NO','url':full})
    kw=f'<dt>Søkeord</dt><dd>{e(p["kw"])}{", søk per måned i Norge (Ahrefs)" if "(" in p["kw"] else ""}</dd>' if p.get('kw') else ''
    seo=f'<dl><dt>URL</dt><dd>stetindprofil.no{p["u"]}</dd><dt>Tittel</dt><dd>{e(p["t"])} ({len(p["t"])} tegn)</dd><dt>Beskrivelse</dt><dd>{e(p["d"])} ({len(p["d"])} tegn)</dd>{kw}<dt>Strukturerte data</dt><dd>{", ".join(dict.fromkeys(z["@type"] for z in ld))}</dd></dl>'
    return f'''<!DOCTYPE html>
<html lang="nb"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['t'])}</title>
<meta name="description" content="{e(p['d'])}">
<meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="{full}">
<meta property="og:type" content="website"><meta property="og:locale" content="nb_NO"><meta property="og:site_name" content="Stetind Profil"><meta property="og:title" content="{e(p['t'])}"><meta property="og:description" content="{e(p['d'])}"><meta property="og:url" content="{full}"><meta property="og:image" content="{BASE}/assets/og/{p['s']}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}assets/ikon.svg" type="image/svg+xml"><meta name="theme-color" content="{N}">
<link rel="preload" href="{pre}assets/fonts/marcellus-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{pre}assets/fonts/hanken-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}assets/site.css">
<script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@graph':ld},ensure_ascii=False).replace('</','<\\/')}</script>
</head><body>
<a class="hopp" href="#m">Hopp til innhold</a>
<div id="note"><div><span>Designforslag. Dette er ikke den offisielle nettsiden til Stetind Profil.</span><button id="bseo" aria-expanded="false" aria-controls="seo">Vis SEO for siden</button><a href="{pre}alle-sider/">Alle sider</a></div></div>
<div id="seo" hidden>{seo}</div>
<header><div><a class="logo" href="{pre}" aria-label="Stetind Profil, til forsiden">{merke()}{navn(N,'#7a5a17')}</a><nav id="nav" aria-label="Hovedmeny">{nav}</nav><button id="mb" class="b" aria-expanded="false" aria-controls="nav">Meny</button></div></header>
<main id="m">{lk(main)}</main>
<footer>{lk(FOT)}</footer>
<script src="{pre}assets/site.js" defer></script>
</body></html>
'''
def skriv(u,h):
    q=os.path.join(OUT,u.strip('/'));os.makedirs(q,exist_ok=True);open(q+'/index.html','w').write(h)
os.makedirs(OUT+'/assets/fonts',exist_ok=True);os.makedirs(OUT+'/assets/og',exist_ok=True)
for f in os.listdir('fonter'):shutil.copy('fonter/'+f,OUT+'/assets/fonts/')
shutil.copy('site.css',OUT+'/assets/site.css')
FJ=re.compile(r'<g transform="translate\(([\d.]+),([\d.]+)\) scale\(([\d.]+)\)" fill="none" stroke="#b88f3e".*?</g>')
def vk(k):
    s=tegn.A[k];ms=list(FJ.finditer(s));o=[]
    big=dict(tskjorte=(88,72,64,50),hettegenser=(94,90,52,30),caps=(60,78,42,36),flaske=(88,112,64,56),handlenett=(66,96,108,86),rollup=(82,34,76,72),beachflagg=(76,46,62,72),telt=(72,112,96,54))[k]
    s=FJ.sub('',s)
    return dict(n=VN[k],s=s,b=big)
js='const P='+json.dumps({k:vk(k) for k in VERK},ensure_ascii=False)+',FJ='+json.dumps(L['fjell'])+';\n'+open('site.js').read()
open(OUT+'/assets/site.js','w').write('(()=>{'+js+'})();')
open(OUT+'/assets/ikon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="6" fill="{N}"/><g transform="translate(6,14) scale(.0715) translate(-90,0)"><path fill="{G}" stroke="{G}" stroke-width="16" d="{L["fjell"]}"/></g></svg>')
RES=[]
for p in PS:
    m=innhold(p);assert m.count('<h1')==1,p['s'];skriv(p['u'],side(p,m));RES.append(p)
assert len({p['t'] for p in PS})==len(PS)==len({p['d'] for p in PS})
allm='<section><div class="w"><h1>Alle '+str(len(PS))+' sider</h1><div class="kl">'+''.join(f'<section><h2 style="font-size:24px;margin-bottom:12px">{t}</h2>'+''.join(a_(s,e(n)) for n,s in l)+'</section>' for t,l in [(h['n'],[('Oversikt',h['s'])]+B(h['s'])) for h in I.H]+[('Resten',[(p['n'],p['s']) for p in PS if not p.get('hub') and p['s'] not in HU])])+'</div></div></section>'
skriv('alle-sider',side(dict(s='alle-sider',u='/alle-sider/',n='Alle sider',t='Alle sider hos Stetind Profil',d='Oversikt over alle sidene i designforslaget for Stetind Profil: klær, arbeidstøy, messeutstyr, profilartikler og gaver.',cr=[('Forside','forside'),('Alle sider','alle-sider')]),allm))
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{p["u"]}</loc><lastmod>2026-12-25</lastmod></url>\n' for p in PS)+'</urlset>\n')
if '--og' in sys.argv:
    from playwright.sync_api import sync_playwright as PW
    with PW() as pw:
        b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1200,'height':630})
        open('_og.html','w').write('');g.goto('file://'+os.path.abspath('_og.html'));fc=open('site.css').read().split(':root')[0].replace('url(fonts/','url(fonter/')
        for p in PS+[dict(s='alle-sider',h='Stetind Profil',a='jakke')]:
            g.set_content('');open('_og.html','w').write(f'<style>{fc}body{{margin:0;width:1200px;height:630px;background:{N};color:#fff;display:grid;grid-template-columns:560px 640px}}.a{{padding:56px;display:flex;flex-direction:column;justify-content:space-between}}.a svg{{width:190px}}h1{{font:400 62px/1.08 Marcellus;margin:0;text-wrap:balance}}.b{{background:#eef1f4;display:grid;place-items:center}}.b svg{{width:560px;height:520px}}</style><div class=a><div>{FULL}</div><h1>{e(p["h"])}</h1></div><div class=b>{tegn.svg(p["a"])}</div>');g.goto('file://'+os.path.abspath('_og.html'));g.evaluate('document.fonts.ready');g.screenshot(path=f'{OUT}/assets/og/{p["s"]}.jpg',type='jpeg',quality=80)
print(len(PS),'sider')
