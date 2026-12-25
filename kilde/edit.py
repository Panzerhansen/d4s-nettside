import re
SB='[Sven bekrefter]'
FL=['Fortell kort hvem dere er, så får dere et forslag i klubbens farger. Vil dere heller ta en prat, ringer dere rett til en av oss.']
D={
'riktig-storrelse-til-laget':'Prøvekveld, størrelsesliste og hvem som gjør hva. Slik får laget riktige størrelser uten hundre meldinger fram og tilbake.',
'padel-klaer':'Trøye, shorts eller skjørt, og sko med riktig såle. Slik velger du padelklær til trening, kamp, lag og bedrift.',
'vaske-klubbtoy':'Vask drakter, dresser og alpinjakker riktig, så trykk, farger og membran holder gjennom flere sesonger i klubben.',
'flagg-og-telt':'Beachflagg og telt med klubbens logo til renn, stevner og hjemmekamper. Se hva dere trenger, og prøv klubbens farger.',
'storrelser-og-proving':'Slik hjelper vi klubben med vareprøver og størrelser før bestilling, så drakter, jakker og dresser passer når de kommer.',
'forslag':'Få et forslag på klubbtøy, drakter eller alpinklær i klubbens farger. Fyll ut fire felt, eller ring Sven eller Christian.',
'vannsoyle-og-pusteevne':'Hva betyr 22 000 mm vannsøyle og 22 000 g/m² pusteevne? Slik leser klubben tallene og velger riktig skijakke til bruken.',
'lyst-og-morkt-draktsett':'I basket møtes ett lyst og ett mørkt lag. Slik planlegger dere to draktsett med riktige farger og nummer til hele laget.',
'draktnummer-handball':'Nummer fra 1 til 99, minst 20 cm på ryggen og 10 cm på brystet. Slik blir håndballdrakten godkjent før sesongen starter.',
'handball-utstyr':'Drakt, shorts, sko og beskyttelse. Se hva håndballspilleren trenger selv, og hva klubben bør kjøpe samlet til hele laget.',
'lopeklaer-vinter':'Slik kler du deg til løping om vinteren, fra null grader til streng kulde. Lag på lag, refleks og klær til løpegruppen.',
'volleyball-klaer':'Drakt, shorts og knebeskyttere. Slik velger dere volleyballklær som sitter like godt når spillerne har armene over hodet.',
'trykk-eller-sublimasjon':'Forskjellen på trykk og sublimasjon, og når klubben bør velge hva til drakter, dresser, jakker og treningstøy.',
'klubbens-farger':'Prøv klubbens farger på fartsdress, alpinjakke, drakt, beachflagg og telt. Send utkastet til oss, så tegner vi videre.',
'klubber':'Her samler vi historier fra klubber og lag som bruker tøy fra Design4Sport: hva de bestilte, når og hvordan det ble.'}
H={'flagg-og-telt':('Flagg og telt med klubbens logo','Vis hvor klubben står, på renn, stevner og hjemmekamper.'),
'skitur-med-egne-klaer':('Egne skiklær til turen med gjengen','Sett deres egne spor, med farger og gruppenavn dere velger selv.'),
'barmark-og-skistromper':('Barmarkstøy og skistrømper til alpinklubben','Sesongen starter før snøen. Det bør synes på tøyet også.'),
'skiskole-og-skianlegg':('Klær til skiskole og skianlegg','For dem som er ute hele dagen, og som gjestene skal finne med en gang.'),
'storrelser-og-proving':('Vareprøver og størrelser før dere bestiller','Vi hjelper med prøvingen, så klubben slipper å gjette.'),
'klubben':('Klær, flagg og telt til hele idrettslaget','Klubben er større enn laget. Dette er til foreldre, frivillige og supportere.'),
'slik-jobber-vi':('Slik får klubben nytt tøy, steg for steg','Dere driver klubben. Vi tar oss av tøyet.'),
'om-oss':('Sven og Christian i Design4Sport','To navn, to nummer, ett ansvar. Dere får svar fra den som kjenner ordren.'),
'klubber':('Klubbhistoriene kommer her','Vi samler erfaringer fra klubber vi har levert til.'),
'kunnskap':('Guider til klubbtøy og utstyr','For deg som fikk ansvaret for tøyet. Velg idretten din.')}
LAG={
'fotballdrakter':['Tøy til hele fotballklubben','Kampdag','Trøye, shorts og strømper til spillerne, og egen farge til keeper.','Trening','Overtrekk, treningstrøyer og bag i samme farger som drakten.','Sidelinjen','Jakker til trenere og lagledere, så dommeren vet hvem som er hvem.','Tribunen','Gensere, skjerf og luer til foreldre og supportere.'],
'handballdrakter':['Tøy til hele håndballgruppen','Kampdag','Drakt og shorts til utespillerne, og egen trøye til målvakten.','Oppvarming','Overtrekk som er lett å ta av når kampen starter.','Benken','Like jakker til trenere og lagledere gjennom hele sesongen.','Hallen','Gensere til dem som står i kiosken og sekretariatet.'],
'volleyballdrakter':['Tøy til hele volleyballgruppen','Kampdag','Drakt og shorts, og en egen farge til liberoen.','Oppvarming','Langermet trøye som holder skuldrene varme mellom settene.','Benken','Overtrekk til innbyttere og trenere.','Turnering','Bag og genser til lange dager i hallen.'],
'basketdrakter':['Tøy til hele basketklubben','Kampdag','Ett lyst og ett mørkt draktsett til hvert lag.','Oppvarming','Trøya som blir mest brukt, også på skolen.','Benken','Overtrekk som går utenpå drakten og er lett å ta av.','Tribunen','Hettegensere til spillere, foreldre og supportere.'],
'barmark-og-skistromper':['Fra barmark til bakken','Barmark','Treningstøy til løping, styrke og balanse om høsten.','Reise','Overtrekk og bag til samlinger og renn.','I støvlene','Skistrømper fra Acerbis til trening og renn.','På snø','Fartsdress, jakke og bukse fra Vist i de samme fargene.'],
'acerbis':['Dette kan klubben få fra Acerbis','Kamp','Drakter, shorts og strømper, ferdig modell eller eget design.','Trening','Treningstrøyer, overtrekk og jakker.','Reise','Fritidstøy og bager i klubbens farger.','Flere idretter','Tøy til fotball, håndball, volleyball, basket, padel og løp.']}
def sett(P):
    by={p['s']:p for p in P}
    for p in P:
        s=p['s'];p['b']=[x for x in p['b'] if x[0]!='Klubbcase']
        if s in D:p['d']=D[s]
        if s in H:p['b'][0][1][1:3]=list(H[s])
        for b in p['b']:
            k,t=b[0],b[1]
            if k=='Fire fakta' and t[0].startswith('Fire ting'):t[0]='Dette bør dere vite før dere spør'
            if k=='Forslag':t[0]='Få et forslag til klubbens tøy' if s=='forslag' else 'Dere kjenner laget. Vi kler det på.';t[1]=FL[0]
            if k=='Hele laget' and s in LAG:b[1]=t=list(LAG[s])
            if k=='Folkene':
                t[1],t[6]='SH','CH';t[3]=t[8]='Design4Sport'
            if k=='Spørsmål og svar':
                n=t[:1]
                for i in range(1,len(t)-1,2):
                    if t[i+1]!=SB:n+=t[i:i+2]
                b[1]=t=n
            for i,x in enumerate(t):
                if x==SB:t[i]='Spør oss'
                elif SB in x:
                    x=x.replace('Muligheter og minste antall: '+SB+'.','Spør oss om farger og antall før dere bestiller.')
                    x=re.sub(r'(Spør oss[^.:]*): \[Sven bekrefter\]\.',r'\1.',x);x=re.sub(r' [^.]*: \[Sven bekrefter\]\.','',x);t[i]=x
    FS=by['bestille-fartsdress']['b'][-1];assert FS[0]=='Forslag'
    f=by['flagg-og-telt'];f['t']='Flagg og telt med logo til idrettslaget'
    f['b']=[['Sidetopp',['Klubben / Flagg og telt','Flagg og telt med klubbens logo','Vis hvor klubben står, på renn, stevner og hjemmekamper.','Få et forslag på flagg og telt'],[],[]],
     ['Kort sagt',['Kort sagt','Flagg viser vei, og telt samler folk. To til fire beachflagg og ett telt er en god start, og gjør klubben lett å finne på renn, stevner og hjemmekamper. Flagg og telt leveres gjennom Stetind Profil, som drives av de samme folkene, i samme farger som tøyet.','Viser vei','Beachflagg','Samler laget','Telt','Brukes til','Renn, stevner og hjemmekamper','Leveres av','Stetind Profil'],[],[]],
     ['Flagg eller telt',[],[],[]],['Tre oppsett',[],[],[]],
     ['Klubbens farger',['Se flagg og telt i klubbens farger','Velg produkt, farger og form. Send utkastet til oss, så legger vi på riktig logo.'],['Beachflagg'],[]],
     ['Tekst',['Hold flagget enkelt','Et flagg i vind leses på et par sekunder. Bruk logo, én farge og helst ikke mer enn klubbens navn.','Samle sponsorene på teltet i stedet. Der står folk stille og har tid til å lese.'],[],[]],
     ['Spørsmål og svar',['Det klubber spør om','Hva bør vi kjøpe først?','To beachflagg. De er lette å flytte, synes godt og kan brukes på alt fra renn til årsmøte.','Kan flagg og telt få samme farger som drakten?','Ja. Vi bruker de samme fargene og den samme logoen.','Hvilken fil trenger dere?','Originalfilen av logoen, helst som vektor. Da blir den skarp også i stor størrelse.','Hvor mye koster det?','Prisen avhenger av antall, størrelse og trykk. Fortell oss hva dere trenger, så får dere et forslag.'],[],[]],FS]
    def ny(s,n,u,t,d,b):P.append(dict(s=s,n=n,u=u,t=t,d=d,b=b+[FS]))
    ny('beachflagg','Beachflagg','/klubben/flagg-og-telt/beachflagg/','Beachflagg med logo til klubb og arrangement','Beachflagg med klubbens logo til renn, stevner og hjemmekamper. Se tre former, hvor de bør stå og hvilken fil vi trenger.',[
     ['Sidetopp',['Klubben / Flagg og telt / Beachflagg','Beachflagg med klubbens logo','Det første folk ser når de svinger inn på parkeringen.','Få et forslag på flagg'],[],[]],
     ['Kort sagt',['Kort sagt','Et beachflagg er et høyt og smalt flagg på egen stang. Det står i en fot på bakken og er raskt å sette opp. Klubben bruker det til å vise vei, markere start og samle folk. Velg form etter hvor mye som skal stå på flagget.','Former','Hai, Dråpe og H-shape','Høyde','215-260 cm','Minste antall','1 stk','Leveringstid','8-9 dager, ekspress 2-7'],[],[]],
     ['Tre former',[],[],[]],
     ['Tekst',['Slik blir flagget lett å lese','Bruk én bunnfarge og én farge på logoen. Mørk bunn med hvit logo synes godt mot snø, og lys bunn synes godt mot skog.','Legg det viktigste øverst. Nederste del forsvinner bak folk, biler og snøkanter.'],[],[]],
     ['Klubbens farger',['Prøv flagget i klubbens farger','Velg to farger og en form. Send utkastet til oss, så legger vi på riktig logo.'],['Beachflagg'],[]],
     ['Tekst',['Hvor bør flaggene stå?','Sett ett ved innkjøringen, ett ved inngangen og ett ved klubbens telt. Da finner folk fram uten å spørre.','La det være god plass rundt. Et flagg dreier med vinden og trenger rom på alle sider.'],[],[]],
     ['Spørsmål og svar',['Det klubber spør om','Hvilken form bør vi velge?','Hai eller H-shape dersom klubbens navn skal stå på. Dråpe passer best når dere bare vil vise logoen.','Kan et beachflagg stå på snø?','Ja, med riktig fot og nok vekt. Si fra når dere bestiller at det skal stå på snø.','Tåler flagget vind?','Det tåler vanlig vind, men ta det ned når det blåser kraftig. Et flagg som velter, kan skade noen.','Hvor mange flagg trenger klubben?','To er nok til å begynne med. Med fire kan dere markere både vei, inngang, start og mål.'],[],[]]])
    ny('telt-med-logo','Telt med logo','/klubben/flagg-og-telt/telt-med-logo/','Telt med logo til renn, stevner og idrettslag','Telt med klubbens logo og sponsorer. Se hvilke fire flater dere kan bruke, og hvordan teltet står trygt i vind og på snø.',[
     ['Sidetopp',['Klubben / Flagg og telt / Telt','Telt med logo til klubben','Ly for laget, og en fast plass alle finner tilbake til.','Få et forslag på telt'],[],[]],
     ['Kort sagt',['Kort sagt','Et klubbtelt gir ly, samler laget og viser hvor dere holder til. Taket synes på avstand, kappen leses på nært hold, og bakveggen har plass til sponsorene. Bruk samme farger som på tøyet, og sørg alltid for at teltet er godt forankret.','Mål','3 x 3 m, ca. 340 cm høyt','Minste antall','1 stk','Leveringstid','Ca. 2 uker','Tilvalg','Regntette teltvegger'],[],[]],
     ['Fire flater',[],[],[]],
     ['Tekst',['Bestem flatene før dere selger dem','Taket og kappen bør tilhøre klubben. Da er teltet like riktig neste år, selv om en sponsor har byttet navn.','Bakveggen og bordet er bedre plasser for sponsorer. Der er folk tett på, og flaten er enklere å bytte ut.'],[],[]],
     ['Klubbens farger',['Se teltet i klubbens farger','Velg to farger og hvordan de skal fordeles. Send utkastet til oss, så tegner vi videre.'],['Telt'],[]],
     ['Tekst',['Et telt må holdes nede','Fest alle beina med plugger eller vekter, også når det er vindstille. Vinden kan komme brått, særlig i fjellet.','Slå teltet sammen når det blåser kraftig, og følg alltid leverandørens anvisning for vind og snø på taket.'],[],[]],
     ['Spørsmål og svar',['Det klubber spør om','Hvilken størrelse bør vi velge?','Standardteltet er 3 x 3 meter og holder til et bord og noen få personer. Skal et helt lag inn, finnes oppblåsbare telt opptil 6 x 6 meter.','Kan teltet stå på snø?','Ja, med riktig forankring. Fjern også snø fra taket underveis, for den blir fort tung.','Kan sponsorene stå på teltet?','Ja. Bakvegg og bordduk er de beste plassene.','Hvem bør ha ansvaret for teltet?','Pek ut to som kan sette det opp og ta det ned. Da blir det brukt oftere og varer lenger.'],[],[]]])
    by=dict((p['s'],p) for p in P)
    by['beachflagg']['b'].insert(-2,['Stetind',['Leveres gjennom Stetind Profil','Stetind Profil er søstersiden vår for messe, profilklær og gaver. Der finner dere alle mål og modeller.','Se alle flaggene|messe-og-event/beachflagg/','Alt til messe og event|messe-og-event/'],[],[]])
    by['telt-med-logo']['b'].insert(-2,['Stetind',['Leveres gjennom Stetind Profil','Stetind Profil er søstersiden vår for messe, profilklær og gaver. Der finner dere mål, vegger og alle modellene.','Se alle teltene|messe-og-event/eventtelt/','Alt til messe og event|messe-og-event/'],[],[]])
    by['klaer-med-logo']['b'].insert(-2,['Stetind',['Mye mer hos Stetind Profil','Profilklær til trenere, styret og sponsorer finner dere hos søstersiden vår, fra T-skjorter til jakker.','Se profilklærne|profilklaer/','Prøv logoen deres|prov-logoen/'],[],[]])
    k=by['klubber'];k['t']='Klubbhistorier fra Design4Sport';k['b'][0][1][3]='Bli den første klubbhistorien';k['b'].insert(-1,['Tekst',['Vil klubben deres være med?','Vi vil vise klubber slik de er, med navn, bilde og det de faktisk bestilte.','Har dere fått tøy fra oss og er fornøyde, vil vi gjerne høre hvordan prosessen var.'],[],[]])
    by['klaer-med-logo']['b'].insert(3,['Tekst',['Fire plagg som dekker det meste','Hettegenser og jakke er det folk bruker mest. Lue og skjerf er enkle å selge på hjemmekamper og renn.','Hold logoen lik på alle plaggene. Da ser det ut som én kolleksjon, selv om dere kjøper litt om gangen.'],[],[]])
    by['klubbens-farger']['b'][0][1][0:2]=['Prøv klubbens farger','Velg produkt, to farger og et mønster. Send utkastet til oss, så legger vi på logo og sponsorer.']
    for p in P:
        for b in p['b']:b[1]=[x.replace('Stetindprofil','Stetind Profil') for x in b[1]]
        p['d']=p['d'].replace('Stetindprofil','Stetind Profil')
    for p in P:
        for b in p['b']:
            for x in b[1]: assert '[' not in x,(p['s'],x)
        if not (105<=len(p['d'])<=155 and len(p['t'])<=60):print('meta',p['s'],len(p['t']),len(p['d']))
    return P
