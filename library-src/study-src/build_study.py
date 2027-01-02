#!/usr/bin/env python3
"""Free Study Resources: class -> subject -> chapters / board mocks / most expected.

Writes  /free-library.html, /12th/, /12th/<subject>/, /11th/, /11th/<subject>/, /10th/
Reads   library.json, board-src/summary.json and the chapter pages (for question counts).
Run it again after build.py or build_board.py (both call it at the end).
Biology: when its chapters exist, add it to library.json and board-src and it turns on by itself.
"""
import os, re, json, html, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); SITE = 'https://www.mindskyra.com'
E = html.escape; WA = '917058623898'; LOGIN = '/login.html?role=student'
TODAY = datetime.date.today().isoformat()
rd = lambda p: open(os.path.join(ROOT, p.lstrip('/')), encoding='utf-8').read()
LIB = {c['slug']: c for c in json.load(open(os.path.join(ROOT, 'library-src/library.json'), encoding='utf-8'))['classes']}
BOARD = json.load(open(os.path.join(ROOT, 'library-src/board-src/summary.json'), encoding='utf-8'))
SUB = {'physics': 'Physics', 'chemistry': 'Chemistry', 'maths': 'Mathematics', 'biology': 'Biology'}
ic = lambda d, c='': f'<svg class="i{" " + c if c else ""}" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I = {'go': ic('<path d="M5 12h14M13 6l6 6-6 6"/>'), 'back': ic('<path d="M19 12H5M11 6l-6 6 6 6"/>'), 'dl': ic('<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>'), 'find': ic('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>'),
     'physics': ic('<circle cx="12" cy="12" r="1.4"/><ellipse cx="12" cy="12" rx="10" ry="4"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/>'),
     'chemistry': ic('<path d="M9 3h6M10 3v6L4.800 18.300A1.800 1.800 0 0 0 6.400 21h11.200a1.800 1.800 0 0 0 1.600-2.700L14 9V3M7.500 15h9"/>'),
     'maths': ic('<path d="M18 7V4H6l7 8-7 8h12v-3"/>'), 'biology': ic('<path d="M5 19C4 10 9 4 20 4c0 11-6 16-15 15zM5 19c3-5 6-8 10-10"/>'),
     'ch': ic('<path d="M12 6.500C9 4.500 6 4.300 3 5v14c3-.7 6-.5 9 1.500 3-2 6-2.200 9-1.500V5c-3-.7-6-.5-9 1.500zM12 6.500v14"/>'), 'mock': ic('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M8.500 14.500l2.200 2.200 4.300-4.400"/>'),
     'exp': ic('<path d="m12 3 2.800 5.700 6.200.9-4.500 4.400 1.100 6.200L12 17.300l-5.600 2.900 1.100-6.200L3 9.600l6.200-.9z"/>'), 'test': ic('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.500 2M9.500 2.500h5"/>'),
     'moon': ic('<path d="M21 12.800A9 9 0 1 1 11.200 3a7 7 0 0 0 9.800 9.800z"/>', 'moon'), 'sun': ic('<circle cx="12" cy="12" r="4.200"/><path d="M12 2v2.500M12 19.500V22M4.200 4.200 6 6M18 18l1.800 1.800M2 12h2.500M19.500 12H22M4.200 19.800 6 18M18 6l1.800-1.800"/>', 'sun')}
ORG = {'@type': 'EducationalOrganization', '@id': SITE + '/#org', 'name': 'MindSkyra Institute', 'url': SITE + '/', 'logo': SITE + '/assets/logo.png', 'telephone': '+91-7058623898', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Uttam Nagar, Pune', 'addressRegion': 'Maharashtra', 'postalCode': '411023', 'addressCountry': 'IN'}}
HOME = ('Home', '/'); HUB = ('Free Study Resources', '/free-library.html')
C12 = ('Class 12', '/12th/'); C11 = ('Class 11', '/11th/'); C10 = ('Class 10', '/10th/')

def crumbs(items): return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}
def faq_schema(F): return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in F]}
def faq(F): return '<section class="sec faq"><h2>Questions students ask</h2>' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in F) + '</section>'
def collection(name, desc, url, parts): return {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': name, 'description': desc, 'url': SITE + url, 'publisher': ORG, 'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'url': SITE + u} for i, (n, u) in enumerate(parts)]}}
def switch(items, here, label): return f'<nav class="sw" aria-label="{label}">' + ''.join(f'<a href="{u}"{" aria-current=page" if u == here else ""}>{n}</a>' for n, u in items) + '</nav>'
CLS = [C12, C11, C10]
def band(items, h1, text, sw='', extra='', cls=''):   # one clear step back, the page name, and a quick switch
    b = items[-2]
    return f'<div class="band{cls}"><div class="wrap"><nav class="way" aria-label="Go back"><a class="back" href="{b[1]}">{I["back"]}{"Home" if b[1] == "/" else b[0]}</a></nav><div class="hd"><div><h1>{h1}</h1><p>{text}</p></div>{sw}</div>{extra}</div></div>'
def page(path, title, desc, main, schemas, og, kw='', cur='', js=''):
    ld = ''.join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False).replace('</', '<\\/') for s in schemas)
    at = lambda u: ' aria-current="page"' if u == cur else ''
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">{f'<meta name="keywords" content="{E(kw)}">' if kw else ''}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{SITE}{path}">
<meta name="theme-color" content="#0b0f33"><meta name="color-scheme" content="light dark">
<script>(function(){{var t='light';try{{t=localStorage.getItem('msk-theme')||t}}catch(e){{}}document.documentElement.setAttribute('data-theme',t)}})();</script>
<meta property="og:type" content="website"><meta property="og:site_name" content="MindSkyra Institute"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_IN"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}{og}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/plus-jakarta-sans.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/bodoni-moda.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/free-library/study.css?v=1">
{ld}
</head>
<body>
<header class="top"><div class="wrap">
<a class="lg" href="/"><img src="/assets/logo-mark-160.png" alt="MindSkyra Institute home" width="42" height="42"><span><b>MindSkyra</b><small>Free Study Resources</small></span></a>
<nav class="tn" aria-label="Main"><a href="{HUB[1]}"{at(HUB[1])}>All classes</a>{"".join(f'<a href="{u}"{at(u)}>{n}</a>' for n, u in CLS)}<a href="/tests/">Mock tests</a></nav>
<button class="tb" type="button" onclick="toggleTheme()" aria-label="Switch between day and night mode">{I["moon"]}{I["sun"]}</button>
<a class="lgn" href="{LOGIN}">Login</a>
</div></header>
<main>{main}</main>
<footer><div class="wrap"><div class="fg">
<div><b>MindSkyra Institute</b>Coaching classes in Uttam Nagar, Pune for Class 7 to 12, MHT-CET, JEE and NEET. Online classes for all of Maharashtra and India.<a href="/coaching-classes-uttam-nagar-pune.html">Coaching classes in Uttam Nagar, Pune</a><a href="/best-coaching-institute-maharashtra.html">Choosing a coaching institute in Maharashtra</a></div>
<div><b>Free study resources</b><a href="/12th/">Class 12</a><a href="/11th/">Class 11</a><a href="/10th/">Class 10</a></div>
<div><b>Free mock tests</b><a href="/mhtcet/">MHT-CET</a><a href="/jee-main/">JEE Main</a><a href="/neet/">NEET</a></div>
<div><b>Contact</b><a href="/#contact">Book a free demo</a><a href="https://wa.me/{WA}">WhatsApp us</a><a href="{LOGIN}">Student login</a></div>
</div><p class="fc">© {TODAY[:4]} MindSkyra Institute, Uttam Nagar, Pune</p></div></footer>
<script src="/free-library/study.js?v=1" defer></script>{js}
<script src="/install.js" defer></script>
</body>
</html>
"""
    f = os.path.join(ROOT, path.lstrip('/')) + ('index.html' if path.endswith('/') else ''); os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write(out); print(path)

# ---------- data ----------
def cet(slug):   # MHT-CET chapters of a class, by subject; the question count comes from the class page
    counts = dict(re.findall(r'<a class="lx-ch" href="([^"]+)">(?:(?!</a>).)*?<span class="lx-q">(\d+) PYQs', rd(f'/free-library/{slug}.html')))
    out = {}
    for s in LIB[slug]['subjects']:
        for c in s['chapters']:
            u = f'/free-library/{slug}/{s["slug"]}-{c["slug"]}.html'
            if not os.path.exists(ROOT + u): continue
            part = re.search(r'-(\d)$', s['slug'])
            out.setdefault(s['slug'].split('-')[0], []).append({'t': c['title'], 'slug': c['slug'], 'u': u, 'q': int(counts.get(u, 0)), 'part': part and part[1]})
    return out
CET12, CET11 = cet('hsc-class-12-pcm'), cet('hsc-class-11-pcm')
def plural(n, w): return f'{n} {w}{"" if n == 1 else "s"}'
def pdf(sid, no, sol=False): return f'/12th/mock-tests/pdf/mindskyra-class-12-{sid}-expected-2027-paper-{no}{"-solutions" if sol else ""}.pdf'
def has(p): return os.path.exists(ROOT + p)
MOCKS = {s: [n for n in range(1, 31) if has(pdf(s, n)) and has(pdf(s, n, True))] for s in BOARD}
def subject_card(s, url, text, live=True):
    inner = f'<span class="ic">{I[s]}</span><span><b>{SUB[s]}</b><small>{text}</small></span>'
    return f'<a class="card" href="{url}"{" id=math" if s == "maths" else ""}>{inner}{I["go"]}</a>' if live else f'<div class="card soon">{inner}<em>Coming soon</em></div>'
def grouped(chs, row):   # Maths has two textbooks; the others are one list
    if not chs[0].get('part'): return '<div class="rows">' + ''.join(row(i, c) for i, c in enumerate(chs)) + '</div>'
    return ''.join(f'<h3>Mathematics Part {p}</h3><div class="rows">' + ''.join(row(i, c) for i, c in enumerate([c for c in chs if c['part'] == p])) + '</div>' for p in sorted({c['part'] for c in chs}))

# ---------- Class 12 subject: three sections ----------
def subject12(sid):
    nm, B, url = SUB[sid], BOARD[sid], f'/12th/{sid}/'; M = MOCKS[sid]; items = [HOME, HUB, C12, (nm, url)]
    by = {c['slug']: c for c in CET12[sid]}; chs = []
    for c in B['chapters']: k = by[c['u'].split('/')[-1][:-5]]; chs.append({'t': c['t'], 'b': c['u'], 'n': c['n'], 'u': k['u'], 'q': k['q'], 'part': k['part']})
    def row(i, c): return f'<div class="row"><span class="n">{i+1}</span><b>{E(c["t"])}</b><span class="do"><a class="bt p" href="{c["b"]}" aria-label="{E(c["t"])}: board questions">Board questions</a><a class="bt" href="{c["u"]}" aria-label="{E(c["t"])}: MHT-CET questions">CET questions</a></span></div>'
    marks = 80 if sid == 'maths' else 70
    def paper(n): return f'<div class="row"><span class="n">{n}</span><span><b>Board Mock {n}</b><small>{marks} marks, 3 hours</small></span><span class="do"><a class="bt p" href="{pdf(sid, n)}" target="_blank" rel="noopener" aria-label="Board Mock {n}: question paper PDF">Question paper</a><a class="bt" href="{pdf(sid, n, True)}" target="_blank" rel="noopener" aria-label="Board Mock {n}: solutions PDF">Solutions</a></span></div>'
    tab = lambda i, icon, n, s: f'<a class="tab" role="tab" id="t-{i}" href="#{i}" aria-controls="{i}">{I[icon]}<b>{n}</b><small>{s}</small></a>'
    exp, rep = f'/12th/{sid}/most-expected-questions-2027.html', f'/12th/{sid}/repeated-questions.html'
    book = lambda kind: f'/12th/pdf/mindskyra-class-12-{sid}-{kind}.pdf'
    def big(n, t, x, u, p): return f'<div class="bigc"><span class="no">{n}</span><b>{t}</b><p>{x}</p><span class="do"><a class="bt p" href="{u}">Open questions</a>' + (f'<a class="bt" href="{p}" download>{I["dl"]}Download PDF</a>' if has(p) else '') + '</span></div>'
    title = re.search(r'<title>(.*?)</title>', rd(url + 'index.html'))[1]; desc = re.search(r'name="description" content="(.*?)"', rd(url + 'index.html'))[1]
    title, desc = html.unescape(title), html.unescape(desc)
    others = [(SUB[s].replace('Mathematics', 'Maths'), f'/12th/{s}/') for s in BOARD]
    main = band(items, 'Class 12 ' + nm, 'Important questions with answers, board mock papers and MHT-CET PYQs for the Maharashtra Board.', switch(others, url, 'Class 12 subjects'), cls=' sub') + f"""<div class="wrap">
<div class="tabs" role="tablist" aria-label="{nm}">{tab('chapters', 'ch', 'Chapters', f'{len(chs)} chapters')}{tab('board-mocks', 'mock', 'Board Mocks', f'{len(M)} papers + solutions')}{tab('most-expected', 'exp', 'Most Expected', f'{B["expected"]} questions')}</div>
<section class="sec panel" id="chapters" role="tabpanel" aria-labelledby="t-chapters"><h2>Class 12 {nm} chapters: important questions</h2><p>For each chapter, open board exam questions with answers, or MHT-CET questions with formulas and solutions.</p>{grouped(chs, row)}</section>
<section class="sec panel" id="board-mocks" role="tabpanel" aria-labelledby="t-board-mocks"><h2>{len(M)} {nm} board mock papers</h2><p>Full papers on the HSC pattern. Solve the paper first, then check the solutions.</p>
<h3>Papers 1 to 5: questions from past papers</h3><div class="rows">{"".join(paper(n) for n in M if n < 6)}</div>
<h3>Papers 6 to {M[-1]}: new expected questions for 2027</h3><div class="rows">{"".join(paper(n) for n in M if n > 5)}</div></section>
<section class="sec panel" id="most-expected" role="tabpanel" aria-labelledby="t-most-expected"><h2>Most expected {nm} questions</h2><p>Learn these first. They are chosen from the 2022 to 2026 board papers, and no one can promise what will come in 2027.</p>
<div class="big">{big(B['expected'], 'Most expected for 2027', 'The repeated and high-mark questions, from every chapter, with answers.', exp, book('most-expected-questions-2027'))}{big(B['repeated'], 'Repeated questions', 'Asked in two or more board papers, with the years and answers.', rep, book('repeated-questions'))}</div></section>
</div>"""
    page(url, title, desc, main, [crumbs(items), collection(title, desc, url, [(c['t'], c['b']) for c in chs])], f'/12th/share/{sid}.jpg', cur='/12th/')

# ---------- Class 12 ----------
def class12():
    url = '/12th/'; items = [HOME, HUB, C12]; old = rd('/12th/index.html'); N = sum(b['total'] for b in BOARD.values())
    F = [('Is everything in Class 12 free?', 'Yes. Every chapter, board mock and PDF is free, with no login and no phone number.'),
         ('Which board is this for?', 'HSC Class 12 Science, Maharashtra State Board. Physics, Chemistry and Mathematics are ready. Biology is being prepared.'),
         ('What is inside each subject?', 'Three sections: all chapters with board questions and MHT-CET questions, 10 board mock papers with solutions, and the most expected questions for 2027.'),
         ('Will the expected questions come in the 2027 exam?', 'No one can promise that. They are repeated and high-mark questions from the 2022 to 2026 board papers, so they are a good place to start.')]
    cards = ''.join(subject_card(s, f'/12th/{s}/', f'{len(b["chapters"])} chapters, {len(MOCKS[s])} board mocks, {b["expected"]} most expected questions') for s, b in BOARD.items())
    if 'biology' not in BOARD: cards += subject_card('biology', '', 'Chapters, board mocks and most expected questions', False)
    idx = [[c['t'], c['u'], SUB[s], 'board questions'] for s, b in BOARD.items() for c in b['chapters']] + [[c['t'], c['u'], SUB[s], 'MHT-CET questions'] for s, L in CET12.items() for c in L]
    main = band(items, 'Class 12 Science', 'HSC Maharashtra Board study material for 2027. Choose your subject.', switch(CLS, url, 'Classes')) + f"""<div class="wrap">
<section class="sec"><h2>Subjects</h2><div class="cards">{cards}</div></section>
<div class="find">{I['find']}<input id="lxSearch" type="search" placeholder="Search a Class 12 chapter" autocomplete="off" aria-label="Search Class 12 chapters"><div class="res" id="lxResults" hidden></div></div>
<div id="pdfs"></div>{faq(F)}</div>
{open(os.path.join(HERE, '..', 'board-src', 'reader.html'), encoding='utf-8').read()}<script type="application/json" id="idx">{json.dumps(idx, ensure_ascii=False)}</script>"""
    title = 'Class 12 HSC Study Material 2027: Chapters, Board Mocks | Free'
    desc = f'Free Class 12 Maharashtra Board study material for HSC 2027: {N:,} questions with answers, 30 board mock papers with solutions and most expected questions.'
    page(url, title, desc, main, [crumbs(items), collection(title, desc, url, [(SUB[s], f'/12th/{s}/') for s in BOARD]), faq_schema(F)], '/12th/share/class-12.jpg', cur=url, js='<script src="/free-library/board-hub.js?v=3" defer></script>')

# ---------- Class 11 ----------
OG11 = {'physics': 'physics-motion-in-a-plane', 'chemistry': 'chemistry-structure-of-atom', 'maths': 'maths-1-straight-line'}
def class11():
    url = '/11th/'; items = [HOME, HUB, C11]; q = sum(c['q'] for L in CET11.values() for c in L)
    cards = ''.join(subject_card(s, f'/11th/{s}/', f'{len(L)} chapters, {sum(c["q"] for c in L)} solved questions').replace(' id=math', '') for s, L in CET11.items())
    if 'biology' not in CET11: cards += subject_card('biology', '', 'Chapter-wise questions', False)
    main = band(items, 'Class 11 Science', 'Maharashtra Board study material. Choose your subject.', switch(CLS, url, 'Classes')) + f'<div class="wrap"><section class="sec"><h2>Subjects</h2><div class="cards">{cards}</div></section></div>'
    title = 'Class 11 Science Study Material, Maharashtra Board | Free'; desc = f'Free Class 11 Science study material for Maharashtra Board: Physics, Chemistry and Maths chapters with formulas and {q:,} solved MHT-CET questions. No login.'
    page(url, title, desc, main, [crumbs(items), collection(title, desc, url, [(SUB[s], f'/11th/{s}/') for s in CET11])], '/free-library/og/free-library.jpg', cur=url)
    others = [(SUB[s].replace('Mathematics', 'Maths'), f'/11th/{s}/') for s in CET11]
    for s, L in CET11.items():
        nm, u = SUB[s], f'/11th/{s}/'; it = items + [(nm, u)]
        row = lambda i, c: f'<a class="row" href="{c["u"]}"><span class="n">{i+1}</span><span><b>{E(c["t"])}</b><small>Formulas and {c["q"]} solved questions</small></span>{I["go"]}</a>'
        main = band(it, 'Class 11 ' + nm, 'Formulas and MHT-CET PYQs with solutions for the Maharashtra Board. Choose a chapter.', switch(others, u, 'Class 11 subjects')) + f'<div class="wrap"><section class="sec"><h2>{len(L)} {nm} chapters</h2><p>Each chapter has short concepts, every formula and MHT-CET previous year questions with solutions.</p>{grouped(L, row)}</section></div>'
        title = f'Class 11 {nm.replace("Mathematics", "Maths")} Chapters: Formulas and MHT-CET PYQs | Free'; desc = f'All {len(L)} Class 11 {nm} chapters for Maharashtra Board with concepts, formulas and {sum(c["q"] for c in L)} solved MHT-CET previous year questions. Free, no login.'
        page(u, title, desc, main, [crumbs(it), collection(title, desc, u, [(c['t'], c['u']) for c in L])], f'/free-library/og/hsc-class-11-pcm-{OG11[s]}.jpg', cur=url)

# ---------- Class 10: PDFs come live from the admin panel ----------
def class10():
    url = '/10th/'; items = [HOME, HUB, C10]; rows = {s['slug']: [c['title'] for c in s['chapters']] for s in LIB['ssc-class-10']['subjects']}
    F = [('Is Class 10 material free?', 'Yes. Every PDF is free to read, with no login, no sign-up and no phone number.'),
         ('Which board is this for?', 'SSC Class 10, Maharashtra State Board: Science 1, Science 2, Maths 1 (Algebra), Maths 2 (Geometry), English, Marathi, Hindi and Social Science.'),
         ('How do I read a PDF full screen?', 'Tap a chapter and it opens inside the page. Tap the button at the top right for full screen. Use the arrows to go to the next chapter.')]
    main = band(items, 'Class 10 SSC', 'Notes, practice papers and PYQs for the Maharashtra Board. Choose a subject, then tap to read.', switch(CLS, url, 'Classes')) + f"""<div class="wrap">
<section class="sec"><h2>Subjects</h2><div class="subs" id="tabs" role="group" aria-label="Class 10 subjects"></div></section>
<section class="sec" id="body" aria-live="polite"><div class="rows"><div class="skel"></div><div class="skel"></div><div class="skel"></div></div></section>
<div class="find">{I['find']}<input id="lxSearch" type="search" placeholder="Search a Class 10 chapter" autocomplete="off" aria-label="Search Class 10 chapters"><div class="res" id="lxResults" hidden></div></div>
{faq(F)}</div>
{open(os.path.join(HERE, '..', 'board-src', 'reader.html'), encoding='utf-8').read()}<script type="application/json" id="syll">{json.dumps(rows, ensure_ascii=False)}</script>"""
    title = 'Class 10 SSC Notes PDF, All Subjects, Maharashtra Board | Free'; desc = 'Free SSC Class 10 notes and DPPs for Maharashtra Board: Science 1, Science 2, Algebra, Geometry, English, Marathi, Hindi and Social Science. No login.'
    page(url, title, desc, main, [crumbs(items), faq_schema(F)], '/10th/og.jpg', cur=url, js='<script src="/free-library/class10.js?v=2" defer></script>')

# ---------- first page ----------
def hub():
    url = HUB[1]; items = [HOME, HUB]
    door = lambda n, u, t, s: f'<a class="door" href="{u}"><span class="no" aria-hidden="true">{n}</span><b>{t}</b><small>{s}</small>{I["go"]}</a>'
    doors = '<nav class="doors" aria-label="Choose your class">' + door(12, '/12th/', 'Class 12', 'Chapters, board mocks and most expected questions.') + door(11, '/11th/', 'Class 11', 'Physics, Chemistry, Maths. Every chapter with solved questions.') + door(10, '/10th/', 'Class 10', 'Science 1 and 2, Maths, languages, Social Science. Notes and DPPs.') + '</nav>'
    tests = ''.join(f'<a class="card" href="{u}"><span class="ic">{I[i]}</span><span><b>{n}</b><small>{s}</small></span>{I["go"]}</a>' for u, i, n, s in [('/mhtcet/', 'test', 'MHT-CET', 'Full PCM papers, 200 marks'), ('/jee-main/', 'physics', 'JEE Main', 'Mock and PYQ papers, 300 marks'), ('/neet/', 'biology', 'NEET', 'PYQ paper, 720 marks')])
    idx = [[c['t'], c['u'], f'Class 12 {SUB[s]}, board questions'] for s, b in BOARD.items() for c in b['chapters']] + [[c['t'], c['u'], f'Class 12 {SUB[s]}, MHT-CET questions'] for s, L in CET12.items() for c in L] + [[c['t'], c['u'], f'Class 11 {SUB[s]}'] for s, L in CET11.items() for c in L]
    F = [('Is everything here really free?', 'Yes. Every chapter, paper, PDF and test is free, with no login and no phone number.'),
         ('Which classes are covered?', 'Class 12 and Class 11 Science, and Class 10 (SSC), for the Maharashtra State Board. Biology for Class 11 and 12 is being prepared.'),
         ('Are these real MHT-CET previous year questions?', 'MHT-CET is an online exam and official papers are not published. Our questions are rebuilt from student-reported papers of each session, tagged with the exam date and shift, and solved step by step by our teachers.'),
         ('Where is MindSkyra Institute?', 'Uttam Nagar, Pune, near NDA Road. We teach Class 7 to 12 in the classroom and online. Book a free demo from our home page or on WhatsApp +91 70586 23898.')]
    main = band(items, 'Free Study Resources', 'Choose your class to begin.', extra=doors, cls=' home') + f"""<div class="wrap">
<div class="find">{I['find']}<input id="lxSearch" type="search" placeholder="Or search any chapter" autocomplete="off" aria-label="Search all chapters"><div class="res" id="lxResults" hidden></div></div>
<section class="sec"><h2>Entrance exam tests</h2><p>Full online tests with a timer, score and solutions.</p><div class="cards c3">{tests}</div></section>
{faq(F)}</div><script type="application/json" id="findIdx">{json.dumps(idx, ensure_ascii=False)}</script>"""
    title = 'Free Study Resources for Class 12, 11 and 10 | MindSkyra'; desc = 'Free study material for Maharashtra Board Class 12, 11 and 10: chapters with answers, board mock papers, most expected questions, notes and MHT-CET PYQs.'
    page(url, title, desc, main, [crumbs(items), collection(title, desc, url, CLS), faq_schema(F)], '/free-library/og/free-library.jpg', kw='maharashtra board study material free, class 12 hsc important questions, class 11 science notes, ssc class 10 notes pdf, mht cet pyq chapter wise', cur=url)

def sitemap():
    f = os.path.join(ROOT, 'sitemap.xml'); x = open(f, encoding='utf-8').read(); new = ['/11th/'] + [f'/11th/{s}/' for s in CET11]
    x = re.sub(r'  <url><loc>[^<]*/11th/[^\n]*\n', '', x)
    x = x.replace('</urlset>', ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>0.9</priority></url>\n' for u in new) + '</urlset>'); open(f, 'w', encoding='utf-8').write(x)

def relink():   # chapter pages lead back to the new class and subject pages
    import glob
    n = 0
    for f in glob.glob(ROOT + '/free-library/**/*.html', recursive=True) + glob.glob(ROOT + '/12th/**/*.html', recursive=True) + [ROOT + p for p in ('/mhtcet/index.html', '/tests/index.html')]:
        x = y = open(f, encoding='utf-8').read(); rel = f[len(ROOT):]
        m = re.match(r'/free-library/hsc-class-(1[12])-pcm/(physics|chemistry|maths)', rel)
        if m:   # breadcrumb and "All chapters" button open the subject; the top menu opens the class
            c, sub = m[1], m[2]; old = f'/free-library/hsc-class-{c}-pcm.html'
            y = y.replace(f'<a href="{old}">HSC Class {c} Science (PCM)</a>', f'<a href="/{c}th/{sub}/">Class {c} {SUB[sub]}</a>').replace(f'<a href="{old}"><small>', f'<a href="/{c}th/{sub}/"><small>')
            y = y.replace(f'"name": "HSC Class {c} Science (PCM)", "item": "{SITE}{old}"', f'"name": "Class {c} {SUB[sub]}", "item": "{SITE}/{c}th/{sub}/"')
        if rel.startswith('/12th/'):
            y = y.replace('Class 12 Board Hacks</a>', 'Class 12</a>').replace('Class 12 Board Hacks</small>', 'Class 12</small>').replace('Class 12 Board Hacks</b></a>', 'Class 12</b></a>').replace('"name": "Class 12 Board Hacks"', '"name": "Class 12"').replace('Practice papers</a>', 'Board mocks</a>').replace('</svg>Practice</a>', '</svg>Mocks</a>')
        y = re.sub(r'href="/free-library/hsc-class-(1[12])-pcm\.html"', r'href="/\1th/"', y).replace('href="/free-library/ssc-class-10.html"', 'href="/10th/"').replace('>Free Library</a>', '>Free Study Resources</a>')
        y = y.replace('<a class="tn-c" href="/12th/">Board Hacks</a>', '').replace('<a href="/12th/">Class 12 Board Hacks</a><a href="/12th/">', '<a href="/12th/">')
        if y != x: open(f, 'w', encoding='utf-8').write(y); n += 1
    print('links updated in', n, 'pages')

if __name__ == '__main__':
    for s in BOARD: subject12(s)
    class12(); class11(); class10(); hub(); sitemap(); relink()
    import sys; sys.path.insert(0, os.path.join(ROOT, 'library-src')); import seo_local; seo_local.main()   # address and class section on every page
