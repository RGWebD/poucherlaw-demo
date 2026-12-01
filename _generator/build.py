#!/usr/bin/env python3
"""Generator for the Allen L. Poucher, Jr., P.A. design preview (RGWebD). Writes ../site."""
import json, shutil, html, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from icons import I
from data import *
GEN=Path(__file__).parent; OUT=GEN.parent/'site'; BR=GEN.parent/'brand'
e=lambda s: html.escape(str(s),quote=True)
OUT.mkdir(parents=True,exist_ok=True)
for p in OUT.iterdir():
    if p.name=='.git': continue
    shutil.rmtree(p) if p.is_dir() else p.unlink()
A=OUT/'assets'; shutil.copytree(GEN/'assets'/'img',A/'img'); shutil.copytree(GEN/'assets'/'fonts',A/'fonts')
for f in ['poucher-lockup-dark.svg','poucher-lockup-light.svg','poucher-icon.svg']: shutil.copy(BR/f,A/f)
shutil.copy(BR/'png/favicon.ico',OUT/'favicon.ico'); shutil.copy(BR/'png/fav-180.png',OUT/'apple-touch-icon.png')
shutil.copy(BR/'png/fav-32.png',A/'favicon-32.png'); shutil.copy(BR/'png/fav-512.png',A/'favicon-512.png')
shutil.copy(GEN/'src/styles.css',A/'styles.css'); shutil.copy(GEN/'src/script.js',A/'script.js')
LW,LH=866,150
def img(name,w,sizes,alt,eager=False,cls=''):
    W,H=Image.open(A/'img'/f'{name}-{w}.webp').size
    small=[f for f in (A/'img').glob(f'{name}-*.webp') if f.name!=f'{name}-{w}.webp' and re.fullmatch(rf'{re.escape(name)}-\d+\.webp',f.name) and Image.open(f).size[0]<W]
    ss=', '.join(f'assets/img/{f.name} {Image.open(f).size[0]}w' for f in sorted(small))
    ss=(ss+', ' if ss else '')+f'assets/img/{name}-{w}.webp {W}w'
    ld='fetchpriority="high" ' if eager else 'loading="lazy" '
    c=f' class="{cls}"' if cls else ''
    return f'<img src="assets/img/{name}-{w}.webp" srcset="{ss}" sizes="{sizes}" width="{W}" height="{H}" alt="{e(alt)}" {ld}decoding="async"{c}>'
STATUS='<span class="status" data-status><i></i><span>Office hours Mon–Thu 9 AM – 5 PM ET · closed Fridays</span></span>'
def btn_call(cls='',label=None): return f'<a class="btn {cls}" href="{TEL}">{I["phone"]}<span>{label or "Call "+PHONE}</span></a>'
def btn_consult(cls='ghost',label='Request a consultation',topic=''): return f'<a class="btn {cls}" href="contact.html{"?topic="+topic if topic else ""}#consult">{I["doc"]}<span>{label}</span></a>'
NAV=[('practice-areas.html','Practice Areas'),('veterans.html','Veterans'),('about.html','About Allen'),('contact.html','Contact')]
def header(cur):
    items=''.join(f'<a href="{f}"'+(' aria-current="page"' if f==cur else '')+f'>{t}</a>' for f,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="prog" aria-hidden="true"></div>
<header class="hdr"><div class="wrap"><a class="brand" href="index.html" aria-label="{e(SHORT)} home"><img src="assets/poucher-lockup-dark.svg" width="{LW}" height="{LH}" alt="Poucher Law: {e(NAME)}"></a>
<nav class="nav" aria-label="Main">{items}</nav><div class="hdr-cta"><div class="fs" role="group" aria-label="Text size"><button type="button" data-fs="0" aria-pressed="true" aria-label="Standard text size">A</button><button type="button" data-fs="1" aria-pressed="false" aria-label="Larger text">A+</button><button type="button" data-fs="2" aria-pressed="false" aria-label="Largest text">A++</button></div>{btn_call("sm",PHONE)}</div>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile" aria-hidden="true"><a href="index.html">Home</a>{"".join(f'<a href="{f}">{t}</a>' for f,t in NAV)}<div class="ctas">{btn_call("lt")}{btn_consult("lt ghost")}</div><p class="status-wrap">{STATUS}</p><div class="fs-m"><span>Text size</span><div class="fs" role="group" aria-label="Text size"><button type="button" data-fs="0" aria-pressed="true" aria-label="Standard text size">A</button><button type="button" data-fs="1" aria-pressed="false" aria-label="Larger text">A+</button><button type="button" data-fs="2" aria-pressed="false" aria-label="Largest text">A++</button></div></div></nav>'''
def hours_table(): return '<table class="hours"><caption class="sr">Office hours (Eastern Time)</caption>'+''.join(f'<tr data-d="{n}"><th scope="row">{d}</th><td>{t}</td></tr>' for n,d,t,a,b in HOURS)+'</table>'
def footer():
    pages=''.join(f'<li><a href="{f}">{t}</a></li>' for f,t in [('index.html','Home')]+NAV)
    ars=''.join(f'<li><a href="practice-areas.html#{g[0]}">{e(g[1])}</a></li>' for g in GROUPS)
    return f'''<footer class="ftr"><div class="ftr-river" aria-hidden="true"></div><div class="wrap"><div class="ftr-grid">
<div class="ftr-brand"><img src="assets/poucher-lockup-light.svg" width="{LW}" height="{LH}" alt="{e(NAME)}" loading="lazy"><p>Elder law, estate and Medicaid planning, VA benefits, probate and guardianship, from a law office behind a white gate in historic Riverside, Jacksonville.</p><p class="soc"><a href="{FB}" target="_blank" rel="noopener" aria-label="Poucher Law on Facebook">{I["fb"]}</a><a href="{TW}" target="_blank" rel="noopener" aria-label="Poucher Law on X (Twitter)">{I["tw"]}</a></p></div>
<div><h4>Explore</h4><ul>{pages}</ul></div>
<div><h4>Practice areas</h4><ul>{ars}</ul></div>
<div><h4>Office</h4><ul><li>{ADDR1}<br>{CITY}, {REGION} {ZIP}</li><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Mon–Thu 9 AM – 5 PM ET<br>Closed Friday, Saturday &amp; Sunday</li><li>{STATUS}</li></ul></div>
</div><div class="legal"><p><b>{e(DISCLAIMER)}</b></p><p>{e(NOTADVICE)}</p><p>Responsible attorney: {ATTY}, {ADDR1}, {CITY}, {REGION} {ZIP}. Client reviews describe individual experiences and do not guarantee a similar outcome in your matter.</p><p>© 2026 {e(LEGAL)} Design preview by <a href="https://github.com/RGWebD">RGWebD</a>; text and photos from the firm’s own website and Google listing. Official site: <a href="{SITE}">poucherlaw.com</a>.</p></div></div></footer>
<div class="mbar">{btn_call("","Call")}{btn_consult("ghost","Consultation")}</div>
<a class="pill" href="https://github.com/RGWebD" target="_blank" rel="noopener">Design preview by RGWebD<button type="button" aria-label="Hide preview label">{I["x"]}</button></a>'''
def cta(h='Come through <em>the gate.</em>',p=None):
    p=p or f'{CONSULT} The office is open Monday to Thursday and closed on Fridays.'
    return f'''<section class="cta" aria-labelledby="cta-h"><div class="cta-arch" aria-hidden="true"></div><div class="wrap"><div data-r><p class="kick">Talk it through</p><h2 id="cta-h" class="split-h">{h}</h2><p>{e(p)}</p><div class="btns">{btn_call("lt xl")}{btn_consult("lt ghost")}</div></div>
<div class="cta-side" data-r style="--d:.15s"><p>{STATUS}</p><p class="line-i">{I["pin"]}<span>{ADDR1}, {CITY}, {REGION} {ZIP}</span></p><p class="line-i">{I["clock"]}<span>Mon–Thu 9–5 ET · closed Fri–Sun</span></p><p class="line-i">{I["access"]}<span>Wheelchair-accessible entrance, parking and restroom</span></p></div></div></section>'''
def phero(kick,h1,sr,lead,crumb,extra='',photo='',cls=''):
    ph=f'<div class="phero-ph">{photo}</div>' if photo else ''
    return f'''<section class="phero{" has-ph" if photo else ""}{" "+cls if cls else ""}">{'<div class="stars" aria-hidden="true"></div><div class="stripes" aria-hidden="true"></div>' if cls=="vet" else '<div class="dapple" aria-hidden="true"></div>'}<div class="wrap"><div><p class="crumbs"><a href="index.html">Home</a> / {crumb}</p><p class="kick">{kick}</p><h1 class="split-h">{h1}<span class="sr"> {sr}</span></h1><p class="lead">{lead}</p>{extra}</div>{ph}</div></section>'''
def firm_ld():
    return {'@context':'https://schema.org','@type':['LegalService','Attorney'],'@id':BASE+'#firm','name':NAME,'legalName':LEGAL,'alternateName':['Poucher Law','The Law Office of Allen L. Poucher, Jr., P.A.'],
      'description':'A law office in historic Riverside, Jacksonville, Florida, handling elder law, estate and Medicaid planning, VA benefits planning, probate and guardianship, disability matters and real estate.',
      'url':BASE,'logo':BASE+'assets/favicon-512.png','image':[BASE+'assets/og-image.jpg',BASE+'assets/img/gate-sign-1500.webp'],'telephone':'+1-904-389-2200','email':EMAIL,
      'address':{'@type':'PostalAddress','streetAddress':ADDR1,'addressLocality':CITY,'addressRegion':REGION,'postalCode':ZIP,'addressCountry':'US'},
      'geo':{'@type':'GeoCoordinates','latitude':LAT,'longitude':LNG},'hasMap':GMAPS,
      'openingHoursSpecification':[{'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday'],'opens':'09:00','closes':'17:00'}],
      'areaServed':[{'@type':'City','name':'Jacksonville, FL'}],
      'knowsAbout':[x for g in GROUPS for x in g[3]],
      'employee':[{'@type':'Person','name':ATTY,'jobTitle':'Attorney','image':BASE+'assets/img/allen-portrait-480.webp','alumniOf':[{'@type':'CollegeOrUniversity','name':'University of Florida'},{'@type':'CollegeOrUniversity','name':'University of Southern California'}],'worksFor':{'@id':BASE+'#firm'}}],
      'sameAs':[SITE,GMAPS,FB,TW],
      'amenityFeature':[{'@type':'LocationFeatureSpecification','name':n,'value':True} for n in ATTRS]}
def bc_ld(items): return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+u} for i,(n,u) in enumerate([('Home','')]+items)]}
def faq_ld(qs): return {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':re.sub('<[^>]+>','',a)}} for q,a,s in qs]}
def page(fname,title,desc,body,cur=None,ld=(),veil=False):
    canon=BASE+('' if fname=='index.html' else fname)
    lds=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in [firm_ld()]+list(ld))
    v=''
    if veil:
        v=f'''<div class="veil" role="dialog" aria-label="Intro: the gate opens"><div class="gate-frame"><div class="gate-sign"><span>Law Office of</span><b>Allen L. Poucher, Jr. PA</b></div><div class="doors"><div class="door l"><i class="strap a"></i><i class="strap b"></i></div><div class="door r"><i class="strap a"></i><i class="strap b"></i></div></div></div><button class="skipi" type="button">Skip intro</button></div>'''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}"><meta name="robots" content="index,follow"><meta name="theme-color" content="#1C3A31">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}assets/og-image.jpg"><meta property="og:site_name" content="{e(NAME)}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/instrument.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css">{lds}</head><body>{v}{header(cur)}<main id="main">{body}</main>{footer()}<script src="assets/script.js" defer></script></body></html>'''
# ---------- components
RIVER_D='M10,120 C 120,20 230,20 330,110 S 540,215 640,125 S 850,25 950,110 S 1130,200 1190,120'
def river():
    tabs=''.join(f'<button type="button" role="tab" id="stop-{s[0]}" aria-controls="rcard" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" data-i="{i}"><span class="rn">{i+1:02d}</span><span class="rt"><b>{e(s[1])}</b><small>{e(s[2])}</small></span></button>' for i,s in enumerate(STOPS))
    data=[{'key':s[0],'name':s[1],'when':s[2],'icon':I[s[3]],'areas':s[4],'sum':s[5],'q':s[6],'src':s[7]} for s in STOPS]
    s=STOPS[0]
    svg=f'''<svg class="rsvg" viewBox="0 0 1200 240" preserveAspectRatio="none" aria-hidden="true"><path class="bank" d="{RIVER_D}"/><path class="water" d="{RIVER_D}"/><path class="current" d="{RIVER_D}"/><g class="dots"></g><g class="boat"><circle r="15"/><path d="M-7,2 h14 l-3,5 h-8z M0,2 V-9 l7,9"/></g></svg>'''
    return f'''<div class="head" data-r><p class="kick">The river road</p><h2 class="split-h">Where are you <em>on the river?</em></h2><p class="lead">Life doesn’t arrive in practice areas. Pick the bend closest to where your family is, and see which of the firm’s services fit.</p></div>
<div class="river" data-r><div class="rwrap">{svg}</div>
<div class="rgrid"><div class="rtabs" role="tablist" aria-label="Stages along the river">{tabs}</div>
<article class="rcard" id="rcard" role="tabpanel" aria-labelledby="stop-{s[0]}" aria-live="polite"><div class="rc-top"><span class="rc-ic" data-f="ic">{I[s[3]]}</span><span class="rc-when" data-f="when">{e(s[2])}</span></div>
<h3 data-f="name">{e(s[1])}</h3><p data-f="sum">{e(s[5])}</p><ul class="rc-areas" data-f="areas">{"".join(f"<li>{e(a)}</li>" for a in s[4])}</ul>
<blockquote data-f="q"><span>“{e(s[6])}”</span><small>From the firm’s {e(s[7]).lower()}</small></blockquote>
<div class="btns"><a class="btn" data-f="go" href="contact.html?topic={s[0]}#consult">{I["doc"]}<span>Ask about this</span></a><a class="tlink" href="practice-areas.html">All practice areas {I["arrow"]}</a></div></article></div>
<p class="fine">General information only, not legal advice. Every family’s situation is different.</p></div>
<script type="application/json" id="river-data">{json.dumps(data,ensure_ascii=False).replace("</","<\\/")}</script>'''
def week():
    cells=''.join(f'<li data-d="{n}" class="{"on" if a else "off"}"><b>{d[:3]}</b><span>{"9–5" if a else "Closed"}</span></li>' for n,d,t,a,b in HOURS)
    return f'<ol class="week" aria-label="Office days: Monday to Thursday 9 to 5; closed Friday, Saturday and Sunday">{cells}</ol>'
def checklist():
    items=''.join(f'<li><label><input type="checkbox" data-c="{k}"><span class="box" aria-hidden="true">{I["check"]}</span><span class="ct"><b>{e(t)}</b>{f"<small>{e(s)}</small>" if s else ""}</span></label></li>' for k,t,s in CHECK)
    return f'''<div class="clist" data-r><div class="cl-head"><span class="cl-ic">{I["list"]}</span><div><p class="kick">Kitchen-table checklist</p><h3>Start with a list.</h3></div><span class="cl-count" aria-live="polite"><b data-cl="n">0</b>/{len(CHECK)}</span></div>
<div class="cl-bar" aria-hidden="true"><i></i></div><ul>{items}</ul>
<div class="btns"><a class="btn sm" data-cl="mail" href="mailto:?subject=My%20planning%20checklist">{I["mail"]}<span>Email this list to myself</span></a><button class="btn sm ghost" type="button" data-cl="print">{I["print"]}<span>Print</span></button></div>
<p class="fine">Nothing is saved or sent anywhere; it stays on this page. Bring the list to your consultation.</p></div>'''
def hours_chart():
    A,B=540,1020; cols=''; days=''
    for n,d,t,a,b in HOURS:
        inner=f'<span class="bar" style="--t:0%;--h:100%"></span>' if a is not None else '<span class="closed">Closed</span>'
        cols+=f'<div class="col{" fri" if n==5 else ""}" data-d="{n}">{inner}</div>'
        days+=f'<span>{d[:3]}<small>{"9a–5p" if a is not None else "Closed"}</small></span>'
    ax=f'<span style="--x:0%">9 AM</span><span style="--x:{(780-A)/(B-A)*100:.1f}%">1 PM</span><span style="--x:100%">5 PM</span>'
    return f'''<figure class="hchart" data-a="{A}" data-b="{B}"><div class="plot" role="img" aria-label="Office hours chart: Monday to Thursday 9 AM to 5 PM; closed Friday, Saturday and Sunday"><div class="axis" aria-hidden="true">{ax}</div><div class="cols">{cols}</div></div><div class="days" aria-hidden="true">{days}</div><figcaption>Hours as listed on Google. The firm’s own site adds: “{FRIDAY}”</figcaption></figure>'''
def reviews():
    cards=''
    for i,(n,t,st,when) in enumerate(REVIEWS):
        stars=f'<span class="rq-stars" aria-label="{st} out of 5 stars">{"★"*st}</span>' if st else '<span class="rq-nostars">Star rating not recorded</span>'
        cards+=f'<figure class="rq" data-r style="--d:{i*.07:.2f}s"><blockquote>“{e(t)}”</blockquote><figcaption><b>{e(n)}</b>{stars}<small>Google review · {e(when)} · excerpt</small></figcaption></figure>'
    return f'''<div class="head" data-r><p class="kick">In clients’ words</p><h2 class="split-h">Excerpts from <em>Google reviews.</em></h2><p class="lead">Short excerpts, quoted as written and cut where Google cut them (…). The firm’s listing shows a 4.4 average from 20 Google reviews.</p></div><div class="rqs">{cards}</div><p class="fine c">Reviews describe individual experiences and do not guarantee a similar outcome in your matter. <a href="{GMAPS}" target="_blank" rel="noopener">Read all reviews on Google</a>.</p>'''
FAQ=[('Is the office open on Fridays?',f'No. The office is open Monday through Thursday, 9 AM to 5 PM Eastern, and closed Friday, Saturday and Sunday. Their website says: “{FRIDAY}”','Google listing and the firm’s website'),
 ('Is there a charge for the first consultation?',f'Per the firm’s contact page: {CONSULT_SRC}','The firm’s website'),
 ('Does the firm help veterans with VA benefits?',f'Yes. Per the firm’s Veterans Services page, {ATTY} is accredited by the VA to represent veterans, surviving spouses and their families in matters concerning Veteran Benefits.','The firm’s website'),
 ('What should I bring to a first meeting?','His bio suggests starting with a list of your assets, then your liabilities, plus your benefits policies and what each is for. The checklist on the home page walks through it.','Allen’s bio on the firm’s website'),
 ('Where is the office, and is it accessible?',f'{ADDR1}, {CITY}, {REGION} {ZIP}, in historic Riverside. Look for the white gate with the firm’s sign. Google lists a wheelchair-accessible entrance, parking lot and restroom.','Google listing'),
 ('Can I email the office?',f'Yes: <a href="mailto:{EMAIL}">{EMAIL}</a> (as listed on the firm’s website). Please don’t include confidential details until you’ve spoken with an attorney.','The firm’s website')]
def faq(): return '<div class="faq">'+''.join(f'<details data-r><summary>{q}{I["plus"]}</summary><div><p>{a}</p><p class="src">Source: {s}</p></div></details>' for q,a,s in FAQ)+'</div>'
PAGES=[]
def add(fname,title,desc,body,**k): PAGES.append((fname,title,desc,body,k))
# ---------- home
hero=f'''<section class="hero"><div class="dapple" aria-hidden="true"></div><div class="wrap">
<div class="hero-copy"><p class="kick">{I["oak"]}Historic Riverside · Jacksonville, Florida</p>
<h1 class="split-h">Elder law &amp; estate planning, <em>behind the white gate.</em><span class="sr"> {NAME}, {ADDR1}, Jacksonville, FL</span></h1>
<p class="lead">{ATTY}’s law office on Riverside Avenue helps families with elder law, estate and Medicaid planning, VA benefits, probate and guardianship.</p>
<div class="btns">{btn_call("xl")}{btn_consult()}</div>
<div class="trust"><span class="tc">{STATUS}</span><span class="tc">{I["flag"]}Accredited by the VA</span><a class="tc" href="contact.html#map">{I["pin"]}2257 Riverside Ave</a></div></div>
<figure class="hero-arch">{img("gate-sign",1000,"(max-width: 900px) 92vw, 520px","The white board gate at 2257 Riverside Avenue with its sign: Law Office of Allen L. Poucher, Jr. PA",eager=True)}<figcaption>{I["gate"]}The gate on Riverside Avenue</figcaption></figure></div>
<div class="hero-river" aria-hidden="true"><svg viewBox="0 0 1440 90" preserveAspectRatio="none"><path d="M0,50 C 240,10 480,90 720,50 S 1200,10 1440,50 V90 H0Z"/></svg></div></section>'''
friday=f'''<section class="friday" aria-label="Office days"><div class="wrap"><div class="fr-note"><span class="fr-ic">{I["cal"]}</span><p><b>Closed Fridays.</b> <span>“{FRIDAY}”</span> <small>From the firm’s home page</small></p></div>{week()}</div></section>'''
words=f'''<section class="sec words"><div class="wrap"><figure class="pull" data-r><span class="pq" aria-hidden="true">“</span><blockquote>{e(HOLISTIC)} …</blockquote><figcaption><img src="assets/img/allen-portrait-480.webp" width="480" height="640" alt="" loading="lazy"><span><b>{ATTY}</b><small>From the firm’s home page</small></span></figcaption></figure>
<div class="words-side" data-r style="--d:.12s"><p>{e(ANSWERS)}</p><p class="mute">From the firm’s website.</p><a class="tlink" href="about.html">Read Allen’s story {I["arrow"]}</a></div></div></section>'''
listsec=f'''<section class="sec alt listsec"><div class="wrap ls-grid"><div data-r><p class="kick">Before you call</p><h2 class="split-h">Proactive, <em>not reactive.</em></h2><blockquote class="lq">“{e(LISTQ)}”<small>{ATTY}, from his bio on the firm’s site</small></blockquote><p class="mute">Tick off what you have. The count keeps you honest, and you can email or print the list for your first meeting.</p></div>{checklist()}</div></section>'''
vet=f'''<section class="vetband"><div class="stars" aria-hidden="true"></div><div class="wrap vb-grid"><div data-r><p class="kick">{I["medal"]}Veterans services</p><h2 class="split-h">For those who served, <em>and their families.</em></h2><p>{e(VA_ACC)}</p><p class="mute">From the firm’s Veterans Services page.</p><div class="btns"><a class="btn lt" href="veterans.html">{I["flag"]}<span>Veterans services</span></a></div></div>
<ul class="vb-list" data-r style="--d:.12s"><li class="vb-h">The VA may pay for your:</li>{"".join(f"<li>{I['check']}<span>{e(x)}</span></li>" for x in VA_PAYS[:4])}<li class="vb-more"><a href="veterans.html">and more {I["arrow"]}</a></li></ul></div><div class="stripes" aria-hidden="true"></div></section>'''
riverside=f'''<section class="sec rside"><div class="wrap"><div class="head" data-r><p class="kick">{I["wave"]}Rooted in Riverside</p><h2 class="split-h">A neighborhood office <em>near the St. Johns.</em></h2><p class="lead">The office sits on Riverside Avenue in one of Jacksonville’s historic neighborhoods. Walk through the white gate into the garden.</p></div>
<div class="rs-grid"><figure class="rs-a" data-r>{img("gate-garden",1000,"(max-width: 900px) 92vw, 420px","The white gate and garden path at the law office, framed by palms and live oaks")}<figcaption>Through the gate, into the garden.</figcaption></figure>
<figure class="rs-b" data-r style="--d:.1s">{img("memorial-park",940,"(max-width: 900px) 92vw, 720px","The winged statue at Memorial Park on the St. Johns River in Riverside")}<figcaption>Riverside’s Memorial Park on the St. Johns River. Neighborhood photo, not the office.</figcaption></figure>
<div class="rs-c" data-r style="--d:.18s"><p class="big">{ADDR1}</p><p>{CITY}, {REGION} {ZIP}</p><p class="line-i">{I["access"]}<span>Wheelchair-accessible entrance, parking lot and restroom (Google listing)</span></p><a class="tlink" href="{DIRECTIONS}" target="_blank" rel="noopener">Get directions {I["arrow"]}</a></div></div></div></section>'''
add('index.html',f'{SHORT} | Elder Law & Estate Planning in Riverside, Jacksonville FL',f'{NAME}: elder law, estate and Medicaid planning, VA benefits, probate and guardianship at {ADDR1}, Jacksonville, FL. Call {PHONE}. Mon–Thu 9–5; closed Fridays.',
 hero+friday+f'<section class="sec">{"<div class=\"wrap\">"+river()+"</div>"}</section>'+words+listsec+vet+riverside+f'<section class="sec alt"><div class="wrap">{reviews()}</div></section>'+cta(),veil=True)
# ---------- practice areas
grp=''
for i,(k,t,ic,items,q) in enumerate(GROUPS):
    src={'elder':'Practice Areas & home page','estate':'Practice Areas & home page','disability':'Practice Areas page (Social Security Disability: home page)','realestate':'Practice Areas page (closings: home page)'}[k]
    grp+=f'''<article class="pa" id="{k}" data-r><div class="pa-n">{i+1:02d}</div><div class="pa-body"><div class="pa-hd"><span class="pa-ic">{I[ic]}</span><h2>{e(t)}</h2></div>{f'<p class="pa-q">“{e(q)}”</p>' if q else ''}<ul>{"".join(f"<li>{I['check']}<span>{e(x)}</span></li>" for x in items)}</ul><p class="src">Listed on the firm’s {src}.</p>
<div class="btns">{btn_consult("sm","Ask about "+t.split(",")[0].split(" &")[0].lower(),{"elder":"care","estate":"early","disability":"guardian","realestate":"property"}[k])}</div></div></article>'''
add('practice-areas.html',f'Practice Areas | Elder Law, Estate Planning, Probate | {SHORT}',f'Practice areas of {NAME}, Riverside, Jacksonville: elder law, Medicaid planning, estate planning, probate and guardianship, VA benefits, disability matters and real estate.',
 phero('Practice areas','What the firm <em>handles.</em>','Practice areas of Allen L. Poucher, Jr., P.A.',e(ANSWERS),'Practice Areas',f'<div class="btns">{btn_call("lt")}{btn_consult("lt ghost")}</div>')+
 f'<section class="sec"><div class="wrap pa-list">{grp}</div></section><section class="sec alt"><div class="wrap">{river()}</div></section><section class="sec"><div class="narrow"><div class="head" data-r><p class="kick">Questions</p><h2 class="split-h">Good to know.</h2></div>{faq()}</div></section>'+cta(),
 cur='practice-areas.html',ld=[bc_ld([('Practice Areas','practice-areas.html')]),faq_ld(FAQ)])
# ---------- veterans
add('veterans.html',f'Veterans Services & VA Benefits | {SHORT}, Jacksonville FL',f'{ATTY} is accredited by the VA to represent veterans, surviving spouses and their families. VA benefits planning, applications and appeals in Jacksonville. Call {PHONE}.',
 phero('Veterans services','You earned it <em>by serving.</em>','Veterans services at Allen L. Poucher, Jr., P.A.',e(VA_INTRO)+' <span class="mute">(From the firm’s Veterans Services page.)</span>','Veterans',f'<div class="btns">{btn_call("lt")}{btn_consult("lt ghost","Ask about VA benefits","veterans")}</div>',cls='vet')+
 f'''<section class="sec vet-main"><div class="wrap vm-grid"><div data-r><p class="kick">{I["medal"]}Accredited by the VA</p><h2 class="split-h">Representation before <em>the VA.</em></h2><blockquote class="lq">“{e(VA_ACC)}”<small>From the firm’s Veterans Services page</small></blockquote>
<ul class="ticks"><li>{I["check"]}<span>VA benefits planning, applications and appeals</span></li><li>{I["check"]}<span>VA pension cases with aid and attendance benefits (home page)</span></li><li>{I["check"]}<span>Associate member, Duval County Chapter of Vietnam Veterans Association</span></li><li>{I["check"]}<span>Seminars for veterans’ groups, hosted by the firm’s staff</span></li></ul></div>
<div class="vcard" data-r style="--d:.12s"><div class="vc-stars" aria-hidden="true"></div><h3>The VA may pay for your:</h3><ol>{"".join(f"<li><span>{i+1}</span>{e(x)}</li>" for i,x in enumerate(VA_PAYS))}</ol><p>{e(VA_CLOSE)}</p><p class="src">List and text from the firm’s Veterans Services page. Eligibility depends on your circumstances.</p></div></div></section>
<section class="sec alt"><div class="narrow"><figure class="rq solo" data-r><blockquote>“{e(REVIEWS[3][1])}”</blockquote><figcaption><b>{REVIEWS[3][0]}</b><span class="rq-nostars">Star rating not recorded</span><small>Google review · {REVIEWS[3][3]} · excerpt</small></figcaption></figure><p class="fine c">Reviews describe individual experiences and do not guarantee a similar outcome in your matter.</p></div></section>'''+cta('Talk to us about <em>your benefits.</em>',f'Call {PHONE} to ask whether you qualify. {CONSULT}'),
 cur='veterans.html',ld=[bc_ld([('Veterans','veterans.html')])])
# ---------- about
bio=''.join(f'<section class="bio-s" data-r><h2>{e(h)}</h2>{"".join(f"<p>{e(p)}</p>" for p in ps)}</section>' for h,ps in BIO)
add('about.html',f'About {ATTY} | Elder Law Attorney in Riverside, Jacksonville | {SHORT}',f'Meet {ATTY}: why he chose elder law, his approach to estate and long term care planning, education (University of Florida, J.D.) and Florida Bar section memberships.',
 phero('About the firm','Why Allen chose <em>elder law.</em>',f'About {ATTY}','His own words, from the firm’s website: a friend without advance directives, and a lifetime of helping families plan before they have to.','About Allen','',photo=f'<figure class="portrait">{img("allen-portrait",480,"(max-width: 900px) 60vw, 320px",f"{ATTY}, portrait from the firm’s website",eager=True)}<figcaption>{ATTY}</figcaption></figure>')+
 f'''<section class="sec"><div class="wrap bio-grid"><div class="bio"><p class="kick">In his words</p>{bio}<p class="src">Text as written on the firm’s Meet Our Team page. Two sentences were left out (marked …) and his VA credential is described as “accredited by the VA,” the wording the firm’s Veterans Services page uses.</p></div>
<aside class="bio-side"><div class="ccard" data-r><h3>{I["grad"]}Education</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in EDU)}</ul></div><div class="ccard" data-r style="--d:.08s"><h3>{I["scales"]}Licenses &amp; memberships</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in MEMBER)}</ul></div>
<div class="ccard" data-r style="--d:.16s"><h3>{I["users"]}Support staff</h3><ul class="staff">{"".join(f"<li><b>{e(n)}</b><small>{e(r)}</small><span>{e(d)}</span></li>" for n,r,d in STAFF)}</ul><p class="src">From the firm’s Meet Our Team page.</p></div></aside></div></section>'''+cta(),
 cur='about.html',ld=[bc_ld([('About Allen','about.html')]),{'@context':'https://schema.org','@type':'ProfilePage','mainEntity':{'@type':'Person','name':ATTY,'jobTitle':'Attorney','worksFor':{'@id':BASE+'#firm'}}}])
# ---------- contact
opts=''.join(f'<option value="{s[0]}">{e(s[1])}</option>' for s in STOPS)
form=f'''<form class="form" id="consult-form" data-to="{EMAIL}" novalidate><p class="kick">Consultation request</p><h2 id="consult">Tell us a little.</h2><p class="mute">Tap <b>Send</b> and your email app opens a ready-to-send message to {EMAIL}. Nothing is sent until you press send there. Prefer the phone? Call {PHONE}, Monday to Thursday.</p>
<div class="fgrid"><label>Your name<input id="f-name" name="name" autocomplete="name" required></label><label>Phone<input id="f-phone" type="tel" name="phone" autocomplete="tel" inputmode="tel" required></label>
<label>Email<input id="f-email" type="email" name="email" autocomplete="email"></label><label>Good time to call (Mon–Thu)<input id="f-time" name="time" placeholder="e.g. Tuesday morning"></label>
<label class="full">What’s it about?<select id="f-topic" name="topic"><option value="">Not sure / something else</option>{opts}</select></label>
<label class="full">A few words about your situation<textarea id="f-desc" name="desc" required placeholder="A sentence or two is plenty. Please leave out confidential details for now."></textarea></label></div>
<p class="err" hidden></p><div class="btns"><button class="btn" type="submit">{I["mail"]}<span>Send by email</span></button>{btn_call("ghost")}</div>
<p class="fine">{I["info"]}<span>Contacting the firm doesn’t create an attorney-client relationship. Please don’t include confidential information until you’ve spoken with an attorney.</span></p></form>'''
side=f'''<div><div class="ccard" data-r><h3>Call the office</h3><a class="bigphone" href="{TEL}">{PHONE}</a><p>{STATUS}</p><p class="line-i">{I["mail"]}<a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="ccard" data-r style="--d:.08s"><h3>Office</h3><p class="line-i">{I["pin"]}<span>{ADDR1}<br>{CITY}, {REGION} {ZIP}</span></p><p class="line-i">{I["gate"]}<span>Look for the white gate with the firm’s sign.</span></p><p class="line-i">{I["access"]}<span>Wheelchair-accessible entrance, parking lot and restroom (Google listing)</span></p><p style="margin-top:12px"><a class="tlink" href="{DIRECTIONS}" target="_blank" rel="noopener">Get directions {I["arrow"]}</a></p></div>
<div class="ccard" data-r style="--d:.16s"><h3>Hours <small class="mute" style="font:600 .8rem var(--sans)">Eastern Time</small></h3>{hours_table()}</div></div>'''
add('contact.html',f'Contact | {SHORT}, 2257 Riverside Ave, Jacksonville FL',f'Contact {NAME}: {ADDR1}, Jacksonville, FL {ZIP}. Call {PHONE} or email {EMAIL}. Open Mon–Thu 9–5; closed Fridays.',
 phero('Contact','Find the <em>white gate.</em>','Contact Allen L. Poucher, Jr., P.A.',f'Call {PHONE} or send a consultation request below. The office is at {ADDR1} in Riverside, open Monday to Thursday.','Contact',f'<div class="btns">{btn_call("lt")}<a class="btn lt ghost" href="{DIRECTIONS}" target="_blank" rel="noopener">{I["pin"]}<span>Directions</span></a></div>')+f'''
<section class="sec tight"><div class="wrap contact">{form}{side}</div></section>
<section class="sec tight" style="padding-top:0" id="map"><div class="wrap map-grid"><iframe class="map" title="Map of {e(NAME)}, {ADDR1}, Jacksonville" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={LAT},{LNG}&amp;z=16&amp;output=embed"></iframe><figure class="map-ph" data-r>{img("gate-sign",600,"(max-width: 900px) 92vw, 300px","The gate sign: Law Office of Allen L. Poucher, Jr. PA")}<figcaption>What you’re looking for.</figcaption></figure></div></section>
<section class="sec alt"><div class="wrap two"><div data-r><p class="kick">Office hours</p><h2 class="split-h">Four days <em>a week.</em></h2>{hours_chart()}</div>
<div data-r style="--d:.1s"><p class="kick">Questions</p><h2 class="split-h">Good to know.</h2>{faq()}</div></div></section>
'''+cta(),cur='contact.html',ld=[bc_ld([('Contact','contact.html')]),faq_ld(FAQ)])
add('404.html',f'Page not found | {SHORT}','This page isn’t here.',f'''<section class="nf"><div class="dapple" aria-hidden="true"></div><div class="narrow"><p class="kick">404</p><h1 class="split-h">This path <em>ends at the river.</em></h1><p class="lead" style="margin-inline:auto">The page you wanted isn’t here. Head back through the gate, or just call.</p><div class="btns" style="justify-content:center"><a class="btn" href="index.html">{I["gate"]}<span>Back to the home page</span></a>{btn_call("ghost")}</div></div></section>''')
# ---------- write
for fname,title,desc,body,k in PAGES:
    h=page(fname,title,desc,body,k.get('cur'),k.get('ld',()),veil=k.get('veil',False))
    if fname=='404.html':
        def absu(m):
            a,v=m.group(1),m.group(2)
            if a=='srcset': return f'{a}="'+', '.join(BASE+x.strip() for x in v.split(','))+'"'
            return f'{a}="{BASE}{v}"'
        h=re.sub(r'(href|src|srcset)="(?!https?:|tel:|mailto:|sms:|#|data:)([^"]+)"',absu,h)
        h=h.replace('<meta name="robots" content="index,follow">','<meta name="robots" content="noindex">')
    (OUT/fname).write_text(h,encoding='utf-8')
# OG image
og=Image.new('RGB',(1200,630),'#F6F1E6'); dr=ImageDraw.Draw(og)
ph=Image.open(GEN/'assets/img/gate-sign-1000.webp').convert('RGB'); ph=ph.resize((420,560))
mask=Image.new('L',(420,560),0); md=ImageDraw.Draw(mask); md.rectangle((0,210,420,560),fill=255); md.ellipse((0,0,420,420),fill=255)
dr.rectangle((700,0,1200,630),fill='#1C3A31'); og.paste(ph,(740,70),mask)
lk=Image.open(BR/'png'/'poucher-lockup-dark-1200.png').convert('RGBA'); lk=lk.resize((600,int(lk.height*600/lk.width))); og.paste(lk,(60,80),lk)
def font(p,sz):
    try: return ImageFont.truetype(p,sz)
    except Exception: return ImageFont.load_default()
sans='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; sansb='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
dr.text((60,300),'Elder law & estate planning',font=font(sansb,34),fill='#1C3A31'); dr.text((60,348),'in historic Riverside, Jacksonville',font=font(sansb,34),fill='#1C3A31')
dr.text((60,416),'Medicaid · VA benefits · Probate · Guardianship',font=font(sans,23),fill='#44564F')
dr.rounded_rectangle((60,486,470,548),radius=31,fill='#B8902C'); dr.text((92,502),f'Call {PHONE}',font=font(sansb,25),fill='#1C2A25')
og.save(A/'og-image.jpg',quality=86)
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
urls=[p[0] for p in PAGES if p[0]!='404.html']
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc><lastmod>2026-11-30</lastmod></url>' for u in urls)+'</urlset>\n')
L=[f'# {NAME}','',f'> A law office in historic Riverside, Jacksonville, Florida (Google category: Attorney). Elder law, estate and Medicaid planning, VA benefits, probate and guardianship, disability matters and real estate.','','Note: this is a design preview by RGWebD. Official site: '+SITE,'','## Key facts',
 f'- Office: {ADDR1}, {CITY}, {REGION} {ZIP} (geo {LAT}, {LNG}); entrance is a white gate with the firm’s sign',f'- Phone: {PHONE}',f'- Email (their website): {EMAIL}','- Hours (Eastern): Monday–Thursday 9 AM–5 PM; closed Friday, Saturday and Sunday',f'- Their website: "{FRIDAY}"',
 f'- Initial consultation at no cost, per their contact page',f'- Attorney: {ATTY}. Juris Doctor, University of Florida; Bachelor of Science, University of Southern California (as listed on their website)',f'- {ATTY} is accredited by the VA to represent veterans, surviving spouses and their families (their Veterans Services page)',
 '- Accessibility: wheelchair-accessible entrance, parking lot and restroom (Google listing)',f'- Social (linked from their website): {FB} · {TW}','','## Practice areas (from their website)']+[f'- {g[1]}: '+'; '.join(g[3]) for g in GROUPS]+['','## Pages']+[f'- [{t.split(" | ")[0]}]({BASE}{"" if f=="index.html" else f})' for f,t,_,_,_ in PAGES if f!='404.html']+['','## Notice',DISCLAIMER,NOTADVICE]
(OUT/'llms.txt').write_text('\n'.join(L)+'\n',encoding='utf-8')
(OUT/'.nojekyll').write_text('')
(OUT/'README.md').write_text(f'# {SHORT}: design preview\n\nA design preview website built by RGWebD for {NAME}, Riverside, Jacksonville FL. Not the official site ({SITE}).\n\nGenerated by `_generator/build.py`.\n')
g=OUT/'_generator'; g.mkdir()
for f in ['build.py','data.py','icons.py']: shutil.copy(GEN/f,g/f)
shutil.copytree(GEN/'src',g/'src')
print('pages',len(PAGES),'built ->',OUT)
