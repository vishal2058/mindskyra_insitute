#!/usr/bin/env python3
"""
Board question bank — static page generator
  library-src/board-src/<subject>/<NN>.txt  ->  /12th/<subject>/<chapter>.html  and  /12th/<subject>/index.html

One question:   @<type> <marks>|<exam codes>|<question>      type 1 = one mark, 2 = short answer, 3 = derivation / long, 4 = numerical
Then the answer, one paragraph per line. "- " = list item, $..$ and $$..$$ = maths, **..** = bold, [[name]] = diagram from figures.py
Exam codes: F26 = February 2026, J25 = the June / July 2025 supplementary paper, M22 = March 2022. Leave empty for an extra practice question.

Run:  python3 library-src/board-src/build_board.py     then  python3 library-src/build.py  is NOT needed (sitemap.xml is updated here too)
"""
import datetime, html, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, HERE)
from figures import F as FIG, CALL
SITE = 'https://www.mindskyra.com'; E = html.escape; TODAY = datetime.date.today().isoformat()
EXAM = {'F26': 'Feb 2026', 'J25': 'Jun 2025', 'F25': 'Feb 2025', 'J24': 'Jul 2024', 'F24': 'Feb 2024', 'J23': 'Jul 2023', 'F23': 'Feb 2023', 'M22': 'Mar 2022'}
ORDER = list(EXAM)
KIND = {'1': ('mcq', '1-mark questions', 'MCQs and very short answers, with the reason.'),
        '2': ('short', 'Definitions and short answers', 'Write these in points, exactly as asked.'),
        '3': ('long', 'Derivations and long answers', 'Learn the steps in order. Each step carries marks.'),
        '4': ('num', 'Numericals', 'Formula, substitution, answer with unit.')}
SUBJECTS = {'physics': {'name': 'Physics', 'chapters': [
    # title, slug, marks, marks with option
    ('Rotational Dynamics', 'rotational-dynamics', 5, 7), ('Mechanical Properties of Fluids', 'mechanical-properties-of-fluids', 5, 7),
    ('Kinetic Theory of Gases and Radiation', 'kinetic-theory-of-gases-and-radiation', 5, 7), ('Thermodynamics', 'thermodynamics', 5, 7),
    ('Oscillations', 'oscillations', 4, 5), ('Superposition of Waves', 'superposition-of-waves', 4, 6), ('Wave Optics', 'wave-optics', 5, 7),
    ('Electrostatics', 'electrostatics', 4, 6), ('Current Electricity', 'current-electricity', 4, 6),
    ('Magnetic Fields due to Electric Current', 'magnetic-fields-due-to-electric-current', 4, 6), ('Magnetic Materials', 'magnetic-materials', 4, 5),
    ('Electromagnetic Induction', 'electromagnetic-induction', 5, 7), ('AC Circuits', 'ac-circuits', 4, 6),
    ('Dual Nature of Radiation and Matter', 'dual-nature-of-radiation-and-matter', 4, 5), ('Structure of Atoms and Nuclei', 'structure-of-atoms-and-nuclei', 4, 6),
    ('Semiconductor Devices', 'semiconductor-devices', 4, 5)],
    'exam': EXAM, 'papers': 'March 2022, February and July 2023, February and July 2024, February and June 2025 and February 2026', 'long': 'derivations and long answers', 'longbtn': 'Derivations', 'extra': '',
    'src': 'Marks are the 2026 chapter weightage reported by <a href="https://www.collegedekho.com/amp/news/maharashtra-hsc-physics-chapter-wise-weightage-2026-75177" rel="nofollow noopener">CollegeDekho</a>.', 'has': 'derivations, diagrams and solved numericals', 'seo': 'derivations'},
  'chemistry': {'name': 'Chemistry', 'chapters': [(t, u, 0, 0) for t, u in (
    ('Solid State', 'solid-state'), ('Solutions', 'solutions'), ('Ionic Equilibria', 'ionic-equilibria'), ('Chemical Thermodynamics', 'chemical-thermodynamics'),
    ('Electrochemistry', 'electrochemistry'), ('Chemical Kinetics', 'chemical-kinetics'), ('Elements of Groups 16, 17 and 18', 'elements-of-groups-16-17-and-18'),
    ('Transition and Inner Transition Elements', 'transition-and-inner-transition-elements'), ('Coordination Compounds', 'coordination-compounds'), ('Halogen Derivatives', 'halogen-derivatives'),
    ('Alcohols, Phenols and Ethers', 'alcohols-phenols-and-ethers'), ('Aldehydes, Ketones and Carboxylic Acids', 'aldehydes-ketones-and-carboxylic-acids'), ('Amines', 'amines'),
    ('Biomolecules', 'biomolecules'), ('Introduction to Polymer Chemistry', 'introduction-to-polymer-chemistry'), ('Green Chemistry and Nanochemistry', 'green-chemistry-and-nanochemistry'))],
    'exam': {**EXAM, 'J25': 'Jul 2025', 'F23': 'Mar 2023'}, 'papers': 'March 2022, March and July 2023, February and July 2024, February and July 2025 and February 2026', 'long': 'derivations, mechanisms and long answers', 'longbtn': 'Long answers',
    'extra': 'Question 31 of the July 2024 paper, and a few 1-mark questions that were printed only as pictures, were not available to us. ',
    'src': '', 'has': 'reactions, mechanisms, structures and solved numericals', 'seo': 'reactions, mechanisms'},
  'maths': {'name': 'Maths', 'chapters': [(t, u, 0, 0) for t, u in (
    ('Mathematical Logic', 'mathematical-logic'), ('Matrices', 'matrices'), ('Trigonometric Functions', 'trigonometric-functions'), ('Pair of Straight Lines', 'pair-of-straight-lines'),
    ('Vectors', 'vectors'), ('Line and Plane', 'line-and-plane'), ('Linear Programming', 'linear-programming'), ('Differentiation', 'differentiation'), ('Applications of Derivatives', 'applications-of-derivatives'),
    ('Indefinite Integration', 'indefinite-integration'), ('Definite Integration', 'definite-integration'), ('Application of Definite Integration', 'application-of-definite-integration'),
    ('Differential Equations', 'differential-equations'), ('Probability Distributions', 'probability-distributions'), ('Binomial Distribution', 'binomial-distribution'))],
    'exam': {**EXAM, 'J25': 'Jul 2025', 'F24': 'Mar 2024', 'F23': 'Mar 2023'}, 'papers': 'March 2022, March and July 2023, March and July 2024, February and July 2025 and February 2026', 'long': 'proofs', 'longbtn': 'Proofs',
    'extra': 'Five switching circuit questions that were printed as pictures, and one multiple choice question of July 2023, were not available to us. ', 'one': '1-mark and MCQ', 'num': 'long problems', 'numbtn': 'Problems',
    'kind': {'1': ('mcq', 'MCQs and 1-mark questions', 'Multiple choice questions carry 2 marks each in the Maths paper.'), '2': ('short', '2-mark questions', 'Section B. Two or three clear steps are enough.'),
             '3': ('long', 'Proofs and “show that” questions', 'Learn the steps in order. Each step carries marks.'), '4': ('num', '3 and 4-mark problems', 'Sections C and D. Write the formula, the working and the final answer.')},
    'src': 'Chapters 1 to 7 are Part 1 and chapters 8 to 15 are Part 2.', 'has': 'proofs, graphs and step-by-step solutions', 'seo': 'proofs'}}
CHEV = '<svg class="bq-v" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'

def parse(path):
    qs = []
    for ln in open(path, encoding='utf-8').read().split('\n'):
        if ln.startswith('@'):
            head, codes, q = ln[1:].split('|', 2); k, m = head.split()
            codes = [c for c in codes.split(',') if c]; assert k in KIND and all(c in EXAM for c in codes), ln
            qs.append({'k': k, 'm': int(m), 'y': sorted(codes, key=ORDER.index), 'q': q.strip(), 'a': []})
        elif ln.strip(): qs[-1]['a'].append(ln.strip())
    order = sorted(range(len(qs)), key=lambda i: (qs[i]['k'], i)); return [qs[i] for i in order]
EQ = lambda t: re.sub(r'(?<!\$)(\$(?!\$)(?:[^$]*(?:->|<=>)[^$]*|\\ce\{[^$]{34,})\$)(?!\$)', r'<span class="eq">\1</span>', t)   # long equations scroll sideways on phones
PU = lambda t: re.sub(r'\$\$.*?\$\$|\$([^$]+)\$([.,;:?]?)', lambda m: f'${m[1]}\\text{{{m[2]}}}$' if m[1] and m[2] and '\\ce' not in m[1] else m[0], t)   # keep a full stop with its formula
def esc_q(t): return EQ(_esc_q(PU(t)))
def _esc_q(t): return ''.join(p if i % 2 else E(p, quote=False) for i, p in enumerate(re.split(r'(\$[^$]+\$)', t)))
def body(lines):
    out, li = [], []
    def flush():
        if li: out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul>'); li.clear()
    for l in lines:
        if not l.startswith('[['): l = PU(l)
        l = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', l)
        if l.startswith('- '): li.append(EQ(l[2:])); continue
        flush()
        if m := re.fullmatch(r'\[\[(\w+)\]\]', l): out.append(FIG[m[1]])
        elif m := re.fullmatch(r'\[\[(\w+):(.+)\]\]', l): out.append(CALL[m[1]](m[2]))
        elif l.startswith('<table'): out.append(f'<div class="bq-tw">{l}</div>')
        elif l.startswith('$$') and l.endswith('$$') and l.count('$$') == 2: out.append(l)
        else: out.append(f'<p>{EQ(l)}</p>')
    flush(); return '\n'.join(out)
def katex(strings):
    r = subprocess.run(['node', os.path.join(SRC, 'katex-render.js')], input=json.dumps(strings), capture_output=True, text=True, cwd=SRC)
    if r.returncode: sys.exit(r.stderr[-1500:])
    return json.loads(r.stdout)
def plain(q):   # readable text for link lists and structured data
    t = re.sub(r'\\d?frac\{([^{}]+)\}\{([^{}]+)\}', r'\1/\2', q.replace('$', ''))
    for a, b in {r'\theta': 'θ', r'\omega': 'ω', r'\pi': 'π', r'\sin': 'sin ', r'\phi': 'φ', '^2': '²', r'\ ': ' '}.items(): t = t.replace(a, b)
    return re.sub(r'\s+', ' ', re.sub(r'[{}\\_]', '', t))

old = open(os.path.join(ROOT, '12th', 'index.html'), encoding='utf-8').read()
THEME_BTN = re.search(r'<button class="theme-t".*?</button>', old, re.S)[0]
def page(title, desc, url, main, schemas, js=''):
    ld = ''.join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schemas)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#090c38"><meta name="color-scheme" content="light dark">
<script>(function(){{try{{var t=localStorage.getItem('msk-theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}}})();</script>
<meta property="og:type" content="article"><meta property="og:site_name" content="MindSkyra Institute"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/og-cover.jpg"><meta property="og:locale" content="en_IN"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/free-library/library.css?v=20261208"><link rel="stylesheet" href="/free-library/katex/katex.min.css"><link rel="stylesheet" href="/free-library/board.css?v=4">
{ld}
</head>
<body class="lx bq">
<header class="top"><div class="wrap">
  <a class="lg" href="/"><img src="/assets/logo-mark-160.png" alt="MindSkyra Institute logo" width="44" height="44"><span><b>MindSkyra</b><small>12TH BOARD HACK</small></span></a>
  <nav class="tn"><a href="/">Home</a><a class="tn-c" href="/12th/">Class 12</a><a class="tn-c" href="/12th/physics/">Physics</a><a class="tn-c" href="/12th/chemistry/">Chemistry</a><a class="tn-c" href="/12th/maths/">Maths</a><a class="tn-c" href="/12th/mock-tests/">Mock papers</a>{THEME_BTN}<a class="cta" href="/login.html?role=student">Student Login</a></nav>
</div></header>
{main}
<footer><div class="wrap fgrid2">
<div><b class="fh">MindSkyra Institute</b><p>Coaching classes for Class 7–12 (SSC, CBSE, HSC Science) with MHT-CET, JEE &amp; NEET preparation — Uttam Nagar, Pune, and online across India.</p></div>
<div><b class="fh">Board Hacks</b><a href="/12th/">Class 12 Board Hacks</a><a href="/12th/physics/">Class 12 Physics board questions</a><a href="/12th/chemistry/">Class 12 Chemistry board questions</a><a href="/12th/maths/">Class 12 Maths board questions</a><a href="/12th/mock-tests/">Expected papers 2027 (PDF)</a><a href="/10th/">Class 10 Board Hacks</a></div>
<div><b class="fh">Free mock tests</b><a href="/mhtcet/">MHT-CET Mock Tests</a><a href="/jee-main/">JEE Main Mock Tests</a><a href="/neet/">NEET Mock Test</a></div>
<div><b class="fh">Contact</b><a href="/#contact">Book a free demo</a><a href="https://wa.me/917058623898">WhatsApp us</a></div>
</div><div class="wrap fcopy">© 2026 MindSkyra Institute, Uttam Nagar, Pune</div></footer>
<script>function toggleTheme(){{var d=document.documentElement,t=d.getAttribute('data-theme')==='dark'?'light':'dark';d.setAttribute('data-theme',t);try{{localStorage.setItem('msk-theme',t)}}catch(e){{}}}}{js}</script>
<script src="/install.js" defer></script>
</body>
</html>
'''
JS = '''
(function(){var qs=[].slice.call(document.querySelectorAll('.bq-q')),all=document.querySelector('.bq-all'),bs=[].slice.call(document.querySelectorAll('.bq-bar [data-f]'));
function lab(){all.textContent=qs.every(function(q){return q.open||q.classList.contains('bq-none')})?'Hide all answers':'Show all answers'}
all.onclick=function(){var o=all.textContent.indexOf('Show')===0;qs.forEach(function(q){if(!q.classList.contains('bq-none'))q.open=o});setTimeout(lab,30)};
function filt(f){bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.f===f)});qs.forEach(function(q){q.classList.toggle('bq-none',!(f==='all'||q.dataset.k===f||(f==='rep'&&+q.dataset.n>1)))});
document.querySelectorAll('.bq-sec').forEach(function(s){s.classList.toggle('bq-none',!s.querySelector('.bq-q:not(.bq-none)'))});lab()}
bs.forEach(function(b){b.onclick=function(){filt(b.dataset.f)}});
function go(){var q=location.hash.length>1&&document.getElementById(location.hash.slice(1));if(q&&q.classList.contains('bq-q')){if(q.classList.contains('bq-none'))filt('all');q.open=true;q.scrollIntoView()}}
qs.forEach(function(q){q.addEventListener('toggle',lab)});
addEventListener('hashchange',go);document.querySelectorAll('.bq-top a').forEach(function(a){a.addEventListener('click',function(){setTimeout(go,0)})});go();
addEventListener('beforeprint',function(){qs.forEach(function(q){q.open=true})})})();'''
ORG = {'@type': 'EducationalOrganization', 'name': 'MindSkyra Institute', 'url': SITE + '/'}
def crumbs(items): return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}
def crumb_html(items): return '<nav class="crumbs" aria-label="Breadcrumb">' + ' › '.join(f'<a href="{u}">{n}</a>' for n, u in items[:-1]) + f' › {items[-1][0]}</nav>'
def years(y): return ', '.join(X[c] for c in y)
NOTE_T = ('<p class="bq-note">Year tags are for the Maharashtra Board HSC papers of %s. %s'
        'Questions are reworded for clarity, so the printed paper may read slightly differently. All answers are written by MindSkyra. “Practice” questions are from the syllabus but were not in those papers. '
        '“Most expected” is based on how often a question was repeated. It is a guide for revision, not a guarantee. Found a mistake? <a href="https://wa.me/917058623898">Tell us on WhatsApp</a>.</p>')

urls = []; summary = {}
for sid, S in SUBJECTS.items():
    K = S.get('kind', KIND); NUM = S.get('num', 'numericals'); X = S['exam']; NOTE = NOTE_T % (S['papers'], S['extra'])
    out = os.path.join(ROOT, '12th', sid); os.makedirs(out, exist_ok=True); chs = []
    for i, (title, slug, mk, mko) in enumerate(S['chapters']):
        qs = parse(os.path.join(HERE, sid, f'{i+1:02d}.txt'))
        flat = [esc_q(q['q']) for q in qs] + [body(q['a']) for q in qs]
        r = katex(flat); 
        for j, q in enumerate(qs): q.update(id=f'q{j+1}', qh=r[j], ah=r[len(qs) + j], no=j + 1)
        chs.append((title, slug, mk, mko, qs))
    for i, (title, slug, mk, mko, qs) in enumerate(chs):
        url = f'/12th/{sid}/{slug}.html'; cnt = {k: sum(q['k'] == k for q in qs) for k in KIND}; asked = sum(bool(q['y']) for q in qs)
        items = [('Home', '/'), ('Class 12', '/12th/'), (S['name'], f'/12th/{sid}/'), (title, url)]
        rep = sorted([q for q in qs if len(q['y']) > 1 and q['k'] != '1'], key=lambda q: (-len(q['y']), -q['m'], q['no']))
        if len(rep) < 4: rep += [q for q in sorted(qs, key=lambda q: (-q['m'], q['no'])) if q not in rep and q['k'] in ('3' if K is KIND else '34') and q['y']][:4 - len(rep)]
        rep = rep[:7]
        top = ('<section class="bq-top"><h2>Most expected in this chapter</h2><p>Repeated questions first. Prepare these before anything else.</p><ol>' +
               ''.join(f'<li><a href="#{q["id"]}">{q["qh"]}</a> <small>{len(q["y"])}× · {q["m"]} marks</small></li>' for q in rep) + '</ol></section>')
        secs = ''
        for k, (kid, kn, kd) in K.items():
            group = [q for q in qs if q['k'] == k]
            if not group: continue
            if k == '3' and K is KIND: kn = S['long'][0].upper() + S['long'][1:]
            secs += f'<section class="bq-sec" id="{kid}"><h2>{kn}</h2><p>{kd}</p>'
            for q in group:
                n = len(q['y']); meta = f'<span>{q["m"]} mark{"s" if q["m"] > 1 else ""}</span>' + (f'<span class="y">{years(q["y"])}</span>' if n else '<span>Practice</span>') + (f'<span class="r">Asked {n} times</span>' if n > 1 else '')
                secs += f'<details class="bq-q" id="{q["id"]}" data-k="{kid}" data-n="{n}"><summary><span class="bq-n">{q["no"]}</span><div><h3>{q["qh"]}</h3><div class="bq-m">{meta}</div></div>{CHEV}</summary><div class="bq-a">{q["ah"]}</div></details>\n'
            secs += '</section>'
        nav = '<nav class="bq-next" aria-label="Chapters">' + (f'<a href="/12th/{sid}/{chs[i-1][1]}.html"><small>Previous chapter</small><b>{chs[i-1][0]}</b></a>' if i else f'<a href="/12th/{sid}/"><small>Back to</small><b>All {S["name"]} chapters</b></a>') + \
              (f'<a href="/12th/{sid}/{chs[i+1][1]}.html"><small>Next chapter</small><b>{chs[i+1][0]}</b></a>' if i + 1 < len(chs) else f'<a href="/12th/{sid}/"><small>Back to</small><b>All {S["name"]} chapters</b></a>') + '</nav>'
        cet = f'/free-library/hsc-class-12-pcm/{sid + ("-1" if i < 7 else "-2") if sid == "maths" else sid}-{slug}.html'
        more = f'<p class="bq-more">Preparing for MHT-CET too? <a href="{cet}">Practise {title} MHT-CET questions with formulas</a>.</p>' if os.path.exists(ROOT + cet) else ''
        fb = lambda f, n: f'<button type="button" data-f="{f}" aria-pressed="{"true" if f == "all" else "false"}">{n}</button>'
        main = f'''<main><section class="bq-hero"><div class="wrap">{crumb_html(items)}
<h1>{title}: Class 12 {S["name"]} board questions with answers</h1>
<p>Chapter {i+1} of the Maharashtra Board HSC {S["name"]} syllabus. Questions asked from this chapter in the 8 board papers from March 2022 to February 2026, with {S["has"]}.</p>
<ul class="bq-facts"><li><b>{len(qs)}</b>questions</li><li><b>{asked}</b>from board papers</li>{f"<li><b>{cnt[chr(51)]}</b>{S[chr(108)+chr(111)+chr(110)+chr(103)] if cnt[chr(51)] > 1 or K is KIND else S[chr(108)+chr(111)+chr(110)+chr(103)][:-1]}</li>" if cnt["3"] or K is KIND else ""}{f"<li><b>{cnt[chr(52)]}</b>{NUM if cnt[chr(52)] > 1 else NUM[:-1]}</li>" if cnt["4"] else ""}</ul></div></section>
<div class="wrap">{top}</div>
<div class="bq-bar"><div class="wrap" role="group" aria-label="Filter questions">{fb("all","All")}{fb("rep","Repeated")}{fb("mcq",S.get("one","1 mark"))}{fb("short","Short")}{fb("long",S["longbtn"])}{fb("num",S.get("numbtn","Numericals")) if cnt["4"] else ""}<button type="button" class="bq-all">Show all answers</button></div></div>
<div class="wrap">{secs}{nav}{more}{NOTE}</div></main>'''
        t = f'{title} Class 12 {S["name"]}: Board PYQs with Answers | Maharashtra HSC'
        d = f'{title} Class 12 Maharashtra Board: {asked} HSC board questions (2022–2026) with answers, ' + (f'{S["seo"]} and {cnt["4"]} solved {NUM}. Free, no login.' if cnt['4'] else f'{S["seo"]} and structures explained. Free, no login.')
        sch = [crumbs(items), {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': f'{title} – Class 12 {S["name"]} board questions with answers', 'description': d, 'url': SITE + url, 'inLanguage': 'en-IN', 'educationalLevel': 'Class 12', 'learningResourceType': 'Question bank with solutions',
               'teaches': title, 'isAccessibleForFree': True, 'dateModified': TODAY, 'publisher': ORG, 'isPartOf': {'@type': 'CollectionPage', 'name': f'Class 12 {S["name"]} board questions', 'url': f'{SITE}/12th/{sid}/'}}]
        open(ROOT + url, 'w', encoding='utf-8').write(page(t, d, SITE + url, main, sch, JS)); urls.append(url)
    # subject page
    PAT = '<p>The theory paper is 80 marks in 3 hours.</p><div class="bq-tw"><table class="bq-pat"><thead><tr><th>Section</th><th>Questions</th><th>Marks</th></tr></thead><tbody><tr><td>A</td><td>8 MCQs of 2 marks each and 4 very short answers of 1 mark each</td><td>20</td></tr><tr><td>B</td><td>Any 8 of 12, 2 marks each</td><td>16</td></tr><tr><td>C</td><td>Any 8 of 12, 3 marks each</td><td>24</td></tr><tr><td>D</td><td>Any 5 of 8, 4 marks each</td><td>20</td></tr></tbody></table></div>' if sid == 'maths' else '<p>The theory paper is 70 marks in 3 hours.</p><div class="bq-tw"><table class="bq-pat"><thead><tr><th>Section</th><th>Questions</th><th>Marks</th></tr></thead><tbody><tr><td>A</td><td>10 MCQs and 8 very short answers, 1 mark each</td><td>18</td></tr><tr><td>B</td><td>Any 8 of 12, 2 marks each</td><td>16</td></tr><tr><td>C</td><td>Any 8 of 12, 3 marks each</td><td>24</td></tr><tr><td>D</td><td>Any 3 of 5, 4 marks each</td><td>12</td></tr></tbody></table></div>'
    url = f'/12th/{sid}/'; items = [('Home', '/'), ('Class 12', '/12th/'), (S['name'], url)]
    N = sum(len(c[4]) for c in chs); A = sum(bool(q['y']) for c in chs for q in c[4]); D = sum(q['k'] == '3' for c in chs for q in c[4]); M = sum(q['k'] == '4' for c in chs for q in c[4])
    best = sorted(((q, c) for c in chs for q in c[4] if q['k'] in '23' and len(q['y']) > 1), key=lambda x: (-len(x[0]['y']), -x[0]['m']))[:15]
    pf = lambda c: (lambda n: f' · {n} ' + (S['long'] if n > 1 or K is KIND else S['long'][:-1]) if n or K is KIND else '')(sum(q['k'] == '3' for q in c[4]))
    nn = lambda c: (lambda n: f' · {n} ' + (NUM if n > 1 else NUM[:-1]) if n else '')(sum(q['k'] == '4' for q in c[4]))
    lst = ''.join(f'<li><a href="/12th/{sid}/{c[1]}.html"><i>{j+1}</i><span><b>{c[0]}</b><small>{len(c[4])} questions {pf(c)}{nn(c)}</small></span>{f"<em>{c[2]} marks ({c[3]} with option)</em>" if c[2] else ""}</a></li>' for j, c in enumerate(chs))
    main = f'''<main><section class="bq-hero"><div class="wrap">{crumb_html(items)}
<h1>Class 12 {S["name"]} board questions with answers, chapter by chapter</h1>
<p>All {len(chs)} chapters of the Maharashtra Board HSC {S["name"]} syllabus. Each chapter has the questions asked in the 8 board papers from March 2022 to February 2026, with {S["has"]}.</p>
<ul class="bq-facts"><li><b>{N}</b>questions with answers</li><li><b>{A}</b>from board papers</li><li><b>{D}</b>{S["long"]}</li><li><b>{M}</b>{NUM}</li></ul></div></section>
<div class="wrap"><section class="bq-sec"><h2>Choose a chapter</h2><p>Chapters are in textbook order. {S["src"]}</p><ol class="bq-chs">{lst}</ol></section>
<section class="bq-top" style="margin-top:34px"><h2>Most repeated questions in {S["name"]}</h2><p>Short and long answers asked in more than one of the 8 papers.</p><ol>{"".join(f'<li><a href="/12th/{sid}/{c[1]}.html#{q["id"]}">{q["qh"]}</a> <small>{len(q["y"])}× · {c[0]}</small></li>' for q, c in best)}</ol></section>
<section class="bq-sec"><h2>Expected papers for 2027</h2><p>When the chapters are done, sit for a full paper. There are <a href="/12th/mock-tests/#{sid}">5 expected {S["name"]} papers with solutions</a> to download in PDF.</p></section>
<section class="bq-sec"><h2>Paper pattern</h2>{PAT}</section>{NOTE}</div></main>'''
    t = f'Class 12 {S["name"]} Board PYQs with Answers, Chapter-wise | Maharashtra HSC 2027'
    d = f'Maharashtra HSC Class 12 {S["name"]}: {A} board questions from 2022–2026 papers, chapter-wise, with {S["seo"]} and {M} solved {NUM}. Free, no login.'
    sch = [crumbs(items), {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': t, 'description': d, 'url': SITE + url, 'publisher': ORG, 'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': j + 1, 'name': c[0], 'url': f'{SITE}/12th/{sid}/{c[1]}.html'} for j, c in enumerate(chs)]}}]
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page(t, d, SITE + url, main, sch)); urls.append(url)
    summary[sid] = {'total': N, 'asked': A, 'deriv': D, 'num': M, 'chapters': [{'t': c[0], 'u': f'/12th/{sid}/{c[1]}.html', 'n': len(c[4])} for c in chs]}
    print(sid, N, 'questions,', A, 'from papers,', D, 'long,', M, 'numericals')
json.dump(summary, open(os.path.join(HERE, 'summary.json'), 'w'), indent=1)
sm = os.path.join(ROOT, 'sitemap.xml'); x = open(sm, encoding='utf-8').read()
x = re.sub(r'  <url><loc>[^<]*/12th/[a-z]+/[^\n]*\n', '', x)
x = x.replace('</urlset>', ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{"0.9" if u.endswith("/") else "0.85"}</priority></url>\n' for u in urls) + '</urlset>')
open(sm, 'w', encoding='utf-8').write(x)
