#!/usr/bin/env python3
"""Bygger visiontec.dk som ren statisk HTML i mappen site/.

Ny case: tilføj et element i CASES nedenfor (og et billede i site/img/), og kør
    python build.py
Alle sider skrives på ny. Siden kan også rettes direkte i HTML-filerne, men så
overskrives rettelserne næste gang scriptet køres.
"""
import os
from html import escape

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
DOMAIN = "https://visiontec.dk"
PHONE, PHONE_TXT, EMAIL = "+4550124008", "+45 50 12 40 08", "thg@visiontec.dk"
LINKEDIN = "https://www.linkedin.com/in/thomas-giselsson/"

NAV = [("maskinbyggere.html", "Til maskinbyggere"), ("produktion.html", "Til produktion"),
       ("cases.html", "Cases"), ("om.html", "Om")]

# ---------------------------------------------------------------- cases
CASES = [
    dict(slug="betonelementer", title="Kontrol af betonelementer før støbning",
         teaser="Et almindeligt kamera højt over formen sammenligner elementet med arbejdstegningen i realtid, så fejl kan rettes før betonen fyldes i.",
         img="case-elementer.jpg", alt="Kamerabillede af støbeform med målte afvigelser markeret",
         tags=["Mono camera", "Precision"],
         udfordring="Ved præfabrikation af bygningselementer skal der jævnligt udføres kvalitetskontrol for at sikre, at elementet stemmer overens med konstruktionstegningerne. Kontrollen sker ofte manuelt.",
         loesning="I projektet blev det undersøgt, om et almindeligt kamera monteret højt over emnet kontinuerligt kunne overvåge, om elementerne overholdt mål og tolerancer fra arbejdstegningen. Billeddata blev analyseret i realtid, og måledata kunne følges på en skærm.",
         resultat="Med kontinuerlig overvågning kan fejl opdages tidligt i processen og rettes, inden der fyldes beton i formen.",
         fakta=[("Partnere", 'Taasinge Elementer m.fl.'), ("Støttet af", 'WeBuildDenmark')],
         video="https://www.youtube.com/watch?v=7nsL1HMTGaY"),
    dict(slug="asbest", title="Asbestfri eternit til genbrug",
         teaser="3D-laserprofil-scanner og AI-model finder det prægede “NT”-mærke, så plader uden asbest kan genbruges i stedet for at gå til deponi.",
         img="case-asbest.jpg", alt="Laserprofil-data af eternitplade med det prægede “NT”-mærke",
         tags=["3D data", "AI processing"],
         udfordring="Eternitplader, der indleveres til genbrugsstationer, bliver i dag kørt på deponi, fordi der ikke er ressourcer til at lade en operatør kontrollere, om en plade kan være asbestholdig.",
         loesning="Projektet sigtede mod at automatisere detektionen af “NT”-mærket (Non-asbestos technology), som er præget ind i plader produceret uden asbest. En højpræcisions laser-profil-scanner fra SmartRay leverede data, hvor selv de meget små fordybninger fra prægningen kan ses. En AI-model analyserede derefter data og identificerede “NT”-mærket.",
         resultat="Plader, hvor “NT”-mærket findes, kan genanvendes uden risiko for asbestforurening. Plader uden fundet mærke sendes fortsat til deponi.",
         fakta=[("Sensor", "SmartRay laser-profil-scanner"), ("Støttet af", "MUDP")],
         video="https://www.youtube.com/watch?v=fRYzdTcvlEc"),
    dict(slug="overspoejt", title="Overspøjt på elektriske terminaler",
         teaser="Industrikamera og AI inspicerer sprøjtestøbte emner lige efter støbningen. Fra problemdefinition og setup til trænet model i drift hos kunden.",
         img="case-overspoejt.jpg", alt="Industrikamera med objektiv monteret over fremføring af sprøjtestøbte emner",
         tags=["Mono camera", "AI processing"],
         udfordring="Hvis procesparametrene i en sprøjtestøbning ikke står korrekt, kan der opstå overspøjt, hvor plast flyder ud på de elektriske terminaler.",
         loesning="Et industrikamera med en velvalgt linse inspicerer emnerne umiddelbart efter støbeprocessen. Billederne analyseres af en AI-model, der identificerer emner med overspøjt.",
         resultat="En trænet og implementeret AI-model, der genkender problematiske situationer med overspøjt på de elektriske terminaler.",
         rolle="Jeg arbejdede sammen med kunden om at definere problemstillingen, designe et egnet computer vision-setup, integrere med kundens eget mekaniske fremføringsaggregat samt træne og implementere AI-modellen.",
         fakta=[("Ramme", "Projekt udført som en del af MADE")],
         video="https://www.youtube.com/watch?v=cvT5h-C8AbQ"),
    dict(slug="vola", title="Visuel kvalitet på børstede emner",
         teaser="En robot præsenterede emnet for kameraet i mange vinkler for at finde den lyssætning, der afslører fejl. En AI-model lærte derefter at se dem.",
         img="case-vola.jpg", alt="Hånd placerer et børstet metalemne under kameraet",
         tags=["Mono camera", "AI processing", "Custom lighting"],
         udfordring="Vola ønsker, at emner, der gennemgår en slibe- og poleringsproces, fremstår meget ens og uden utilsigtede effekter fra drejning eller slibning. Resultatet afhænger af slibemidlet og kan variere, og det visuelle udtryk afhænger i høj grad af det lys, emnet ses i.",
         loesning="En robot præsenterede emnet for kameraet under mange forskellige geometriske relationer mellem lyskilde og kamera. Ud fra de mange billeder kunne en operatør udpege de kombinationer, hvor defekter og uønsket fremtoning var synlige, og inspektionen blev tilpasset til kun at optage de relevante billeder.",
         resultat="En proces, der gør det muligt at analysere hvert emne efter bearbejdning, og en AI-model, der er trænet til at se fejlene uden operatørens indblanding.",
         fakta=[("Kunde", "Vola"), ("Ramme", "Projekt udført som en del af MADE")],
         video="https://www.youtube.com/watch?v=EKbkwfK2eNs"),
    dict(slug="gibosort", title="Robot sorterer blodprøver",
         teaser="Gibosort på Nordsjællands Hospital: kameraet finder hver prøve i kassen og læser stregkode, lågfarve og centrifugering, så robotten kan sortere.",
         img="case-blodproever.jpg", alt="Robotcelle der sorterer blodprøveglas", small=True,
         tags=["Color camera", "Custom optics"],
         udfordring="Blodprøver ankommer i åbne kasser og skal sorteres til videre behandling. Hver prøve skal findes, identificeres og kontrolleres, før en robot kan håndtere den.",
         loesning="Et almindeligt kamera ser ned i kassen, lokaliserer hver enkelt prøve og afkoder prøvespecifik information i billedet. Informationen sendes til en robot, der samler prøverne op en efter en. Et særligt designet visionsystem inspicerer hele den cylindriske prøvebeholder i ét billede og aflæser stregkode, lågets farve og om prøven er centrifugeret.",
         resultat="Al information bruges i den efterfølgende behandling af blodprøven. Løsningen blev udviklet og installeret af Gibotech på Nordsjællands Hospital, Hillerød, i 2014.",
         fakta=[("Leverandør", "Gibotech"), ("Kunde", "Nordsjællands Hospital, Hillerød"), ("År", "2014")],
         video="https://www.youtube.com/watch?v=hmzLcg38jQA"),
]
FEATURED = ["betonelementer", "asbest", "vola"]
BY_SLUG = {c["slug"]: c for c in CASES}

CS = '<meta name="claude:search" content="Hjemmeside for et lille dansk firma inden for computer vision og AI til maskinbyggere og produktionsvirksomheder. Siderne viser ydelser, løsningsmodeller med priser, cases, om stifteren og kontakt. Lyst design i grønt og grafit med rigtige projektbilleder.">\n'
LOGO_SVG_MARK = "img/Logotap_sharp_border_tight.svg"


def page(fname, title, desc, body, current=None):
    canon = DOMAIN + "/" + ("" if fname == "index.html" else fname)
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)
    full_title = title if fname == "index.html" else f"{title} | VisionTec"
    return f"""<!DOCTYPE html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(desc)}">
{CS if fname == "index.html" else ""}<link rel="canonical" href="{canon}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/inter-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<meta property="og:type" content="website">
<meta property="og:locale" content="da_DK">
<meta property="og:site_name" content="VisionTec">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/img/og.jpg">
</head>
<body>
<a class="skip" href="#indhold">Spring til indhold</a>
<header><div class="top">
  <a class="logo" href="index.html" aria-label="VisionTec forside"><img src="{LOGO_SVG_MARK}" alt="" width="48" height="28"><img src="img/Primary_name_camel_case_gray_green.svg" alt="VisionTec" width="128" height="24"></a>
  <nav aria-label="Hovedmenu">{nav}</nav>
  <a class="btn p" href="kontakt.html">Kontakt</a>
</div></header>
<main id="indhold">
{body}
</main>
<footer><div class="wrap">
  <span>VisionTec ApS · Kvindevadgyden 4, 5450 Otterup · CVR 45281124</span>
  <span><a href="tel:{PHONE}">{PHONE_TXT}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{LINKEDIN}">LinkedIn</a></span>
  <span>Ingen cookies, ingen sporing</span>
</div></footer>
</body>
</html>
"""


def case_card(c, h="h3"):
    tags = "".join(f"<span>{t}</span>" for t in c["tags"])
    return f"""<a class="case" href="case-{c['slug']}.html">
      <div class="img"><img src="img/{c['img']}" alt="{escape(c['alt'])}" loading="lazy"></div>
      <div class="body"><{h}>{c['title']}</{h}><p>{c['teaser']}</p><div class="tags">{tags}</div></div>
    </a>"""


CONTACT_BAND = f"""<section class="band contact"><div class="wrap cgrid">
  <div>
    <img class="neglogo" src="img/Primary_logo_camel_case_negative.svg" alt="VisionTec" width="200" height="86">
    <h2>Lad os tage en snak om jeres opgave</h2>
    <p>Ring eller skriv, så vender jeg tilbage hurtigst muligt. En første samtale er altid uforpligtende, og ofte kan jeg allerede der sige, om opgaven er realistisk.</p>
  </div>
  <div class="cbox">
    <div><small>Telefon</small><a href="tel:{PHONE}">{PHONE_TXT}</a></div>
    <div><small>E-mail</small><a href="mailto:{EMAIL}">{EMAIL}</a></div>
    <div><small>LinkedIn</small><a href="{LINKEDIN}">Thomas Giselsson</a></div>
  </div>
</div></section>"""

STEPS = """<ol class="steps">
    <li><h3>Første samtale</h3><p>Vi taler opgaven igennem. Ofte kan jeg allerede her sige, om den er realistisk.</p></li>
    <li><h3>Test på jeres emner</h3><p>Jeg tager billeder af rigtige emner, gode og dårlige, og viser hvad der kan ses.</p></li>
    <li><h3>Løsning og tilbud</h3><p>Konkret forslag til hardware, software og pris. Jeg vælger den enkleste løsning, der virker.</p></li>
    <li><h3>Udvikling og drift</h3><p>Udvikling, integration, idriftsættelse og overlevering med dokumentation og support.</p></li>
  </ol>"""

CV = """<ul class="cv">
      <li><b>2024 –</b><span>Stifter af VisionTec ApS</span></li>
      <li><b>2016 – 2024</b><span>Specialist i computer vision og AI, <a href="https://www.teknologisk.dk/">Teknologisk Institut</a>, Center for Robotteknologi</span></li>
      <li><b>2014 – 2016</b><span>Computer vision-udvikler, <a href="https://www.gibotech.dk/">Gibotech</a></span></li>
      <li><b>2011 – 2014</b><span>Ph.d. i computer vision, intelligente landbrugsmaskiner, SDU</span></li>
      <li><b>2005 – 2010</b><span>Cand.polyt. i robotteknologi, <a href="https://www.sdu.dk/da/uddannelse/kandidat/robotteknologi">SDU</a></span></li>
    </ul>"""

# ---------------------------------------------------------------- forside
index_body = f"""<section class="band"><div class="wrap hero">
  <div>
    <h1>Computer vision og AI, der virker i produktionen</h1>
    <p class="lead" style="margin-top:18px">Jeg hjælper maskinbyggere og produktionsvirksomheder med at få kameraer, 3D-sensorer og AI til at løse konkrete opgaver: inspektion, måling, sporbarhed og robot guidance. Fra den første vurdering af, om opgaven overhovedet kan løses, til en løsning der kører stabilt på linjen.</p>
    <div class="btns">
      <a class="btn p" href="maskinbyggere.html">Jeg bygger maskiner</a>
      <a class="btn s" href="produktion.html">Jeg driver en produktion</a>
    </div>
    <ul class="facts"><li>Ph.d. i computer vision</li><li>10+ års erfaring</li><li>Leverandøruafhængig</li></ul>
  </div>
  <figure class="heroimg">
    <img class="photo" src="img/hero-kamera.jpg" alt="Industrikamera i testopstilling, der ser ned på et emne på hvid baggrund" width="1200" height="690">
    <figure class="live"><img src="img/liveview.jpg" alt="Skærmbillede fra visionsystem, der tæller og markerer huller i et emne" width="520" height="421"><figcaption>Live-visning: 4 af 4 fundet</figcaption></figure>
  </figure>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Hvad jeg kan hjælpe med</h2>
  <p class="lead">Jeg kan tage hele opgaven eller den del af den, I mangler.</p>
  <div class="g3">
    <div class="svc"><img src="img/svc-test.jpg" alt="Industrikamera på stativ i en testopstilling foran en belyst baggrund" loading="lazy"><h3>Forundersøgelse og feasibility</h3><p>Kan det løses, hvad kræver det, og hvad koster det? Jeg tester på jeres emner og giver et ærligt svar, også hvis svaret er nej.</p></div>
    <div class="svc"><img src="img/svc-hmi.jpg" alt="Operatørpanel med visionsoftware" loading="lazy"><h3>Udvikling og integration</h3><p>Valg af kamera, optik og lys, billedbehandling og AI-modeller, integration med PLC, robot og MES, og en brugerflade operatøren forstår.</p></div>
    <div class="svc"><img src="img/svc-ai.jpg" alt="Evaluering af en AI-model i et deep learning-værktøj" loading="lazy"><h3>Konsulent og team-udvidelse</h3><p>Jeg indgår i jeres projektteam som visionspecialist, på timebasis eller til fast pris for en afgrænset leverance.</p></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>To slags kunder, samme faglighed</h2>
  <div class="g2">
    <div class="aud">
      <h3>Til maskinbyggere</h3>
      <p>Vision er ofte en vanskelig størrelse at have med at gøre, og den kompetence er dyr at have fast i huset. Jeg har selv arbejdet hos en maskinbygger og kender rytmen i et maskinprojekt: tilbud, FAT, SAT og en kunde der venter.</p>
      <ul><li>Hjælp til vurdering af kompleksitet og prissætning før tilbud</li><li>Visionmodul som underleverance med klart interface til jeres software, PLC og robot</li><li>Support under FAT, SAT og idriftsættelse</li></ul>
      <a href="maskinbyggere.html">Læs mere om samarbejdet</a>
    </div>
    <div class="aud">
      <h3>Til produktion</h3>
      <p>Måske har I allerede robotter og automation, men kvalitetskontrol, sortering eller måling udføres af en medarbejder. Eller I har et visionsystem, der ikke lever op til forventningerne. Jeg starter med at forstå jeres proces, udfører forsøg for at afdække risikoen og anbefaler den enkleste løsning, der virker.</p>
      <ul><li>Light: smart camera til standardinspektion, fra 50.000 kr.</li><li>Custom: skræddersyet løsning og integration, fra 200.000 kr.</li><li>AI-Extended: AI-modeller til komplekse fejl, fra 300.000 kr.</li></ul>
      <a href="produktion.html">Se løsningsmodellerne</a>
    </div>
  </div>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Udvalgte cases</h2>
  <p class="lead">Projekter jeg har udviklet eller været central i. Alle med offentligt tilgængeligt materiale.</p>
  <div class="g3">
    {''.join(case_card(BY_SLUG[s]) for s in FEATURED)}
  </div>
  <p class="more"><a class="btn s" href="cases.html">Se alle {len(CASES)} cases</a></p>
</div></section>

<section class="band"><div class="wrap">
  <h2>Sådan arbejder jeg</h2>
  {STEPS}
</div></section>

<section class="band alt"><div class="wrap about">
  <img class="portrait" src="img/thomas.jpg" alt="Thomas Giselsson, stifter af VisionTec" width="560" height="776" loading="lazy">
  <div>
    <h2>Du får specialisten direkte</h2>
    <p>Jeg hedder Thomas Giselsson og har arbejdet med computer vision siden 2010: ph.d. i computer vision, udvikler hos et automationshus og otte år som specialist og konsulent i computer vision og AI. I 2024 startede jeg VisionTec.</p>
    <p>Din indgang til VisionTec vil altid være mig personligt, fra første samtale til sidste indkøring og overlevering. Når en opgave kræver mere, trækker jeg på et netværk af leverandører og samarbejdspartnere.</p>
    {CV}
    <p style="margin-top:20px"><a href="om.html">Mere om VisionTec</a></p>
  </div>
</div></section>
{CONTACT_BAND}"""

# ---------------------------------------------------------------- maskinbyggere
mb_cases = "".join(case_card(BY_SLUG[s]) for s in ["gibosort", "overspoejt", "vola"])
maskin_body = f"""<section class="band pagehead"><div class="wrap narrow">
  <h1>En visionspecialist, når jeres projekt har brug for en</h1>
  <p class="lead">Vision er ofte en vanskelig størrelse at have med at gøre, og den kompetence er dyr at have fast i huset. Jeg har selv arbejdet hos en maskinbygger og kender rytmen i et maskinprojekt: tilbud, FAT, SAT og en kunde der venter.</p>
  <p>Jeg kan træde ind tidligt og vurdere risikoen, før I giver tilbud, eller levere visionsdelen som et afgrænset modul med klart interface til jeres software, PLC og robot.</p>
  <div class="btns"><a class="btn p" href="kontakt.html">Tag en snak om jeres projekt</a></div>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Det kan I bruge mig til</h2>
  <div class="g2">
    <div><h3>Før tilbud</h3><ul class="checks"><li>Risikovurdering af visionsdelen</li><li>Test på kundens emner, gode og dårlige</li><li>Valg af kamera, optik, lys og software</li><li>Overslag over tid og pris til jeres tilbud</li></ul></div>
    <div><h3>Under projektet</h3><ul class="checks"><li>Visionmodul som underleverance med dokumentation</li><li>Klart interface til jeres software, PLC og robot</li><li>Robot guidance, inspektion, måling og kodelæsning</li><li>Support under FAT, SAT og idriftsættelse</li></ul></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>Fleksibelt samarbejde</h2>
  <div class="g3">
    <div class="svc"><h3>Som underleverandør</h3><p>Jeg leverer visionsdelen som en afgrænset pakke til fast pris, så I kan regne den ind i jeres tilbud.</p></div>
    <div class="svc"><h3>I jeres team</h3><p>Jeg indgår i jeres udviklingsteam på timebasis og arbejder i jeres værktøjer og jeres projektrytme.</p></div>
    <div class="svc"><h3>Uafhængig rådgivning</h3><p>Jeg har kendskab til og kontakt med flere af de førende leverandører af hardware og software og vælger efter opgaven, ikke efter et mærke.</p></div>
  </div>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Relevante cases</h2>
  <div class="g3">{mb_cases}</div>
  <p class="more"><a class="btn s" href="cases.html">Se alle cases</a></p>
</div></section>
{CONTACT_BAND}"""

# ---------------------------------------------------------------- produktion
prod_body = f"""<section class="band pagehead"><div class="wrap narrow">
  <h1>Fra manuel kontrol til automatisk inspektion</h1>
  <p class="lead">Måske har I allerede robotter og automation, men kvalitetskontrol, sortering eller måling udføres af en medarbejder. Eller I har et visionsystem, der ikke lever op til forventningerne.</p>
  <p>Jeg starter med at forstå jeres proces, udfører forsøg for at afdække risikoen og anbefaler den enkleste løsning, der virker. Derefter kan jeg udvikle og idriftsætte løsningen eller hjælpe jer med at vælge og styre en leverandør.</p>
  <div class="btns"><a class="btn p" href="kontakt.html">Kontakt mig for en uforpligtende samtale</a></div>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Løsningsmodeller</h2>
  <p class="lead">En visionløsning kan tage mange former. Her er tre typiske niveauer. Jeres løsning afhænger af jeres konkrete behov.</p>
  <div class="g3">
    <div class="model"><div class="shot"><img src="img/model-light.jpg" alt="Smart camera der tæller huller i et emne" loading="lazy"></div><div class="body">
      <h3>Light</h3><div class="price">Fra 50.000 kr.</div>
      <p>Effektiv og standardiseret løsning baseret på smart camera til inspektion og kvalitetskontrol i kontrollerede miljøer.</p>
      <ul class="checks"><li>Hurtig implementering</li><li>Lav kompleksitet</li><li>Integration med eksisterende produktionsudstyr</li></ul>
      <a class="btn s" href="kontakt.html">Tag kontakt</a></div></div>
    <div class="model"><div class="shot"><img src="img/model-3d.jpg" alt="3D-sensor over et transportbånd og tilhørende 3D-visning" loading="lazy"></div><div class="body">
      <h3>Custom</h3><div class="price">Fra 200.000 kr.</div>
      <p>Specialudviklet løsning tilpasset jeres behov, hvor standardløsninger ikke er tilstrækkelige.</p>
      <ul class="checks"><li>Valg af kamera, linse og lys efter behov</li><li>Integration med robotter, produktionssystemer og IT</li><li>Skræddersyet software og brugerflade</li></ul>
      <a class="btn s" href="kontakt.html">Tag kontakt</a></div></div>
    <div class="model"><div class="shot"><img src="img/model-ai.jpg" alt="AI-model der finder og markerer objekter i testbilleder" loading="lazy"></div><div class="body">
      <h3>AI-Extended</h3><div class="price">Fra 300.000 kr.</div>
      <p>Specialudviklet løsning, hvor AI-modeller er en central del af analysen af netop den information, I har brug for.</p>
      <ul class="checks"><li>AI-modeller til komplekse analyseopgaver</li><li>Håndterer komplekse fejltyper</li><li>Håndterer komplekse sammenhænge</li></ul>
      <a class="btn s" href="kontakt.html">Tag kontakt</a></div></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>Sådan arbejder jeg</h2>
  {STEPS}
</div></section>

<section class="band alt"><div class="wrap narrow">
  <h2>Hvor kan computer vision bruges?</h2>
  <details open><summary>Automatisk kvalitetskontrol</summary><p>Computer vision kan inspicere produkter for fejl, ridser, defekter eller afvigelser fra tolerancer med en præcision, der overstiger det menneskelige øje. Det reducerer spild og sikrer ensartet kvalitet.</p></details>
  <details><summary>Optimering af produktionsprocesser</summary><p>Med 100 % kontrol, mens emnerne produceres, kan udfordringer identificeres hurtigt, så maskinindstillinger kan justeres og nedetid reduceres.</p></details>
  <details><summary>Robot guidance og automation</summary><p>Sammen med industrirobotter giver computer vision præcis positionering og styring, så robotten kan udføre montage, sortering og pakning i et fleksibelt miljø med varierende emner.</p></details>
  <details><summary>Sporbarhed og dokumentation</summary><p>Computer vision kan registrere og dokumentere hvert trin i en proces. Det er afgørende i regulerede brancher som fødevarer og medicinal, og kravene vokser i alle brancher.</p></details>
  <details><summary>Hvad får I ud af det?</summary><ul class="checks"><li>Lavere omkostninger gennem mindre spild og færre fejl</li><li>Højere og mere ensartet kvalitet</li><li>Bedre arbejdsmiljø, når gentagne og tunge opgaver automatiseres</li><li>Konkurrencefordele gennem mere effektiv produktion</li></ul></details>
</div></section>
{CONTACT_BAND}"""

# ---------------------------------------------------------------- cases
cases_body = f"""<section class="band pagehead"><div class="wrap">
  <h1>Cases</h1>
  <p class="lead">Et udsnit af projekter, jeg har udviklet eller været central i. Alle har offentligt tilgængeligt materiale.</p>
  <div class="g3">{''.join(case_card(c, "h2") for c in CASES)}</div>
</div></section>
{CONTACT_BAND}"""


def case_page(c):
    fakta = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in c.get("fakta", []))
    tags = "".join(f"<span>{t}</span>" for t in c["tags"])
    rolle = f"<h2>Min rolle</h2><p>{c['rolle']}</p>" if c.get("rolle") else ""
    video = f'<p><a class="btn s" href="{c["video"]}">Se video af projektet</a></p>' if c.get("video") else ""
    small = " small" if c.get("small") else ""
    others = [o for o in CASES if o is not c][:3]
    return f"""<section class="band pagehead"><div class="wrap">
  <p class="crumb"><a href="cases.html">Cases</a></p>
  <div class="casehero">
    <div>
      <h1>{c['title']}</h1>
      <p class="lead" style="margin-top:14px">{c['teaser']}</p>
      <div class="tags" style="margin-top:14px">{tags}</div>
      <dl class="facts-box">{fakta}</dl>
      {video}
    </div>
    <div class="shot{small}"><img src="img/{c['img']}" alt="{escape(c['alt'])}"></div>
  </div>
</div></section>
<section class="band alt"><div class="wrap narrow casebody">
  <h2 style="margin-top:0">Udfordringen</h2><p>{c['udfordring']}</p>
  <h2>Løsningen</h2><p>{c['loesning']}</p>
  <h2>Resultatet</h2><p>{c['resultat']}</p>
  {rolle}
</div></section>
<section class="band"><div class="wrap">
  <h2>Andre cases</h2>
  <div class="g3">{''.join(case_card(o) for o in others)}</div>
</div></section>
{CONTACT_BAND}"""


# ---------------------------------------------------------------- om
om_body = f"""<section class="band"><div class="wrap about">
  <img class="portrait" src="img/thomas.jpg" alt="Thomas Giselsson, stifter af VisionTec" width="560" height="776">
  <div>
    <h1>Om VisionTec</h1>
    <p class="lead" style="margin-top:14px">VisionTec er en lille, specialiseret virksomhed inden for computer vision og AI. Jeg har stiftet den og driver alle dens aktiviteter.</p>
    <p>Jeg hedder Thomas Giselsson og har arbejdet med computer vision siden 2010: ph.d. i computer vision, udvikler hos et automationshus og otte år som specialist og konsulent i computer vision og AI. I 2024 startede jeg VisionTec.</p>
    <p>Din indgang til VisionTec vil altid være mig personligt, fra første samtale til sidste indkøring og overlevering. Når en opgave kræver mere, trækker jeg på et netværk af leverandører og samarbejdspartnere.</p>
    {CV}
  </div>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Hvorfor vælge VisionTec</h2>
  <div class="g2">
    <div class="svc"><h3>Ekspertise og erfaring</h3><p>Mere end 10 års erfaring med computer vision og AI, opbygget gennem mange projekter i industri, forskning og udvikling. <a href="cases.html">Se cases</a>.</p></div>
    <div class="svc"><h3>Fleksibelt samarbejde</h3><p>Vi definerer min rolle sammen. Jeg kan være jeres totalleverandør eller en del af jeres udviklingsteam.</p></div>
    <div class="svc"><h3>Konkurrencedygtige priser</h3><p>VisionTec er en meget slank virksomhed, og det betyder, at jeg kan levere til en skarp pris.</p></div>
    <div class="svc"><h3>Uafhængig af leverandører</h3><p>Med kendskab og kontakt til flere af de førende leverandører af hardware og software vælger jeg altid den bedste løsning til opgaven.</p></div>
  </div>
</div></section>

<section class="band"><div class="wrap narrow">
  <h2>Et ærligt svar</h2>
  <p>Computer vision og AI er en niche inden for automation, men komplette løsninger bliver i stigende grad afhængige af dem. Er du i tvivl om, hvorvidt din udfordring kan løses med computer vision, så tag kontakt, og vi finder ud af det sammen. Jeg er den første til at sige det, hvis en opgave ikke bør løses med vision, og så gør jeg mit bedste for at sende dig i den rigtige retning.</p>
</div></section>
{CONTACT_BAND}"""

# ---------------------------------------------------------------- kontakt
kontakt_body = f"""<section class="band contact" style="min-height:60vh"><div class="wrap cgrid">
  <div>
    <img class="neglogo" src="img/Primary_logo_camel_case_negative.svg" alt="VisionTec" width="200" height="86">
    <h1>Kontakt</h1>
    <p style="margin-top:14px">Tag endelig fat i mig. Jeg vil altid gerne diskutere, hvordan computer vision og AI kan bruges i din virksomhed. En første samtale er uforpligtende.</p>
  </div>
  <div class="cbox">
    <div><small>Telefon</small><a href="tel:{PHONE}">{PHONE_TXT}</a></div>
    <div><small>E-mail</small><a href="mailto:{EMAIL}?subject=Foresp%C3%B8rgsel%20om%20computer%20vision">{EMAIL}</a></div>
    <div><small>LinkedIn</small><a href="{LINKEDIN}">Thomas Giselsson</a></div>
    <div><small>Adresse</small><span>Kvindevadgyden 4, 5450 Otterup</span></div>
    <div><small>Firma</small><span>VisionTec ApS · CVR 45281124</span></div>
  </div>
</div></section>"""

notfound_body = """<section class="band"><div class="wrap narrow" style="min-height:40vh">
  <h1>Siden findes ikke</h1>
  <p class="lead" style="margin-top:14px">Adressen er måske ændret, da hjemmesiden blev fornyet.</p>
  <div class="btns"><a class="btn p" href="/index.html">Til forsiden</a><a class="btn s" href="/cases.html">Se cases</a><a class="btn s" href="/kontakt.html">Kontakt</a></div>
</div></section>"""

PAGES = [
    ("index.html", "VisionTec – computer vision og AI til industrien",
     "Computer vision og AI til maskinbyggere og produktionsvirksomheder: inspektion, måling, sporbarhed og robot guidance. Fra forundersøgelse til løsning i drift.", index_body, None),
    ("maskinbyggere.html", "Computer vision til maskinbyggere",
     "Visionspecialist til maskinbyggere: risikovurdering før tilbud, visionmodul som underleverance og support under FAT og SAT.", maskin_body, "maskinbyggere.html"),
    ("produktion.html", "Computer vision til produktion",
     "Automatisk inspektion og kvalitetskontrol med computer vision og AI. Løsningsmodeller fra 50.000 kr.", prod_body, "produktion.html"),
    ("cases.html", "Cases", "Udvalgte projekter inden for computer vision og AI: inspektion, 3D-data, AI og robotsortering.", cases_body, "cases.html"),
    ("om.html", "Om VisionTec", "Thomas Giselsson, cand.polyt. og ph.d., har arbejdet med computer vision siden 2010 og stiftede VisionTec i 2024.", om_body, "om.html"),
    ("kontakt.html", "Kontakt", "Kontakt VisionTec: telefon +45 50 12 40 08, e-mail thg@visiontec.dk.", kontakt_body, None),
]


def main():
    out = []
    for f, t, d, b, cur in PAGES:
        out.append((f, page(f, t, d, b, cur)))
    for c in CASES:
        out.append((f"case-{c['slug']}.html", page(f"case-{c['slug']}.html", c["title"], c["teaser"], case_page(c), "cases.html")))
    # 404 bruger rodrelative stier, fordi den vises på vilkårlige adresser
    nf = page("404.html", "Siden findes ikke", "Siden findes ikke.", notfound_body)
    nf = nf.replace('href="style.css"', 'href="/style.css"').replace('src="img/', 'src="/img/').replace('href="favicon.svg"', 'href="/favicon.svg"') \
           .replace('href="fonts/', 'href="/fonts/').replace('href="index.html"', 'href="/"').replace('<a href="maskinbyggere', '<a href="/maskinbyggere') \
           .replace('<a href="produktion', '<a href="/produktion').replace('<a href="cases', '<a href="/cases').replace('<a href="om', '<a href="/om') \
           .replace('href="kontakt.html"', 'href="/kontakt.html"').replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"')
    out.append(("404.html", nf))
    for f, html in out:
        with open(os.path.join(ROOT, f), "w", encoding="utf-8") as fh:
            fh.write(html)
    # sitemap
    urls = [p[0] for p in PAGES] + [f"case-{c['slug']}.html" for c in CASES]
    sm = "".join(f"<url><loc>{DOMAIN}/{'' if u == 'index.html' else u}</loc></url>\n" for u in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
    print(f"{len(out)} sider skrevet til {ROOT}")


if __name__ == "__main__":
    main()
