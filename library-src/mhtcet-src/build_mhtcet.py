#!/usr/bin/env python3
"""MHT-CET PCM full mock tests (150 Qs, 200 marks, 90 + 90 min, no negative marking).

  /mhtcet/pyq-mock-test-1..3.html       – pure PYQ papers (every question asked in an MHT-CET shift, 2020–2026)
  /mhtcet/expected-2027-mock-test-1..2.html – most-expected papers for MHT-CET 2027
  /mhtcet/index.html                    – hub

Question sources
  Physics    : library-src/practice/*.json  (the Free Library bank, tagged "MHT-CET <year> · <date> (<shift>)")
  Chemistry  : mhtcet-src/bank/chemistry.json   } list of {src, y, c, cl, t, q, o[4], a, sol[]}
  Mathematics: mhtcet-src/bank/mathematics.json }   (src = "MHT-CET 2025 · 20 Apr (E)", or "" for MindSkyra questions)
Run:  python3 library-src/mhtcet-src/build_mhtcet.py
"""
import json, os, re, glob, random, html, subprocess
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
ROOT = os.path.dirname(SRC)
SITE = 'https://www.mindskyra.com'
E = html.escape
RICH = re.compile(r'&lt;(/?)(sub|sup|b|i|br/?)&gt;')
def rich(t): return RICH.sub(r'<\1\2>', E(t, quote=False))

# ---------- math rendering (same KaTeX step as the Free Library) ----------
MATH = re.compile(r'\$\$(.+?)\$\$|\$(.+?)\$', re.S)
class Math:
    def __init__(self): self.items = []
    def fmt(self, t):
        out, pos = [], 0
        for m in MATH.finditer(t):
            out.append(rich(t[pos:m.start()])); self.items.append(m.group(0)); out.append('\x00%d\x00' % (len(self.items) - 1)); pos = m.end()
        out.append(rich(t[pos:])); return ''.join(out)
    def render(self):
        self.done = json.loads(subprocess.run(['node', os.path.join(SRC, 'katex-render.js')], input=json.dumps(self.items),
                                              capture_output=True, text=True, check=True).stdout) if self.items else []
    def sub(self, s):
        return re.sub('\x00(\\d+)\x00', lambda m: self.done[int(m.group(1))], s)
    def deep(self, x):
        if isinstance(x, str): return self.sub(x)
        if isinstance(x, list): return [self.deep(v) for v in x]
        if isinstance(x, dict): return {k: self.deep(v) for k, v in x.items()}
        return x

# ---------- syllabus (MHT-CET 2027: named Std XI chapters + full Std XII) ----------
# (chapter, class, order, questions per paper)
PHY = [
 ('Vectors & Error Analysis', 11, 1, 1), ('Motion in a Plane', 11, 3, 1), ('Laws of Motion', 11, 4, 1), ('Gravitation', 11, 5, 2),
 ('Thermal Properties of Matter', 11, 7, 1), ('Sound', 11, 8, 1), ('Optics', 11, 9, 1), ('Electrostatics', 11, 10, 1), ('Semiconductors', 11, 14, 1),
 ('Rotational Dynamics', 12, 1, 3), ('Mechanical Properties of Fluids', 12, 2, 3), ('Kinetic Theory of Gases and Radiation', 12, 3, 3),
 ('Thermodynamics', 12, 4, 3), ('Oscillations', 12, 5, 3), ('Superposition of Waves', 12, 6, 2), ('Wave Optics', 12, 7, 3),
 ('Electrostatics', 12, 8, 3), ('Current Electricity', 12, 9, 3), ('Magnetic Fields due to Electric Current', 12, 10, 2),
 ('Magnetic Materials', 12, 11, 2), ('Electromagnetic Induction', 12, 12, 3), ('AC Circuits', 12, 13, 2),
 ('Dual Nature of Radiation and Matter', 12, 14, 2), ('Structure of Atoms and Nuclei', 12, 15, 2), ('Semiconductor Devices', 12, 16, 1),
]
# bank file → (chapter name used above, class)
PHY_FILES = {
 'hsc-11-physics-ch1-units-and-measurements': ('Vectors & Error Analysis', 11), 'hsc-11-physics-ch2-mathematical-methods': ('Vectors & Error Analysis', 11),
 'hsc-11-physics-ch3-motion-in-a-plane': ('Motion in a Plane', 11), 'hsc-11-physics-ch4-laws-of-motion': ('Laws of Motion', 11),
 'hsc-11-physics-ch5-gravitation': ('Gravitation', 11), 'hsc-11-physics-ch7-thermal-properties-of-matter': ('Thermal Properties of Matter', 11),
 'hsc-11-physics-ch8-sound': ('Sound', 11), 'hsc-11-physics-ch9-optics': ('Optics', 11), 'hsc-11-physics-ch10-electrostatics': ('Electrostatics', 11),
 'hsc-11-physics-ch14-semiconductors': ('Semiconductors', 11),
 'hsc-12-physics-ch1-rotational-dynamics': ('Rotational Dynamics', 12), 'hsc-12-physics-ch2-mechanical-properties-of-fluids': ('Mechanical Properties of Fluids', 12),
 'hsc-12-physics-ch3-kinetic-theory-of-gases-and-radiation': ('Kinetic Theory of Gases and Radiation', 12), 'hsc-12-physics-ch4-thermodynamics': ('Thermodynamics', 12),
 'hsc-12-physics-ch5-oscillations': ('Oscillations', 12), 'hsc-12-physics-ch6-superposition-of-waves': ('Superposition of Waves', 12),
 'hsc-12-physics-ch7-wave-optics': ('Wave Optics', 12), 'hsc-12-physics-ch8-electrostatics': ('Electrostatics', 12),
 'hsc-12-physics-ch9-current-electricity': ('Current Electricity', 12), 'hsc-12-physics-ch10-magnetic-fields-due-to-electric-current': ('Magnetic Fields due to Electric Current', 12),
 'hsc-12-physics-ch11-magnetic-materials': ('Magnetic Materials', 12), 'hsc-12-physics-ch12-electromagnetic-induction': ('Electromagnetic Induction', 12),
 'hsc-12-physics-ch13-ac-circuits': ('AC Circuits', 12), 'hsc-12-physics-ch14-dual-nature': ('Dual Nature of Radiation and Matter', 12),
 'hsc-12-physics-ch15-atoms-and-nuclei': ('Structure of Atoms and Nuclei', 12), 'hsc-12-physics-ch16-semiconductor-devices': ('Semiconductor Devices', 12),
}
CHEM = [
 ('Some Basic Concepts of Chemistry', 11, 1, 1), ('Structure of Atom', 11, 2, 1), ('Chemical Bonding', 11, 3, 1), ('Redox Reactions', 11, 4, 1),
 ('Elements of Group 1 and 2', 11, 5, 1), ('States of Matter', 11, 6, 1), ('Adsorption and Colloids', 11, 7, 1), ('Hydrocarbons', 11, 8, 1),
 ('Basic Principles of Organic Chemistry', 11, 9, 1), ('Chemistry in Everyday Life', 11, 10, 1),
 ('Solid State', 12, 1, 3), ('Solutions', 12, 2, 3), ('Ionic Equilibria', 12, 3, 2), ('Chemical Thermodynamics', 12, 4, 3), ('Electrochemistry', 12, 5, 3),
 ('Chemical Kinetics', 12, 6, 2), ('Elements of Groups 16, 17 and 18', 12, 7, 3), ('Transition and Inner Transition Elements', 12, 8, 3),
 ('Coordination Compounds', 12, 9, 3), ('Halogen Derivatives', 12, 10, 2), ('Alcohols, Phenols and Ethers', 12, 11, 2),
 ('Aldehydes, Ketones and Carboxylic Acids', 12, 12, 3), ('Amines', 12, 13, 2), ('Biomolecules', 12, 14, 3),
 ('Introduction to Polymer Chemistry', 12, 15, 2), ('Green Chemistry and Nanochemistry', 12, 16, 1),
]
MATHS = [
 ('Trigonometry II', 11, 1, 1), ('Straight Line', 11, 2, 1), ('Circle', 11, 3, 1), ('Conic Sections', 11, 4, 1), ('Probability', 11, 5, 1),
 ('Complex Numbers', 11, 6, 1), ('Permutations and Combinations', 11, 7, 1), ('Functions', 11, 8, 1), ('Limits', 11, 9, 1), ('Continuity', 11, 10, 1),
 ('Mathematical Logic', 12, 1, 3), ('Matrices', 12, 2, 2), ('Trigonometric Functions', 12, 3, 3), ('Pair of Straight Lines', 12, 4, 2),
 ('Vectors', 12, 5, 3), ('Line and Plane', 12, 6, 3), ('Linear Programming', 12, 7, 2), ('Differentiation', 12, 8, 3),
 ('Applications of Derivatives', 12, 9, 3), ('Indefinite Integration', 12, 10, 3), ('Definite Integration', 12, 11, 3),
 ('Application of Definite Integration', 12, 12, 2), ('Differential Equations', 12, 13, 3), ('Probability Distributions', 12, 14, 3), ('Binomial Distribution', 12, 15, 2),
]
for plan in (PHY, CHEM, MATHS):
    assert sum(p[3] for p in plan) == 50, plan
    assert sum(p[3] for p in plan if p[1] == 11) == 10, plan

LIB = json.load(open(os.path.join(SRC, 'library.json')))
def lib_url(cl, practice_file):
    """Free Library page of the chapter whose practice bank is practice_file."""
    cslug = 'hsc-class-%d-pcm' % cl
    for c in LIB['classes']:
        if c['slug'] != cslug: continue
        for s in c['subjects']:
            for ch in s['chapters']:
                if ch.get('practice') == practice_file:
                    p = f'/free-library/{cslug}/{s["slug"]}-{ch["slug"]}.html'
                    return p if os.path.exists(os.path.join(ROOT, p.lstrip('/'))) else None
    return None

def year_of(tag):
    m = re.search(r'MHT-CET (20\d\d)', tag or ''); return int(m.group(1)) if m else None

def load_physics():
    out = []
    for f in sorted(glob.glob(os.path.join(SRC, 'practice', 'hsc-1*-physics-*.json'))):
        name = os.path.basename(f)[:-5]
        if name not in PHY_FILES: continue
        chap, cl = PHY_FILES[name]
        lib = lib_url(cl, name + '.json')
        for t in json.load(open(f))['topics']:
            for i, q in enumerate(t['qs']):
                y = year_of(q['tag'])
                out.append({'id': f'{name}#{t["id"]}#{i}', 's': 'Physics', 'c': chap, 'cl': cl, 't': t['title'], 'y': y,
                            'src': q['tag'] if y else '', 'q': q['q'], 'o': q['o'], 'a': q['a'], 'sol': q['exp'], 'lib': lib})
    return out

def load_bank(subject):
    p = os.path.join(HERE, 'bank', subject.lower() + '.json')
    if not os.path.exists(p): return []
    items = json.load(open(p))
    extra = os.path.join(HERE, 'bank', subject.lower() + '_pyq.json')     # real PYQs kept in their own file
    if os.path.exists(extra): items += json.load(open(extra))
    out = []
    for i, q in enumerate(items):
        q = dict(q); q['s'] = subject; q['id'] = f'{subject}#{i}'; q['y'] = year_of(q.get('src', '')); q.setdefault('lib', None)
        out.append(q)
    return out

# ---------- paper assembly ----------
def pick(pool, plan, used, rng, mode, min_year=2020):
    """mode 'pyq': only PYQs from min_year on.  mode 'exp': most-repeated topics — unused recent PYQs and MindSkyra questions."""
    by = defaultdict(list)
    for q in pool:
        if q['id'] in used: continue
        if mode == 'pyq' and not (q['y'] and q['y'] >= min_year): continue
        if mode == 'exp' and q['y'] and q['y'] < 2019: continue
        by[(q['c'], q['cl'])].append(q)
    topic_freq = Counter((q['c'], q['cl'], q['t']) for q in pool if q['y'])   # how often each topic is asked
    chosen, ycount = [], Counter()
    for chap, cl, order, n in plan:
        cand = by.get((chap, cl), [])
        rng.shuffle(cand)
        got, seen_t = [], set()
        while len(got) < n:
            left = [q for q in cand if q not in got]
            if not left: break
            fresh_t = [q for q in left if q['t'] not in seen_t] or left    # one question per topic first
            if mode == 'pyq':                                              # spread the paper across 2020–2026
                best = min(fresh_t, key=lambda q: (ycount[q['y']], -q['y']))
            else:                                                          # most-asked topics first
                best = min(fresh_t, key=lambda q: (-topic_freq[(q['c'], q['cl'], q['t'])], ycount[q['y']]))
            got.append(best); seen_t.add(best['t']); ycount[best['y']] += 1
        if len(got) < n:
            raise SystemExit(f'Not enough {mode} questions for {chap} (class {cl}): need {n}, have {len(got)}')
        for q in got: q['co'] = order; used.add(q['id'])
        chosen += got
    rng.shuffle(chosen)
    return chosen

TESTS = [
 dict(slug='pyq-mock-test-1', mode='pyq', name='MHT-CET PYQ Mock Test 1', short='PYQ Mock 1'),
 dict(slug='pyq-mock-test-2', mode='pyq', name='MHT-CET PYQ Mock Test 2', short='PYQ Mock 2'),
 dict(slug='pyq-mock-test-3', mode='pyq', name='MHT-CET PYQ Mock Test 3', short='PYQ Mock 3'),
 dict(slug='expected-2027-mock-test-1', mode='exp', name='MHT-CET 2027 Full Mock Test 1 (PCM)', short='Full Mock 1'),
 dict(slug='expected-2027-mock-test-2', mode='exp', name='MHT-CET 2027 Full Mock Test 2 (PCM)', short='Full Mock 2'),
]
SUBJECTS = [('Physics', PHY), ('Chemistry', CHEM), ('Mathematics', MATHS)]

def build():
    pools = {'Physics': load_physics(), 'Chemistry': load_bank('Chemistry'), 'Mathematics': load_bank('Mathematics')}
    avail = [s for s, _ in SUBJECTS if pools[s]]
    used = {s: set() for s in avail}
    tpl = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
    os.makedirs(os.path.join(ROOT, 'mhtcet'), exist_ok=True)
    summary = []
    for k, T in enumerate(TESTS):
        rng = random.Random('mhtcet-' + T['slug'])
        qs = []
        for s, plan in SUBJECTS:
            if s not in avail: continue
            if T['mode'] == 'pyq' and not any(q['y'] and q['y'] >= 2020 for q in pools[s]): continue   # no real PYQs yet
            pool = pools[s]
            if T['mode'] == 'exp' and s == 'Mathematics':                 # 2027 papers keep all-MindSkyra Maths
                pool = [q for q in pool if not q['y']]
            qs += pick(pool, plan, used[s], rng, T['mode'])
        M = Math()
        data = [{'s': q['s'], 'c': q['c'], 'cl': q['cl'], 'co': q['co'], 't': q['t'], 'y': q['y'], 'src': q['src'] or ('MindSkyra 2027 expected' if T['mode'] == 'exp' else ''),
                 'lib': q['lib'], 'q': M.fmt(q['q']), 'o': [M.fmt(o) for o in q['o']], 'a': q['a'], 'sol': [M.fmt(x) for x in q['sol']]} for q in qs]
        M.render(); data = M.deep(data)
        assert not any('\x00' in json.dumps(q) for q in data)
        js = 'const QS=' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + ';'
        page = write_page(tpl, T, data, M, js, avail)
        open(os.path.join(ROOT, 'mhtcet', T['slug'] + '.html'), 'w', encoding='utf-8').write(page)
        yrs = Counter(q['y'] for q in data if q['y'])
        summary.append((T, data))
        print(f"/mhtcet/{T['slug']}.html  {len(data)} Qs  " + ' '.join(f"{s}:{sum(1 for q in data if q['s']==s)}" for s in avail)
              + f"  PYQ {sum(yrs.values())}  years {dict(sorted(yrs.items()))}  {len(page)//1024} KB")
    return summary, avail

def coverage(data):
    rows = ''
    for s in ('Physics', 'Chemistry', 'Mathematics'):
        ch = Counter((q['cl'], q['co'], q['c']) for q in data if q['s'] == s)
        if not ch: continue
        rows += f'<tr><td colspan="3" style="background:var(--soft);font-weight:800">{s}</td></tr>'
        for (cl, co, c), n in sorted(ch.items()):
            rows += f'<tr><td>{E(c)}</td><td>Class {cl}</td><td>{n}</td></tr>'
    return rows

def write_page(tpl, T, data, M, js, avail):
    full = len({q['s'] for q in data}) == 3
    canon = f'{SITE}/mhtcet/{T["slug"]}.html'
    pyq = T['mode'] == 'pyq'
    yrs = sorted({q['y'] for q in data if q['y']})
    yr = f'{yrs[0]}–{yrs[-1]}' if yrs else ''
    if pyq:
        title = f'{T["name"]} (Free, PCM, 150 Qs, 200 Marks) – MHT-CET PYQs {yr} with Solutions | MindSkyra'
        desc = (f'Free MHT-CET PCM full mock test made only of previous year questions (MHT-CET {yr}, with date and shift): 50 Physics, 50 Chemistry, '
                f'50 Maths, 200 marks, 90 + 90 minutes, no negative marking. Chapter- and topic-wise report you can download. No login, no phone number.')
        h1 = f'{T["name"]} — Full PCM Paper of Real PYQs'
        sub = f'150 questions asked in MHT-CET {yr}, each tagged with its exam date and shift, arranged like the real paper. Physics + Chemistry (90 min), then Maths (90 min).'
        note = ('Every question was asked in an MHT-CET shift. MHT-CET papers are not published officially, so questions are rebuilt from student-reported papers; '
                'each one was solved and checked by our teachers before being added.')
        chips = f'<span>Only PYQs · {yr}</span><span>150 Qs · 200 marks</span><span>No negative marking</span><span>Free · no login</span>'
    else:
        title = f'{T["name"].replace(" (PCM)", "")} – Free PCM Paper, 150 Qs, 200 Marks, with Solutions & Analysis | MindSkyra'
        desc = ('Free MHT-CET 2027 most expected full mock test (PCM): 150 high-probability questions from the most-repeated topics of recent MHT-CET shifts, '
                '200 marks, 90 + 90 minutes, no negative marking, chapter- and topic-wise downloadable report. No login, no phone number.')
        h1 = f'{T["name"].replace(" (PCM)", "")} — Full PCM Paper, 150 Qs · 200 Marks'
        sub = 'Built on an analysis of MHT-CET 2020–2026 PYQs: the most-repeated topics, at the same level, on the official 2027 syllabus and chapter weightage. Physics + Chemistry (90 min), then Maths (90 min).'
        note = ('“Most expected” means high-probability, not leaked: no one knows the 2027 paper. We analysed the topics asked in MHT-CET 2020–2026 shifts and built this paper on '
                'the most-repeated ones. Physics and Chemistry use real PYQs on those topics where we have them (tagged with their shift); the rest, and all of Maths, are MindSkyra '
                'questions written on the same topics and difficulty, each answer checked by our teachers.')
        chips = '<span>2027 syllabus</span><span>6-year PYQ analysis</span><span>150 Qs · 200 marks</span><span>Free · no login</span>'
    have = [x for x in ('Physics', 'Chemistry', 'Mathematics') if any(q['s'] == x for q in data)]
    miss = [x for x in ('Physics', 'Chemistry', 'Mathematics') if x not in have]
    live, coming = ' + '.join(have), ' & '.join('Maths' if x == 'Mathematics' else x for x in miss)
    n, mx = len(data), sum(2 if q['s'] == 'Mathematics' else 1 for q in data)
    if not full:
        title = title.replace('(Free, PCM, 150 Qs, 200 Marks)', f'(Free, {live}, {n} Qs)').replace('(Free, PCM, 150 Qs)', f'(Free, {live}, {n} Qs)')
        desc = (f'Free MHT-CET {"PYQ" if pyq else "2027 most expected"} mock test — {live} live now: {n} questions'
                + (f' asked in MHT-CET {yr} (with date and shift)' if pyq else ' from the most-repeated topics')
                + f', 90 minutes, no negative marking, chapter- and topic-wise downloadable report. {coming} section is being added. No login, no phone number.')
        h1 = h1.replace('Full PCM Paper of Real PYQs', f'{live} PYQs (live) · {coming} coming').replace('Full PCM Paper', f'{live} (live) · {coming} coming')
        sub = (f'{live} is live: {n} questions, 90 minutes, each tagged with its exam date and shift, on the MHT-CET 2027 syllabus and chapter weightage. '
               f'{coming} is being added to make the full 150-question, 200-mark paper.')
        chips = chips.replace('<span>150 Qs · 200 marks</span>', f'<span>{live} · {n} Qs · 90 min</span>')
    if full:
        pattern = ('<div class="stats"><div class="stat"><div class="v">150</div><div class="l">Questions</div></div><div class="stat"><div class="v">200</div><div class="l">Marks</div></div>'
                   '<div class="stat"><div class="v">3 h</div><div class="l">90 + 90 minutes</div></div><div class="stat"><div class="v">0</div><div class="l">Negative marking</div></div></div>'
                   '<h2>Exam pattern (same as MHT-CET PCM)</h2><div style="overflow-x:auto"><table><tr><th>Section</th><th>Subjects</th><th>Questions</th><th>Marks</th><th>Time</th></tr>'
                   '<tr><td><b>1</b></td><td>Physics + Chemistry</td><td>50 + 50</td><td>1 each = 100</td><td>90 min</td></tr>'
                   '<tr><td><b>2</b></td><td>Mathematics</td><td>50</td><td>2 each = 100</td><td>90 min</td></tr></table></div>')
        ins = ('<li>Section 1 (Physics + Chemistry) runs for 90 minutes. When it ends, Mathematics opens automatically and you <b>cannot go back</b> to Section 1 — just like the real exam.</li>'
               '<li>You may finish Section 1 early and start Mathematics (the real exam makes you wait the full 90 minutes).</li>')
    else:
        pattern = (f'<div class="stats"><div class="stat"><div class="v">{n}</div><div class="l">{live} questions</div></div><div class="stat"><div class="v">{mx}</div><div class="l">Marks (1 each)</div></div>'
                   '<div class="stat"><div class="v">90 min</div><div class="l">Time</div></div><div class="stat"><div class="v">0</div><div class="l">Negative marking</div></div></div>'
                   f'<p class="free" style="background:var(--accs);color:#9a5b00">⏳ <b>{live} is live.</b> {coming} is being added to make the full MHT-CET paper: 150 questions, 200 marks, 90 + 90 minutes.</p>')
        ins = f'<li>The {live} section runs for 90 minutes and submits automatically when time is up.</li>'
    ins += ('<li>No negative marking — attempt every question.</li><li><b>Save &amp; Next</b> saves your answer. <b>Mark for Review</b> flags it; a marked question that has an answer is still evaluated.</li>'
            '<li>Use <b>A− / A+</b> for text size and <b>Dark</b> for dark mode. Your progress is saved if the page closes — reopen it to resume.</li>'
            '<li>After submitting you get a full report: chapter-wise and topic-wise analysis, what to practise next, and every solution. You can download the report.</li>')
    kw = ('MHT CET mock test, MHT CET PYQ mock test, MHT CET full mock test free, MHT CET 2027 mock test, MHT CET previous year question paper with solutions, '
          'MHT CET PCM mock test online, MHT CET most expected questions 2027, free MHT CET test no login')
    static = (f'<section class="card static"><h2>What this paper covers</h2><p class="mut sm">Chapter-wise number of questions (MHT-CET 2027 syllabus: '
              f'named Std XI chapters ≈20%, full Std XII ≈80%).</p><div style="overflow-x:auto"><table><tr><th>Chapter</th><th>Class</th><th>Qs</th></tr>{coverage(data)}</table></div></section>')
    ld = [{"@context": "https://schema.org", "@type": "Quiz", "name": T['name'], "url": canon, "description": desc, "educationalLevel": "Class 11–12",
           "isAccessibleForFree": True, "conditionsOfAccess": "Free. No login, no sign-up, no phone number.", "inLanguage": "en-IN",
           "about": ["MHT-CET", "Physics", "Chemistry", "Mathematics"], "numberOfQuestions": len(data),
           "provider": {"@type": "EducationalOrganization", "name": "MindSkyra Institute", "url": SITE + "/"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Tests", "item": SITE + "/tests/"},
              {"@type": "ListItem", "position": 3, "name": "MHT-CET", "item": SITE + "/mhtcet/"},
              {"@type": "ListItem", "position": 4, "name": T['name'], "item": canon}]}]
    rep = {'__TITLE__': E(title), '__DESC__': E(desc), '__KW__': kw, '__CANON__': canon, '__JSONLD__': json.dumps(ld, ensure_ascii=False),
           '__CRUMB__': E(T['short']), '__H1__': E(h1), '__SUB__': E(sub), '__CHIPS__': chips, '__NOTE__': E(note), '__STATIC__': static,
           '__KEY__': 'msk-cet-' + T['slug'], '__TESTNAME__': T['name'], '__PATTERN__': pattern, '__INS__': ins}
    page = tpl
    for a, b in rep.items(): page = page.replace(a, b)
    page = page.replace('/*__DATA__*/', js)
    return page

# ---------- hub pages: /mhtcet/ and /tests/ ----------
HUB_CSS = """
body{font-family:"Plus Jakarta Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:
 radial-gradient(900px 500px at 100% -10%,rgba(99,102,241,.10),transparent 60%),radial-gradient(800px 500px at -10% 30%,rgba(245,158,11,.08),transparent 60%),var(--bg)}
.top{background:rgba(11,22,52,.92);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);padding:12px 20px}
.top .brand{font-size:17px;letter-spacing:-.01em}.top a.x{font-weight:600;padding:6px 10px;border-radius:9px}.top a.x:hover{background:rgba(255,255,255,.1);color:#fff}
.wrap{max-width:1200px;padding:22px 16px 48px}
h1,h2,h3{letter-spacing:-.02em}
/* hero */
.hero{background:#0b1634;border-radius:26px;padding:clamp(26px,4.5vw,52px);isolation:isolate;box-shadow:0 24px 60px -24px rgba(30,27,75,.55)}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:
 radial-gradient(600px 340px at 88% 0%,rgba(249,115,22,.55),transparent 65%),
 radial-gradient(520px 380px at 70% 110%,rgba(236,72,153,.45),transparent 65%),
 radial-gradient(700px 420px at 0% 0%,rgba(59,130,246,.55),transparent 60%),
 linear-gradient(135deg,#0b1634,#312e81)}
.hero::after{right:-80px;top:auto;bottom:-120px;width:340px;height:340px;background:radial-gradient(circle,rgba(250,204,21,.22),transparent 70%)}
.hero h1{font-size:clamp(30px,5.2vw,54px);line-height:1.06;font-weight:800;margin:14px 0 14px;max-width:16ch}
.hero h1 em{font-style:normal;background:linear-gradient(90deg,#fde047,#fb923c 55%,#f472b6);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p.lead{font-size:clamp(15.5px,1.6vw,18px);max-width:60ch;opacity:.9}
.hero nav{font-size:13.5px}.hero nav a{color:#c7d2fe;text-decoration:none}.hero nav a:hover{color:#fff}
.kicker{display:inline-flex;gap:8px;align-items:center;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);padding:6px 12px 6px 8px;border-radius:999px;font-size:13px;font-weight:700;margin-top:14px}
.kicker b{background:#facc15;color:#1c1300;border-radius:999px;padding:2px 8px;font-size:11.5px;letter-spacing:.04em}
.cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px}
.cta a{display:inline-flex;align-items:center;gap:8px;padding:13px 20px;border-radius:14px;font-weight:800;font-size:15px;text-decoration:none;transition:transform .15s,box-shadow .15s}
.cta a:hover{transform:translateY(-2px)}
.cta .c1{background:linear-gradient(90deg,#facc15,#fb923c);color:#1c1300;box-shadow:0 10px 26px -8px rgba(251,146,60,.8)}
.cta .c2{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.28)}
.hstats{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:28px;max-width:720px}
.hstats div{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:16px;padding:12px 14px}
.hstats b{display:block;font-size:clamp(20px,2.6vw,28px);font-weight:800;line-height:1.1}.hstats span{font-size:12.5px;opacity:.8}
/* notices */
.notes{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px}
.note{display:flex;gap:12px;align-items:flex-start;border-radius:16px;padding:14px 16px;font-size:14.5px;border:1px solid}
.note i{font-style:normal;flex:none;width:34px;height:34px;border-radius:11px;display:grid;place-items:center;font-size:17px}
.note.g{background:#ecfdf5;border-color:#a7f3d0;color:#065f46}.note.g i{background:#d1fae5}
.note.y{background:#fffbeb;border-color:#fde68a;color:#92400e}.note.y i{background:#fef3c7}
html.dark .note.g{background:#062a1f;border-color:#065f46;color:#a7f3d0}html.dark .note.y{background:#2a1d05;border-color:#78350f;color:#fde68a}
html.dark .note.g i{background:#064e3b}html.dark .note.y i{background:#78350f}
.free{border-radius:16px;padding:14px 16px}
/* progress */
#prog{margin-top:16px;border-radius:18px;padding:16px 20px}
.bar{height:10px;background:var(--soft);border:1px solid var(--line)}.bar i{background:linear-gradient(90deg,#6366f1,#ec4899,#f59e0b)}
/* sections */
.sec{margin-top:40px}.sec>h2,.shead h2{font-size:clamp(22px,2.6vw,28px);font-weight:800;margin:0}.sec>h2{margin-bottom:16px}
.shead{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;flex-wrap:wrap;margin-bottom:16px}.shead p{margin:4px 0 0;color:var(--mut)}
.tg{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px}.tg.g2{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}.tg.g3{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}
/* test cards */
.tc{position:relative;display:flex;flex-direction:column;text-decoration:none;color:inherit;border:1px solid var(--line);border-radius:22px;padding:0;background:var(--card);overflow:hidden;transition:transform .18s,box-shadow .18s,border-color .18s}
.tc:hover{transform:translateY(-4px);box-shadow:0 22px 40px -18px rgba(30,27,75,.35);border-color:transparent}
.tc .band{position:relative;padding:18px 20px 16px;color:#fff;background:var(--g,linear-gradient(135deg,#2563eb,#7c3aed))}
.tc .band .no{position:absolute;right:14px;top:4px;font-size:64px;font-weight:800;opacity:.18;line-height:1}
.tc .band h3{color:#fff;font-size:19px;margin:10px 0 0;line-height:1.25;max-width:85%}
.tc .body{padding:16px 20px 18px;display:flex;flex-direction:column;flex:1}
.tc p{margin:0;color:var(--mut);font-size:14.5px}
.tc.pyq{--g:linear-gradient(135deg,#1d4ed8,#0891b2)}.tc.exp{--g:linear-gradient(135deg,#7c3aed,#db2777 60%,#f97316)}
.tc.ph{--g:linear-gradient(135deg,#2563eb,#4f46e5)}.tc.ch{--g:linear-gradient(135deg,#059669,#0d9488)}.tc.ma{--g:linear-gradient(135deg,#ea580c,#e11d48)}.tc.gd{--g:linear-gradient(135deg,#0f172a,#334155)}
.badge{display:inline-block;font-size:11px;font-weight:800;letter-spacing:.06em;padding:4px 10px;border-radius:999px;background:var(--accs);color:#9a5b00}
.band .badge{background:rgba(255,255,255,.2);color:#fff;backdrop-filter:blur(4px)}
.badge.b{background:rgba(37,99,235,.1);color:var(--pri)}.badge.g{background:var(--okb);color:var(--ok)}
.meta{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}.meta span{font-size:12px;font-weight:700;color:var(--ink);background:var(--soft);border:1px solid var(--line);border-radius:999px;padding:3px 10px}
.my{margin-top:14px;font-size:13px;color:var(--mut)}.my .bar{margin-top:6px;height:7px}
.go{margin-top:auto;padding-top:16px;font-weight:800;color:var(--pri);display:flex;align-items:center;gap:6px}
.tc .go::after{content:"→";transition:transform .18s}.tc:hover .go::after{transform:translateX(4px)}
.ex{border-left:0}.ex .band{--g:linear-gradient(135deg,var(--c,#1d4ed8),#0f172a)}
/* exam pattern */
.subj{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.sj{border-radius:20px;padding:20px;color:#fff;position:relative;overflow:hidden}
.sj .ic{font-size:28px}.sj h3{color:#fff;font-size:19px;margin:8px 0 2px}.sj p{margin:0;opacity:.9;font-size:14px}
.sj .sbig{display:flex;gap:16px;margin-top:14px}.sj .sbig b{color:#fff;font-size:26px;font-weight:800;display:block;line-height:1}.sj .sbig span{font-size:12px;opacity:.85}
.sj.ph{background:linear-gradient(135deg,#2563eb,#4f46e5)}.sj.ch{background:linear-gradient(135deg,#059669,#0d9488)}.sj.ma{background:linear-gradient(135deg,#ea580c,#e11d48)}
.sj .tag{position:absolute;right:14px;top:14px;font-size:11.5px;font-weight:800;background:rgba(255,255,255,.2);padding:3px 9px;border-radius:999px}
.flow{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:14px;color:var(--mut);font-size:14px}
.flow b{color:var(--ink)}
/* faq */
details.fq{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:4px 18px;margin:10px 0}
details.fq summary{cursor:pointer;font-weight:800;padding:12px 0;list-style:none;display:flex;justify-content:space-between;gap:10px}
details.fq summary::-webkit-details-marker{display:none}details.fq summary::after{content:"+";font-size:20px;color:var(--pri)}details.fq[open] summary::after{content:"–"}
details.fq p{margin:0 0 14px;color:var(--mut)}
footer{margin-top:20px;border-top:1px solid var(--line);padding:28px 16px}
@media(max-width:760px){.notes,.subj{grid-template-columns:1fr}.hstats{grid-template-columns:repeat(2,1fr)}.top a.x{display:none}}
"""
def shell(title, desc, canon, kw, ld, body, crumb_html):
    tpl = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
    css = tpl[tpl.index('<style>') + 7: tpl.index('</style>')]
    extra = HUB_CSS
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><meta name="keywords" content="{kw}"><meta name="robots" content="index,follow,max-snippet:-1">
<link rel="canonical" href="{canon}"><meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="MindSkyra Institute"><meta property="og:image" content="{SITE}/assets/og-cover.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0b2a5b">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>try{{if(localStorage.getItem('msk-cet-dark')==='1')document.documentElement.classList.add('dark')}}catch(e){{}}</script>
<style>{css}{extra}</style></head><body>
<header class="top"><a class="brand" href="/">MindSkyra <span>Tests</span></a><span class="sp"></span><a class="x" href="/tests/">All tests</a><a class="x" href="/free-library.html">Study resources</a><button class="ib" id="dk">Dark</button></header>
<main class="wrap">{body}</main>
<footer>© MindSkyra Institute, Uttam Nagar, Pune · <a href="/">Home</a> · <a href="/tests/">Tests</a> · <a href="/free-library.html">Free study resources</a><br>100% free · no login · no sign-up · no phone number</footer>
<script>document.getElementById('dk').onclick=()=>{{const on=document.documentElement.classList.toggle('dark');try{{localStorage.setItem('msk-cet-dark',on?'1':'0')}}catch(e){{}}}};
(function(){{let H=[];try{{H=JSON.parse(localStorage.getItem('msk-cet-history')||'[]')}}catch(e){{}}
document.querySelectorAll('[data-test]').forEach(el=>{{const h=H.filter(x=>x.test===el.dataset.test);if(!h.length)return;const best=Math.max(...h.map(x=>x.score)),mx=h[0].max;
 el.innerHTML=`Your best: <b>${{best}} / ${{mx}}</b> · ${{h.length}} attempt${{h.length>1?'s':''}}<div class="bar"><i style="width:${{best/mx*100}}%"></i></div>`}});
const done=new Set(H.map(x=>x.test)),tot=document.querySelectorAll('[data-test]').length,pe=document.getElementById('prog');
if(pe&&tot){{const n=[...document.querySelectorAll('[data-test]')].filter(e=>done.has(e.dataset.test)).length;pe.innerHTML=`<b>Your progress:</b> ${{n}} of ${{tot}} MHT-CET mock tests attempted<div class="bar" style="margin-top:6px"><i style="width:${{n/tot*100}}%"></i></div>`}}}})();</script>
<script src="/visitors.js" async></script></body></html>"""

def build_hubs(summary, avail):
    full = len(avail) == 3
    cards = {True: '', False: ''}; cnt = Counter()
    for T, data in sorted(summary, key=lambda z: z[0]['mode'] == 'pyq'):
        pyq = T['mode'] == 'pyq'; cnt[pyq] += 1
        yrs = sorted({q['y'] for q in data if q['y']})
        n = len(data); mx = sum(2 if q['s'] == 'Mathematics' else 1 for q in data); tfull = len({q['s'] for q in data}) == 3
        what = (f'Only real PYQs from MHT-CET {yrs[0]}–{yrs[-1]}, each tagged with its shift.' if pyq else
                'Full PCM paper on the topics MHT-CET repeated most in 2020–2026 (analysis of 6 years of PYQs).')
        cards[pyq] += (f'<a class="tc {"pyq" if pyq else "exp"}" href="/mhtcet/{T["slug"]}.html"><div class="band"><span class="no">0{cnt[pyq]}</span>'
                  f'<span class="badge">{"PYQ PAPER" if pyq else "2027 MOST EXPECTED"}</span><h3>{E(T["name"])}</h3></div>'
                  f'<div class="body"><p>{what}</p><div class="meta"><span>{n} Qs</span><span>{mx} marks</span><span>{"3 h · PCM" if tfull else "90 min · " + " + ".join(x for x in ("Physics", "Chemistry", "Mathematics") if any(q["s"] == x for q in data))}</span><span>No negative</span></div>'
                  f'<div class="my" data-test="{E(T["name"])}">Not attempted yet</div><span class="go">Start test</span></div></a>')
    first_exp = next((T['slug'] for T, _ in summary if T['mode'] == 'exp'), None)
    first_pyq = next((T['slug'] for T, _ in summary if T['mode'] == 'pyq'), None)
    canon = SITE + '/mhtcet/'
    title = 'Free MHT-CET Mock Tests 2027 (PCM) – 3 PYQ Papers + 2 Most Expected Papers | No Login | MindSkyra'
    desc = ('Free MHT-CET PCM full mock tests: 3 papers of real MHT-CET PYQs (2020–2026, with shift) and 2 most-expected papers for MHT-CET 2027. '
            '150 Qs, 200 marks, 90 + 90 min, no negative marking, chapter- and topic-wise downloadable report. No login, no phone number.')
    nfull = sum(1 for _, d in summary if len({q['s'] for q in d}) == 3)
    full = nfull == len(summary)
    _p = [d for T, d in summary if T['mode'] == 'pyq']
    pyq_live = ' + '.join(x for x in ('Physics', 'Chemistry', 'Mathematics') if _p and any(q['s'] == x for q in _p[0]))
    pyq_n = len(_p[0]) if _p else 0
    live = '' if full else (f'<div class="note y"><i>⏳</i><div><b>{nfull} full PCM papers are live</b> (150 Qs · 200 marks · 3 h). '
                            f'The PYQ papers have {pyq_live} live ({pyq_n} real PYQs each); real Maths PYQs are being added.</div></div>')
    cta = ((f'<a class="c1" href="/mhtcet/{first_exp}.html">Start a full mock test →</a>' if first_exp else '')
           + (f'<a class="c2" href="/mhtcet/{first_pyq}.html">Try a PYQ paper</a>' if first_pyq else ''))
    lib = lambda cls, href, badge, h, p, go: (f'<a class="tc {cls}" href="{href}"><div class="band"><span class="badge">{badge}</span><h3>{h}</h3></div>'
                                              f'<div class="body"><p>{p}</p><span class="go">{go}</span></div></a>')
    body = f"""<section class="hero"><nav><a href="/">Home</a> › <a href="/tests/">Tests</a> › MHT-CET</nav>
<div class="kicker"><b>FREE</b> No login · no phone number · no OTP</div>
<h1>Crack MHT-CET 2027 with <em>real-pattern</em> mock tests</h1>
<p class="lead">Physics + Chemistry (90 min), then Maths (90 min) — exactly like the real exam. Get a chapter- and topic-wise report after every test, and download it.</p>
<div class="cta">{cta}</div>
<div class="hstats"><div><b>150</b><span>questions</span></div><div><b>200</b><span>marks</span></div><div><b>3 h</b><span>90 + 90 min</span></div><div><b>0</b><span>negative marking</span></div></div></section>
<div class="notes"><div class="note g"><i>✅</i><div><b>Really free.</b> No login, no sign-up, no phone number, no OTP. Scores are saved only on your device.</div></div>{live or '<div class="note y"><i>📊</i><div><b>Downloadable report.</b> Chapter-wise and topic-wise analysis plus what to practise next, after every test.</div></div>'}</div>
<div class="card" id="prog"><b>Your progress:</b> 0 of 5 MHT-CET mock tests attempted<div class="bar" style="margin-top:8px"><i style="width:0%"></i></div></div>
<section class="sec"><div class="shead"><div><h2>2027 most expected papers</h2><p>Full PCM papers on the topics MHT-CET repeats most.</p></div></div><div class="tg g2">{cards[False]}</div></section>
<section class="sec"><div class="shead"><div><h2>PYQ papers</h2><p>Only real MHT-CET 2020–2026 questions, tagged with their shift.</p></div></div><div class="tg g3">{cards[True]}</div></section>
<section class="sec"><div class="shead"><div><h2>Exam pattern — MHT-CET PCM 2027</h2><p>No negative marking. Std XI named chapters ≈20%, full Std XII ≈80%.</p></div></div>
<div class="subj"><div class="sj ph"><span class="tag">Section 1</span><div class="ic">⚛️</div><h3>Physics</h3><p>1 mark each</p><div class="sbig"><div><b>50</b><span>questions</span></div><div><b>50</b><span>marks</span></div></div></div>
<div class="sj ch"><span class="tag">Section 1</span><div class="ic">🧪</div><h3>Chemistry</h3><p>1 mark each</p><div class="sbig"><div><b>50</b><span>questions</span></div><div><b>50</b><span>marks</span></div></div></div>
<div class="sj ma"><span class="tag">Section 2</span><div class="ic">📐</div><h3>Mathematics</h3><p>2 marks each</p><div class="sbig"><div><b>50</b><span>questions</span></div><div><b>100</b><span>marks</span></div></div></div></div>
<div class="flow"><b>Section 1:</b> Physics + Chemistry · 90 min <span>→</span> <b>Section 2:</b> Maths · 90 min (you can't go back to Section 1)</div></section>
<section class="sec"><div class="shead"><div><h2>Practise chapter by chapter</h2><p>Notes, formulas and solved MHT-CET PYQs.</p></div></div><div class="tg">
{lib('ph', '/free-library/hsc-class-12-pcm.html', 'FREE LIBRARY', 'Class 12 PCM — notes &amp; PYQs', 'Formulas and solved MHT-CET PYQs for every chapter.', 'Open')}
{lib('ch', '/free-library/hsc-class-11-pcm.html', 'FREE LIBRARY', 'Class 11 PCM — notes &amp; PYQs', 'The Std XI chapters that come in MHT-CET.', 'Open')}
{lib('ma', '/mhtcet.html', 'GUIDE', 'MHT-CET syllabus &amp; strategy', 'Chapter weightage and a study plan.', 'Read')}</div></section>"""
    faqs = [("Are these MHT-CET mock tests free?", "Yes. All five full mock tests are 100% free — no login, no sign-up, no phone number and no OTP."),
            ("Are the PYQ papers made of real MHT-CET questions?", "Yes. PYQ Mock Tests 1–3 contain only questions asked in MHT-CET 2020–2026, each tagged with its exam date and shift. MHT-CET papers are not published officially, so questions are rebuilt from student-reported papers and checked by our teachers."),
            ("What does “most expected 2027” mean?", "These papers use the topics MHT-CET has asked most often in recent shifts, on the official 2027 syllabus and chapter weightage. Nobody knows the real 2027 paper; these are high-probability practice papers."),
            ("Can I download my result?", "Yes. After submitting, tap “Download report (PDF)” or “Save report file”. The report has chapter-wise and topic-wise analysis and the topics you should practise next.")]
    body += '<section class="sec"><div class="shead"><div><h2>FAQs</h2></div></div>' + ''.join(f'<details class="fq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs) + '</section>'
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "MHT-CET Mock Tests", "url": canon, "description": desc, "isAccessibleForFree": True,
           "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{SITE}/mhtcet/{T["slug"]}.html', "name": T['name']} for i, (T, _) in enumerate(summary)]}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
           {"@type": "ListItem", "position": 2, "name": "Tests", "item": SITE + "/tests/"}, {"@type": "ListItem", "position": 3, "name": "MHT-CET", "item": canon}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    if not full:
        title = 'Free MHT-CET Full Mock Tests 2027 (PCM, 200 Marks) – 2 Full Papers + 3 PYQ Papers | No Login | MindSkyra'
        desc = ('Free MHT-CET 2027 full mock tests: 2 full PCM papers (150 Qs, 200 marks, 90 + 90 min, no negative marking) built on 6 years of PYQ analysis, '
                f'plus 3 papers of real MHT-CET {pyq_live} PYQs (2020–2026). Chapter- and topic-wise downloadable report. No login, no phone number.')
        ld[0]['description'] = desc
    kw = 'MHT CET mock test, MHT CET mock test free, MHT CET 2027 mock test, MHT CET PYQ mock test, MHT CET full mock test PCM, MHT CET previous year papers with solutions, MHT CET most expected questions 2027, MHT CET test series free no login'
    open(os.path.join(ROOT, 'mhtcet', 'index.html'), 'w', encoding='utf-8').write(shell(title, desc, canon, kw, ld, body, ''))
    print('/mhtcet/ hub')

    # /tests/ — every exam in one place
    canon = SITE + '/tests/'
    title = 'Free Mock Tests – MHT-CET, JEE Main & NEET (PYQ Papers, No Login) | MindSkyra'
    desc = 'All free MindSkyra mock tests in one place: MHT-CET PCM full mock tests, JEE Main mock & PYQ tests, NEET PYQ mock test and 2027 most expected questions. No login, no phone number.'
    ex = lambda c, href, badge, h, p, meta: (f'<a class="tc ex" style="--c:{c}" href="{href}"><div class="band"><span class="badge">{badge}</span><h3>{h}</h3></div>'
                                             f'<div class="body"><p>{p}</p><div class="meta">{"".join(f"<span>{m}</span>" for m in meta)}</div><span class="go">Open</span></div></a>')
    body = f"""<section class="hero"><nav><a href="/">Home</a> › Tests</nav><h1>Free <em>mock tests</em> that feel like the real exam</h1>
<p class="lead">Full-length papers on the real exam pattern, built from previous year questions — with timer, instant score, chapter-wise report and step-by-step solutions.</p>
<div class="chips"><span>MHT-CET</span><span>JEE Main</span><span>NEET</span><span>Free · no login</span></div></section>
<div class="notes"><div class="note g"><i>✅</i><div><b>Really free.</b> No login, no sign-up, no phone number, no OTP, no Google account.</div></div><div class="note y"><i>📊</i><div><b>Instant report.</b> Score, chapter-wise analysis and step-by-step solutions after every test.</div></div></div>
<section class="sec"><h2>MHT-CET (PCM)</h2><div class="tg">
{ex('#1d4ed8','/mhtcet/','NEW · 2 FULL PCM PAPERS','MHT-CET Mock Tests 2027','2 full PCM papers (150 Qs, 200 marks) on 6 years of PYQ analysis + 3 full PCM PYQ papers (real Physics, Chemistry and Maths PYQs, 2020–2026). Downloadable chapter-wise report.',['150 Qs','200 marks','No negative'])}
{ex('#0f766e','/free-library/hsc-class-12-pcm.html','CHAPTER-WISE','MHT-CET chapter-wise PYQs','Practise any chapter with solved MHT-CET PYQs — Class 12 and Class 11.',['Free library'])}</div></section>
<section class="sec"><h2>JEE Main</h2><div class="tg">
{ex('#5b21b6','/jee-main/pyq-mock-test-2.html','PYQ PAPER','JEE Main PYQ Mock Test','75 real JEE Main 2021–2026 questions, NTA pattern.',['75 Qs','300 marks','3 h'])}
{ex('#6d28d9','/jee-main/mock-test-1.html','FULL MOCK','JEE Main 2027 Mock Test','Full-length paper on the 2027 syllabus.',['75 Qs','300 marks','3 h'])}
{ex('#b45309','/jee-main/most-expected-questions-2027.html','2027','JEE Main 2027 most expected questions','High-weightage chapter questions with solutions.',['Read online'])}</div></section>
<section class="sec"><h2>NEET</h2><div class="tg">
{ex('#047857','/neet/pyq-mock-test-1.html','PYQ PAPER','NEET PYQ Mock Test','180 real NEET 2020–2026 questions.',['180 Qs','720 marks','3 h'])}
{ex('#059669','/neet/most-expected-questions-2027.html','2027','NEET 2027 most expected questions','High-yield chapter PYQs with solutions.',['Read online'])}</div></section>
<section class="sec"><h2>Study by class</h2><div class="tg">
<a class="tc gd" href="/free-library/hsc-class-12-pcm.html"><div class="band"><span class="badge">CLASS 12</span><h3>Class 12 Science (PCM)</h3></div><div class="body"><p>Physics · Chemistry · Maths — notes &amp; PYQs</p><span class="go">Open</span></div></a>
<a class="tc gd" href="/free-library/hsc-class-11-pcm.html"><div class="band"><span class="badge">CLASS 11</span><h3>Class 11 Science (PCM)</h3></div><div class="body"><p>Physics · Chemistry · Maths — notes &amp; PYQs</p><span class="go">Open</span></div></a>
<a class="tc gd" href="/free-library.html"><div class="band"><span class="badge">ALL CLASSES</span><h3>Free study resources</h3></div><div class="body"><p>Class 11 &amp; 12 — every subject in one place.</p><span class="go">Open</span></div></a></div></section>"""
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "MindSkyra Free Mock Tests", "url": canon, "description": desc, "isAccessibleForFree": True},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Tests", "item": canon}]}]
    kw = 'free mock test, MHT CET mock test free, JEE Main mock test free, NEET mock test free, free mock test without login, PYQ mock test'
    os.makedirs(os.path.join(ROOT, 'tests'), exist_ok=True)
    open(os.path.join(ROOT, 'tests', 'index.html'), 'w', encoding='utf-8').write(shell(title, desc, canon, kw, ld, body, ''))
    print('/tests/ hub')

if __name__ == '__main__':
    build_hubs(*build())
