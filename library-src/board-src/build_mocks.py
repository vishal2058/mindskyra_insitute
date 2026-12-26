#!/usr/bin/env python3
"""
Expected 2027 board papers — PDF generator
  5 papers + 5 solution sets for each of Physics, Chemistry and Mathematics -> /12th/mock-tests/pdf/*.pdf  and the page /12th/mock-tests/

Physics / Chemistry: questions are picked from board-src/<subject>/*.txt (most repeated first, balanced by chapter weightage), MCQs from the site's reviewed bank.
Mathematics: mocks/maths-1.txt … maths-5.txt, with MCQs from the reviewed bank.
Run:  python3 library-src/board-src/build_mocks.py      (needs: pip install playwright, and Google Chrome)
"""
import glob, json, os, re, sys
import build_board as bb
from build_board import E, ROOT, SITE, SRC, HERE, esc_q, body, katex, EXAM
OUT = os.path.join(ROOT, '12th', 'mock-tests'); PDF = os.path.join(OUT, 'pdf'); os.makedirs(PDF, exist_ok=True)
CHEM_EXAM = bb.SUBJECTS['chemistry']['exam']; MATH_EXAM = {'F26': 'Feb 2026', 'J25': 'Jul 2025', 'F25': 'Feb 2025', 'J24': 'Jul 2024', 'F24': 'Mar 2024', 'J23': 'Jul 2023', 'F23': 'Mar 2023', 'M22': 'Mar 2022'}
MATHS = ['Mathematical Logic', 'Matrices', 'Trigonometric Functions', 'Pair of Straight Lines', 'Vectors', 'Line and Plane', 'Linear Programming', 'Differentiation', 'Applications of Derivatives', 'Indefinite Integration', 'Definite Integration', 'Application of Definite Integration', 'Differential Equations', 'Probability Distributions', 'Binomial Distribution']
WEIGHT = {'physics': [c[3] for c in bb.SUBJECTS['physics']['chapters']], 'chemistry': [6, 7, 6, 8, 7, 6, 8, 8, 7, 7, 6, 8, 5, 5, 4, 4]}
SETS = 5
STOP = set('which following what state define explain derive find show that with from write between expression evaluate frac dfrac left right displaystyle vector equation text distinguish draw neat labelled obtain prove'.split())

def W_(s): return {w for w in re.sub(r'[^a-z0-9 ]', ' ', re.sub(r'<[^>]+>', ' ', s).lower()).split() if len(w) > 3 and w not in STOP}
def near(a, b):
    x, y = W_(a), W_(b); return min(len(x), len(y)) > 2 and len(x & y)/min(len(x), len(y)) >= .66

def walk(o, out):
    if isinstance(o, dict):
        if 'q' in o and 'o' in o: out.append(o)
        else: [walk(v, out) for v in o.values()]
    elif isinstance(o, list): [walk(v, out) for v in o]
SKIP = json.load(open(os.path.join(HERE, 'mocks', 'skip.json')))   # MCQs left out after review
def tidy(q):
    for a, b in (('Which from following', 'Which of the following'), ('from following', 'from the following'), ('Which among the following ligands has highest', 'Which of the following ligands has the highest'), ('Which among the following', 'Which of the following'), ('What is total number', 'What is the total number'), (' salt ?', ' salt?')): q = q.replace(a, b)
    return q
def mcqs(sub, names):
    pool = [[] for _ in names]
    if sub == 'physics':
        for f in glob.glob(os.path.join(SRC, 'practice', 'hsc-12-physics-ch*.json')):
            o = []; walk(json.load(open(f)), o); pool[int(re.search(r'-ch(\d+)-', f)[1])-1] += [dict(q=x['q'], o=x['o'], a=x['a'], s=x.get('exp') or '', tag=x.get('tag', '')) for x in o]
    else:
        fs = ['chemistry'] if sub == 'chemistry' else ['mathematics', 'mathematics_pyq']
        for f in fs:
            d = json.load(open(os.path.join(SRC, 'mhtcet-src', 'bank', f + '.json'))); d = d if isinstance(d, list) else list(d.values())[0]
            for x in d:
                if x['cl'] == 12 and x['c'] in names: pool[names.index(x['c'])].append(dict(q=x['q'], o=x['o'], a=x['a'], s=x['sol'], tag=x['src']))
    bad = re.compile(r'<svg|<img|<table|figure|graph|diagram|circuit shown|List', re.I); seen = set()
    for k, p in enumerate(pool):
        q = []
        for x in p:
            n = re.sub(r'<[^>]+>|\\\w+|[\s${}]', '', x['q']); key = n[:60]
            if key in seen or bad.search(x['q'] + ' '.join(x['o'])) or x['q'].startswith(tuple(SKIP)) or not (25 if sub != 'maths' else 12) < len(n) < 170 or max(len(re.sub(r'\\\w+|[${}]', '', re.sub(r'<[^>]+>', '', o))) for o in x['o']) > 48: continue
            seen.add(key); x['c'] = k; x['q'] = tidy(x['q']); x['len'] = len(n); q.append(x)
        pool[k] = sorted(q, key=lambda x: abs(x['len'] - 80))
    return pool

def pick(sub):
    """Balanced papers for Physics and Chemistry: [ {mcq, vsa, B, C, D} ] * 5"""
    names = [c[0] for c in bb.SUBJECTS[sub]['chapters']]; W = WEIGHT[sub]; n = len(names); MP = mcqs(sub, names)
    bank = [bb.parse(os.path.join(HERE, sub, f'{i+1:02d}.txt')) for i in range(n)]
    for i, qs in enumerate(bank):
        for q in qs: q['c'] = i; q['parts'] = [q]
        qs.sort(key=lambda q: (-len(q['y']), q['k'] == '4'))
    papers = [dict(mcq=[], vsa=[], B=[], C=[], D=[], load=[0]*n) for _ in range(SETS)]; used = set()
    cur = []   # questions already in the paper being filled
    def avail(c, m, ks): return [q for q in bank[c] if id(q) not in used and q['m'] == m and q['k'] in ks and not any(near(q['q'], z) for z in cur)]
    def combo(c, ms, prefer=None):
        got = []
        for m, ks in ms:
            a = [q for q in avail(c, m, ks) if all(q is not g and not near(q['q'], g['q']) for g in got)]
            if not a: return None
            got.append(a[0])
        return dict(c=c, m=sum(q['m'] for q in got), parts=got)
    def options(sec, c):
        if sec == 'D': return [combo(c, x) for x in ([(4, '23')], [(2, '23'), (2, '4')], [(3, '3'), (1, '2')], [(2, '3'), (2, '2')], [(2, '2'), (2, '2')])]
        if sec == 'C': return [combo(c, x) for x in ([(3, '3')], [(3, '4')], [(3, '2')], [(2, '23'), (1, '2')], [(2, '4'), (1, '24')])]
        if sec == 'B': return [combo(c, x) for x in ([(2, '2')], [(2, '4')], [(2, '3')])]
        return [combo(c, [(1, '1')]), combo(c, [(1, '2')])]
    for sec, cnt in (('D', 5), ('C', 12), ('B', 12), ('vsa', 8)):
        for slot in range(cnt):
            for pi in (range(SETS) if slot % 2 == 0 else reversed(range(SETS))):
                P = papers[pi]; cur[:] = [q['q'] for s in ('vsa', 'B', 'C', 'D') for x in P[s] for q in x['parts']]; m = {'D': 4, 'C': 3, 'B': 2, 'vsa': 1}[sec]; have = [x['c'] for x in P[sec]]
                order = sorted(range(n), key=lambda c: (have.count(c), -(W[c] - P['load'][c]), (c*7 + pi*5) % n))
                for c in order:
                    o = [x for x in options(sec, c) if x]
                    if not o: continue
                    x = o[(slot + pi) % len(o)] if sec in 'BC' and len(o) > 1 and slot % 3 == 2 else o[0]
                    for q in x['parts']: used.add(id(q))
                    P[sec].append(x); P['load'][c] += m; break
                else: sys.exit(f'{sub}: no {m}-mark question left for section {sec}')
    for pi, P in enumerate(papers):
        order = sorted(range(n), key=lambda c: (-(W[c] - P['load'][c]), (c*7 + pi*3) % n))
        cur[:] = [q['q'] for s in ('vsa', 'B', 'C', 'D') for x in P[s] for q in x['parts']]
        for c in order:
            k = next((k for k, x in enumerate(MP[c]) if not any(near(x['q'], z) for z in cur)), None)
            if k is not None and len(P['mcq']) < 10: P['mcq'].append(MP[c].pop(k)); P['load'][c] += 1
        assert len(P['mcq']) == 10
        for s in ('mcq', 'vsa', 'B', 'C', 'D'): P[s].sort(key=lambda x: x['c'])
    return names, papers

def maths():
    MP = mcqs('maths', MATHS); papers = []
    sets = [[0, 2, 4, 5, 7, 8, 12, 13], [1, 3, 5, 7, 10, 12, 13, 14], [2, 0, 4, 6, 8, 10, 11, 13], [0, 2, 5, 6, 7, 9, 11, 14], [1, 3, 4, 8, 9, 12, 13, 10]]
    for i in range(SETS):
        P = dict(mcq=[MP[c].pop(0) for c in sorted(sets[i])], vsa=[], B=[], C=[], D=[])
        for ln in open(os.path.join(HERE, 'mocks', f'maths-{i+1}.txt'), encoding='utf-8').read().split('\n'):
            if ln.startswith('@'):
                h, y, q = ln[1:].split('|', 2); m, c = h.split(); cur = dict(c=int(c)-1, m=int(m), y=[v for v in y.split(',') if v], q=q.strip(), a=[])
                P[{'1': 'vsa', '2': 'B', '3': 'C', '4': 'D'}[m]].append(dict(c=cur['c'], m=cur['m'], parts=[cur]))
            elif ln.strip(): cur['a'].append(ln.strip())
        assert [len(P[s]) for s in ('vsa', 'B', 'C', 'D')] == [4, 12, 12, 8]; papers.append(P)
    return MATHS, papers

CSS = open(os.path.join(ROOT, 'free-library', 'board.css'), encoding='utf-8').read() + '''
@page{size:A4;margin:13mm 14mm 15mm}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body.pp{--bg:#fff;--line:#c9cbd9;--muted:#555a78;--bg2:#f4f4f9;--c:#4b1fb0;margin:0;color:#111427;font:11.5pt/1.5 'Plus Jakarta Sans',sans-serif;background:none}
.wm{position:fixed;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:.055;z-index:-1;transform:rotate(-24deg)}
.wm img{width:78mm}.wm b{font:800 44pt/1 'Outfit',sans-serif;color:#0b1045;margin-top:5mm}
.hd{display:flex;align-items:center;gap:4mm;border-bottom:.6mm solid #0b1045;padding-bottom:4mm}.hd img{width:17mm;height:17mm;object-fit:contain}
.hd b{display:block;font:800 21pt/1.05 'Outfit',sans-serif;color:#0b1045}.hd sup{font-size:9pt}.hd span{font-size:9.5pt;color:var(--muted)}.hd div:last-child{margin-left:auto;text-align:right;font-size:9.5pt;line-height:1.45}
h1{font:800 19pt/1.2 'Outfit',sans-serif;text-align:center;margin:5mm 0 1mm}.st{text-align:center;font-weight:600;font-size:11.5pt;margin:0 0 3mm}
.tm{display:flex;justify-content:space-between;font-weight:700;border-block:.3mm solid var(--line);padding:2mm 0}
.gi{font-size:10pt;line-height:1.5;margin:3mm 0 2mm}.gi b{font-size:10.5pt}.gi ol{margin:1mm 0 0;padding-left:6mm}
.sec{font:800 13.5pt/1.3 'Outfit',sans-serif;text-align:center;margin:5mm 0 1mm;break-after:avoid;color:#0b1045}.ins{display:flex;justify-content:space-between;gap:6mm;font-weight:700;margin:3mm 0 2mm;break-after:avoid}
.qq{display:grid;grid-template-columns:13.5mm minmax(0,1fr) 9mm;margin:0 0 2.5mm;break-inside:avoid}.qq>i{font-style:normal;font-weight:700;white-space:nowrap}.sol .qx,.sol .yr{break-after:avoid}.sol .qx,.sol .yr,.an p,.an li{break-inside:avoid}.an{box-decoration-break:clone}.an p,.an li,.qx{orphans:3;widows:3}.an p:last-child{break-before:avoid}.qq>em{font-style:normal;text-align:right;font-weight:600}
.pt{display:grid;grid-template-columns:7mm minmax(0,1fr) auto;gap:0 1mm;margin-top:1mm}.pt:first-child{margin-top:0}.pt>em{font-style:normal;color:var(--muted);font-size:9.5pt}
.op{display:grid;grid-template-columns:1fr 1fr;gap:1mm 6mm;margin-top:1.2mm}.op.w4{grid-template-columns:repeat(4,auto);justify-content:space-between}.op.w1{grid-template-columns:1fr}
.an{border-left:.7mm solid #d3c8f5;padding:0 0 0 4mm;margin:1.5mm 0 1mm;font-size:11pt}.an p{margin:0 0 1.6mm}.an ul{margin:0 0 1.6mm;padding-left:5mm}.an li{margin:0 0 .8mm}.sol .qq{break-inside:auto;margin-bottom:5mm}.sol .qx{font-weight:600}
.yr{font-size:9pt;color:var(--c);font-weight:600;margin-top:.5mm}
.an table{width:auto;min-width:60%;border-collapse:collapse;font-size:10pt;margin:1mm 0 2mm;break-inside:avoid}.an th,.an td{border:.25mm solid var(--line);padding:1.2mm 2.5mm;text-align:left;vertical-align:top}.an th{background:var(--bg2)}.an .tt td,.an .tt th{text-align:center;white-space:normal}
.bq-tw,.bq-rx,.an .katex-display{overflow:visible}.an .katex-display{margin:1.5mm 0;text-align:left}.an .katex-display>.katex{text-align:left}.katex{font-size:1.06em}
.bq-fig,.bq-rx{break-inside:avoid;margin:1mm 0 2mm}.bq-fig svg{max-width:88mm!important}.bq-rx svg{max-width:100%}.bq-fig figcaption{font-size:9pt}
.end{text-align:center;font-weight:700;margin:7mm 0 3mm}.nt{font-size:9pt;color:var(--muted);line-height:1.5;border-top:.3mm solid var(--line);padding-top:2.5mm}
'''
RN = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x']
INFO = {'physics': ('Physics', 70, bb.SUBJECTS['physics']['exam']), 'chemistry': ('Chemistry', 70, CHEM_EXAM), 'maths': ('Mathematics and Statistics', 80, MATH_EXAM)}
def html_list(v): return ''.join(f'<p>{x}</p>' for x in (v if isinstance(v, list) else [v]))
def paper(sub, no, names, P, sol):
    nm, marks, X = INFO[sub]; M = sub == 'maths'; mm = 2 if M else 1; H = []
    ans = lambda q: '<div class="an">' + body(q['a']) + '</div>'
    yr = lambda q: f'<div class="yr">Asked in {", ".join(X[c] for c in q["y"])}</div>' if sol and q['y'] else ''
    def item(lab, x, m):
        ps = x['parts']; one = len(ps) == 1
        if one: b = f'<div class="qx">{esc_q(ps[0]["q"])}</div>' + (yr(ps[0]) + ans(ps[0]) if sol else '')
        else: b = ''.join(f'<div class="pt"><span>({"ab"[i]})</span><div><div class="qx">{esc_q(p["q"])}</div>{yr(p) + ans(p) if sol else ""}</div><em>({p["m"]})</em></div>' for i, p in enumerate(ps))
        return f'<div class="qq"><i>{lab}</i><div>{b}</div><em>{f"[{m}]" if m else ""}</em></div>'
    H.append(f'<div class="hd"><img src="file://{ROOT}/assets/logo-mark.png"><div><b>MindSkyra<sup>®</sup></b><span>Institute · Learn · Practice · Excel</span></div><div>Uttam Nagar, Pune<br>+91 70586 23898<br>www.mindskyra.com</div></div>')
    H.append(f'<h1>{nm}</h1><p class="st">Class 12 HSC · Expected Paper 2027 · Set {no}{" · Solutions" if sol else ""}</p>')
    if not sol:
        g = ([ 'The question paper is divided into <b>four sections</b>.',
              '<b>Section A:</b> Q. 1 has 8 multiple choice questions of 2 marks each. Q. 2 has 4 very short answer questions of 1 mark each. All are compulsory.' if M else '<b>Section A:</b> Q. 1 has 10 multiple choice questions and Q. 2 has 8 very short answer questions, 1 mark each. All are compulsory.',
              '<b>Section B:</b> Q. 3 to Q. 14, 2 marks each. Attempt any <b>eight</b>.', '<b>Section C:</b> Q. 15 to Q. 26, 3 marks each. Attempt any <b>eight</b>.',
              f'<b>Section D:</b> Q. 27 to Q. {34 if M else 31}, 4 marks each. Attempt any <b>{"five" if M else "three"}</b>.', 'Log tables may be used. Calculators are not allowed. Figures to the right show full marks.',
              'For each MCQ, write the correct answer with its letter. Only the first attempt is counted.'] + ([] if M else ['Draw neat, labelled diagrams wherever necessary.']))
        H.append(f'<div class="tm"><span>Time: 3 Hours</span><span>Max. Marks: {marks}</span></div><div class="gi"><b>General instructions</b><ol>{"".join(f"<li>{x}</li>" for x in g)}</ol></div>')
        if sub == 'physics': H.append('<div class="gi"><b>Constants:</b> g = 9.8 m/s², π = 3.142, h = 6.63 × 10⁻³⁴ J s, c = 3 × 10⁸ m/s, e = 1.6 × 10⁻¹⁹ C, m<sub>e</sub> = 9.1 × 10⁻³¹ kg, ε₀ = 8.85 × 10⁻¹² C²/N m², μ₀ = 4π × 10⁻⁷ Wb/A m, σ = 5.67 × 10⁻⁸ W/m² K⁴, R = 8.31 J/mol K, Rydberg constant = 1.097 × 10⁷ m⁻¹</div>')
        if sub == 'chemistry': H.append('<div class="gi"><b>Constants:</b> R = 8.314 J K⁻¹ mol⁻¹, N<sub>A</sub> = 6.022 × 10²³ mol⁻¹, F = 96500 C</div>')
    H.append('<div class="sec">Section A</div>')
    H.append(f'<div class="ins"><span>Q. 1. Select and write the correct answer for the following multiple choice questions:</span><span>[{len(P["mcq"])*mm}]</span></div>')
    for i, q in enumerate(P['mcq']):
        L_ = max(len(re.sub(r'<[^>]+>|\\\w+|[${}]', '', o)) for o in q['o'])
        op = f'<div class="op {"w4" if L_ < 13 and not any("frac" in o and len(o) > 40 for o in q["o"]) else ""}">' + ''.join(f'<span>({"abcd"[j]}) {o}</span>' for j, o in enumerate(q['o'])) + '</div>'
        b = f'<div class="qx">{q["q"]}</div>' + (op if not sol else f'<div class="an"><p><b>({"abcd"[q["a"]]}) {q["o"][q["a"]]}</b></p>{html_list(q["s"])}</div>')
        H.append(f'<div class="qq"><i>({RN[i]})</i><div>{b}</div><em>({mm})</em></div>')
    H.append(f'<div class="ins"><span>Q. 2. Answer the following questions:</span><span>[{len(P["vsa"])}]</span></div>')
    for i, x in enumerate(P['vsa']): H.append(item(f'({RN[i]})', x, 0).replace('<em></em>', '<em>(1)</em>'))
    n = 3
    for s, t, m in (('B', 'Attempt any EIGHT of the following questions:', 2), ('C', 'Attempt any EIGHT of the following questions:', 3), ('D', f'Attempt any {"FIVE" if M else "THREE"} of the following questions:', 4)):
        k = 8 if s != 'D' else 5 if M else 3; H.append(f'<div class="sec">Section {s}</div><div class="ins"><span>{t}</span><span>[{k*m}]</span></div>')
        for x in P[s]: H.append(item(f'Q. {n}.', x, m)); n += 1
    H.append('<p class="end">★ ★ ★</p><p class="nt"><b>MindSkyra® practice paper.</b> Prepared from the pattern and repeated questions of the Maharashtra HSC board papers of 2022 to 2026. It is not an official board paper, and no one can guarantee the questions of the 2027 exam. Chapter-wise questions with answers: www.mindskyra.com/12th/ © 2026 MindSkyra Institute.</p>')
    return '\n'.join(H)

def wrap(b, sol): return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><link rel="stylesheet" href="file://{ROOT}/free-library/katex/katex.min.css"><style>{CSS}</style></head><body class="pp bq {"sol" if sol else ""}"><div class="wm"><img src="file://{ROOT}/assets/logo-mark.png"><b>MindSkyra®</b></div>{b}</body></html>'
def main():
    from playwright.sync_api import sync_playwright
    jobs = []; meta = {}
    for sub in ('physics', 'chemistry', 'maths'):
        names, papers = maths() if sub == 'maths' else pick(sub)
        seen = [id(q) for P in papers for s in ('vsa', 'B', 'C', 'D') for x in P[s] for q in x['parts']]; assert len(seen) == len(set(seen))
        meta[sub] = papers
        for i, P in enumerate(papers):
            for sol in (0, 1): jobs.append((sub, i+1, sol, paper(sub, i+1, names, P, sol)))
        for i, P in enumerate(papers):   # near-duplicates inside one paper
            qs = [q['q'] for q in P['mcq']] + [q['q'] for s in ('vsa', 'B', 'C', 'D') for x in P[s] for q in x['parts']]
            for a in range(len(qs)):
                for b in range(a):
                    x, y = W_(qs[a]), W_(qs[b])
                    if min(len(x), len(y)) > 1 and len(x & y)/min(len(x), len(y)) >= .6: print('similar:', sub, i+1, '|', qs[b][:130], '|', qs[a][:130])
        if '-v' in sys.argv:
            for i, P in enumerate(papers): print(sub, i+1, 'load', P.get('load')); [print('   ', q['c']+1, re.sub(r'\s+', ' ', q['q'])[:150], '|', ' / '.join(q['o']), '| ans', 'abcd'[q['a']]) for q in P['mcq']]
    r = katex([re.sub(r'<span class="eq">(.*?)</span>', r'\1', j[3]) for j in jobs])
    files = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox']); g = b.new_page()
        for (sub, no, sol, _), h in zip(jobs, r):
            tmp = '/tmp/msk-paper.html'; open(tmp, 'w', encoding='utf-8').write(wrap(h, sol)); g.goto('file://' + tmp); g.wait_for_timeout(250)
            name = f'mindskyra-class-12-{sub}-expected-2027-paper-{no}{"-solutions" if sol else ""}.pdf'; t = f'{INFO[sub][0]} · Expected Paper 2027 · Set {no}{" · Solutions" if sol else ""}'
            g.evaluate('t=>document.title=t', f'MindSkyra Class 12 {t}')
            g.pdf(path=os.path.join(PDF, name), format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template='<span></span>', tagged=True, outline=False,
                  footer_template=f'<div style="font:7.5pt sans-serif;width:100%;padding:0 14mm;display:flex;justify-content:space-between;color:#555"><span>MindSkyra® Institute · www.mindskyra.com</span><span>{t}</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>')
            files[(sub, no, sol)] = (name, os.path.getsize(os.path.join(PDF, name)))
    hub(files); print(len(files), 'PDFs,', round(sum(v[1] for v in files.values())/1e6, 1), 'MB')

def hub(files):
    url = '/12th/mock-tests/'; items = [('Home', '/'), ('Class 12', '/12th/'), ('Mock papers 2027', url)]; kb = lambda f: f'{f[1]/1024:.0f} KB' if f[1] < 1e6 else f'{f[1]/1048576:.1f} MB'
    DL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 20h16"/></svg>'
    secs = ''
    for sub, (nm, mk, _) in INFO.items():
        rows = ''.join(f'<li><div><b>{nm} Set {i}</b><small>{mk} marks · 3 hours · {"44" if sub == "maths" else "47"} questions</small></div><span><a class="dl p" href="{url}pdf/{files[(sub, i, 0)][0]}" download>{DL}Question paper<small>PDF · {kb(files[(sub, i, 0)])}</small></a><a class="dl" href="{url}pdf/{files[(sub, i, 1)][0]}" download>{DL}Solutions<small>PDF · {kb(files[(sub, i, 1)])}</small></a></span></li>' for i in range(1, SETS+1))
        secs += f'<section class="bq-sec" id="{sub}"><h2>{nm}: 5 expected papers for 2027</h2><p>{"Section A 20, B 16, C 24 and D 20 marks, with choice in B, C and D." if sub == "maths" else "Section A 18, B 16, C 24 and D 12 marks, with choice in B, C and D."}</p><ol class="mk">{rows}</ol></section>'
    css = '''<style>.mk{list-style:none;margin:0;padding:0;border:1px solid var(--line);border-radius:12px;background:var(--bg)}.mk li{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:15px 18px;border-bottom:1px solid var(--line)}.mk li:last-child{border:0}.mk b{font:700 18px/1.3 'Outfit',sans-serif;display:block}.mk small{color:var(--muted);font-size:14px}.mk span{display:flex;gap:10px}
.dl{display:grid;grid-template-columns:18px auto;gap:0 9px;align-items:center;min-height:48px;padding:7px 16px;border:1.5px solid var(--c);border-radius:10px;color:var(--c);font-weight:700;font-size:15px;text-decoration:none}.dl svg{grid-row:1/3}.dl small{grid-column:2;color:inherit;font-weight:500;font-size:12.5px;opacity:.85}.dl.p{background:#0b1045;border-color:#0b1045;color:#fff}.dl:hover{background:var(--bg2)}.dl.p:hover{background:#1b2270}[data-theme=dark] .dl.p{background:var(--c);border-color:var(--c);color:#0a0d24}.dl:focus-visible{outline:3px solid #f5b301;outline-offset:2px}
.jump{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}.jump a{padding:10px 18px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:inherit;font-weight:600;text-decoration:none}.jump a:hover{border-color:var(--c)}.how{margin:0;padding-left:20px;line-height:1.75;font-size:16.5px;max-width:70ch}
@media(max-width:640px){.mk li{display:block}.mk span{display:grid;grid-template-columns:1fr 1fr;margin-top:12px}.dl{padding:8px 11px;font-size:14.5px}}</style>'''
    main = f'''{css}<main><section class="bq-hero"><div class="wrap">{bb.crumb_html(items)}
<h1>Class 12 expected question papers 2027: Physics, Chemistry and Maths</h1>
<p>15 full mock papers for the Maharashtra HSC board exam, 5 for each subject, with solutions. They follow the board pattern and focus on questions the board has repeated. Free PDF download, no login.</p>
<div class="jump"><a href="#physics">Physics</a><a href="#chemistry">Chemistry</a><a href="#maths">Mathematics</a></div></div></section>
<div class="wrap">{secs}
<section class="bq-sec"><h2>How to use these papers</h2><ol class="how"><li>Print a paper, or keep it open on another screen. Sit for the full 3 hours without breaks.</li><li>Use the choice in Sections B, C and D as you will in the exam.</li><li>Check your answers with the solutions PDF, and mark each step.</li><li>Revise weak chapters from <a href="/12th/physics/">Physics</a>, <a href="/12th/chemistry/">Chemistry</a> and <a href="/12th/maths/">Maths</a> board questions, then try the next set.</li></ol></section>
<p class="bq-note">These are MindSkyra practice papers, not official board papers. “Expected” is based on the pattern and repeated questions of the 2022 to 2026 HSC papers. It does not mean that these questions will come in the 2027 exam. The multiple choice questions come from MindSkyra’s reviewed MHT-CET question bank. Found a mistake? <a href="https://wa.me/917058623898">Tell us on WhatsApp</a>.</p></div></main>'''
    t = 'HSC Class 12 Expected Question Papers 2027 PDF with Solutions: Physics, Chemistry, Maths | MindSkyra'
    d = 'Download 15 free expected question papers for Maharashtra HSC Class 12 board exam 2027: 5 each for Physics, Chemistry and Maths, with step-by-step solutions in PDF. No login.'
    sch = [bb.crumbs(items), {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': t, 'description': d, 'url': SITE + url, 'publisher': bb.ORG, 'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': n+1, 'name': f'{INFO[s][0]} Expected Paper 2027 Set {i}', 'url': f'{SITE}{url}pdf/{files[(s, i, 0)][0]}'} for n, (s, i) in enumerate((s, i) for s in INFO for i in range(1, SETS+1))]}}]
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(bb.page(t, d, SITE + url, main, sch))
    sm = os.path.join(ROOT, 'sitemap.xml'); x = open(sm, encoding='utf-8').read(); x = re.sub(r'  <url><loc>[^<]*/12th/mock-tests/[^\n]*\n', '', x)
    us = [(url, '0.95')] + [(f'{url}pdf/{v[0]}', '0.8') for k, v in files.items()]
    open(sm, 'w', encoding='utf-8').write(x.replace('</urlset>', ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{bb.TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in us) + '</urlset>'))
if __name__ == '__main__': main()
