#!/usr/bin/env python3
"""
Board question bank — static page generator
  library-src/board-src/<subject>/<NN>.txt  ->  /12th/index.html, /12th/<subject>/index.html, /12th/<subject>/<chapter>.html
                                                /12th/<subject>/most-expected-questions-2027.html and /12th/<subject>/repeated-questions.html
  Path for students:  Free Study Resources -> Class 12 Board Hacks -> subject -> 3 boxes (most expected, repeated, papers to practise) + chapters
  Look: free-library/glass.css · behaviour: free-library/glass.js (all 12th pages) and board-hub.js (search + admin PDFs on /12th/)

One question:   @<type> <marks>|<exam codes>|<question>      type 1 = one mark, 2 = short answer, 3 = derivation / long, 4 = numerical
Then the answer, one paragraph per line. "- " = list item, $..$ and $$..$$ = maths, **..** = bold, [[name]] = diagram from figures.py
Exam codes: F26 = February 2026, J25 = the June / July 2025 supplementary paper, M22 = March 2022. Leave empty for an extra practice question.

Run:  python3 library-src/board-src/build_board.py     (sitemap.xml is updated here too)
      python3 library-src/board-src/build_share.py     after any change to questions or answers: chapter PDFs and share pictures
"""
import datetime, html, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, HERE)
from figures import F as FIG, CALL
SITE = 'https://www.mindskyra.com'; LOCAL = '/coaching-classes-uttam-nagar-pune.html'; STATE = '/best-coaching-institute-maharashtra.html'; E = html.escape; TODAY = datetime.date.today().isoformat()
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
CHEV = '<svg class="v" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'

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

WA = '917058623898'; LOGIN = '/login.html?role=student'
def ico(d, w=2): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I = {'left': ico('<path d="M19 12H5m6-6-6 6 6 6"/>', 2.4), 'repeat': ico('<path d="M4 11a8 8 0 0 1 14-4.500L20 8.500M20 4v4.500h-4.500M20 13a8 8 0 0 1-14 4.500L4 15.500M4 20v-4.500h4.500"/>', 2.1), 'free': ico('<path d="M12 6.500C10 5 7 4.500 3.500 5v13.500c3.500-.5 6.500 0 8.500 1.500 2-1.500 5-2 8.500-1.500V5C17 4.500 14 5 12 6.500zM12 6.500V20"/>'), 'home': ico('<path d="M3.5 11 12 4l8.5 7M6 9.5V20h12V9.5M10 20v-5.5h4V20"/>'), 'arrow': ico('<path d="M5 12h14m-6-6 6 6-6 6"/>', 2.4), 'right': ico('<path d="m9 5 7 7-7 7"/>', 2.6).replace('<svg', '<svg class="arr"'),
     'search': ico('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/>', 2.2), 'dl': ico('<path d="M12 3v12m-5-5 5 5 5-5M4 20h16"/>', 2.3), 'link': ico('<path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3A4.5 4.5 0 0 0 13 4.600l-1 1M14 10a4.5 4.5 0 0 0-6.4 0l-3 3A4.5 4.5 0 0 0 11 19.400l1-1"/>'),
     'ig': ico('<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17 7h.01"/>', 2.1), 'user': ico('<circle cx="12" cy="8" r="4"/><path d="M4.5 20.5c1-4 4-6 7.5-6s6.5 2 7.5 6"/>', 2.1), 'share': ico('<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="5.5" r="2.5"/><circle cx="18" cy="18.5" r="2.5"/><path d="m8.3 10.9 7.4-4.200M8.3 13.100l7.4 4.2"/>'),
     'star': ico('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4"/><path d="M12 12h.01"/>', 2.1), 'papers': ico('<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5M9 13h6M9 17h4"/>'),
     'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.100L2 22l5-1.300A10 10 0 1 0 12 2zm5.3 14.200c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.900s.7-2 1-2.300c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.100c.1.2.1.3 0 .5l-.3.5-.4.400c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3.1.1.1.6-.1 1.200z"/></svg>',
     'maths': ico('<rect x="5" y="3" width="14" height="18" rx="3"/><path d="M8.5 7.5h7M8.5 12h.01M12 12h.01M15.5 12h.01M8.5 16h.01M12 16h.01M15.5 16h.01"/>', 2.1), 'physics': ico('<circle cx="12" cy="12" r="1.5"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(120 12 12)"/>', 1.8), 'chemistry': ico('<path d="M9 3h6M10 3v5.5L4.8 18.300A1.8 1.8 0 0 0 6.4 21h11.200a1.8 1.8 0 0 0 1.6-2.700L14 8.5V3M7.5 14.5h9"/>', 1.9)}
# one small line drawing per chapter, in textbook order
GLYPH = {'physics': ['<circle cx="12" cy="12" r="2.5"/><path d="M20 12a8 8 0 1 1-2.5-5.800M18 2.5v4h-4"/>', '<path d="M12 3s6.5 6.8 6.5 11.300a6.5 6.5 0 0 1-13 0C5.5 9.8 12 3 12 3z"/><path d="M9 14.5a3 3 0 0 0 3 3"/>', '<circle cx="7" cy="8" r="2.5"/><circle cx="17" cy="6" r="2"/><circle cx="15.5" cy="16.5" r="3"/><circle cx="6" cy="18" r="1.8"/><path d="m10 10 2.5 3M15 7.5l-3 1"/>', '<path d="M10 14V5a2.5 2.5 0 0 1 5 0v9a4.5 4.5 0 1 1-5 0zM12.5 9v8"/><path d="M18 5h2M18 9h2"/>',
    '<path d="M5 3h14M12 3l5 12"/><circle cx="18" cy="17.5" r="2.8"/><path d="M4 18c2 2 5 3 8 3" stroke-dasharray="2 3"/>', '<path d="M2.5 9c2.4-6 4.8-6 7 0s4.7 6 7 0 3.5-5 5-4"/><path d="M2.5 17c1.6-3 3.2-3 4.8 0s3.2 3 4.8 0 3.2-3 4.8 0 3.2 3 4.6 0"/>', '<path d="M4 3v5M4 11v2M4 16v5"/><path d="M8 7a6 6 0 0 1 0 10M12 4.5a10 10 0 0 1 0 15M16 2.5a14 14 0 0 1 0 19"/>', '<circle cx="7" cy="12" r="4.5"/><circle cx="17.5" cy="12" r="4"/><path d="M5 12h4M7 10v4M15.8 12h3.4"/>', '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>',
    '<circle cx="12" cy="12" r="2"/><path d="M17 12a5 5 0 1 1-2-4M21 12a9 9 0 1 1-3.5-7.1"/>', '<path d="M5 4v8a7 7 0 0 0 14 0V4h-4.5v8a2.5 2.5 0 0 1-5 0V4zM5 8.5h4.5M14.5 8.5H19"/>', '<path d="M2 15h3c0-9 4-9 4 0 0-9 4-9 4 0 0-9 4-9 4 0h5M12 19.5h7m-2-2 2 2-2 2"/>', '<circle cx="12" cy="12" r="9"/><path d="M6.5 12c1.8-5 3.7-5 5.5 0s3.7 5 5.5 0"/>', '<path d="M2 8c1.3-3 2.6-3 4 0s2.7 3 4 0 2.6-3 4 0"/><path d="M4 20h16M15 12l3 5m.5-3.5L18 17l-3.5-.5"/><circle cx="20" cy="8" r="1.5"/>', '<circle cx="12" cy="12" r="1.5"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(35 12 12)"/><ellipse cx="12" cy="12" rx="9.5" ry="3.8" transform="rotate(-35 12 12)"/>', '<path d="M2 12h6M16 12h6M8 6v12l8-6zM16 6v12"/>'],
  'chemistry': ['<path d="M12 2.5 20 7v10l-8 4.5L4 17V7zM4 7l8 4.5L20 7M12 11.5v10"/>', '<path d="M6 3h12M7 3v15a3 3 0 0 0 3 3h4a3 3 0 0 0 3-3V3M7 11h10M10 15h.01M14 17h.01"/>', '<path d="M4 9h16l-4-4M20 15H4l4 4"/>', '<path d="M12 2.5c1 4 5.5 6 5.5 11a5.5 5.5 0 0 1-11 0c0-2 1-3.5 2-4.5.5 1.5 1.5 2 2 2 .8-3-.5-5 1.5-8.5z"/>', '<path d="M3 9v11h18V9M8 5v11M16 5v11M8 5c2-3 6-3 8 0M3 13h18"/>', '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 9.5v4l2.5 2M9.5 2.5h5M12 2.5V6"/>', '<path d="M4 4h5v16H4zM9 9h11v11H9M14.5 4v16M4 9h5M9 14.5h11M4 14.5h5"/>', '<path d="M3 8h18v9H3zM7.5 8v9M12 8v9M16.5 8v9M3 12.5h18M3 21h18M8 4h8"/>',
    '<circle cx="12" cy="12" r="2.5"/><circle cx="12" cy="3.5" r="1.5"/><circle cx="12" cy="20.5" r="1.5"/><circle cx="4.5" cy="8" r="1.5"/><circle cx="19.5" cy="8" r="1.5"/><circle cx="4.5" cy="16" r="1.5"/><circle cx="19.5" cy="16" r="1.5"/><path d="M12 5v4.5M12 14.5V19M6 8.800l3.7 2M18 8.800l-3.7 2M6 15.200l3.7-2M18 15.200l-3.7-2"/>', '<path d="M10 7.5 16 11v6.5L10 21l-6-3.5V11zM16 11l3-2.5"/><circle cx="20.5" cy="6.5" r="2"/>', '<path d="M10 6.5 16 10v6.5L10 20l-6-3.5V10zM10 9.5 6.8 11.300v3.800M16 10l3-2"/><circle cx="20.5" cy="6.5" r="1.8"/>', '<path d="m3 18 6-4 6 4M8 14V6.5M10.5 14V6.5M15 18l5-3"/><circle cx="9.2" cy="4" r="1.8"/>', '<circle cx="12" cy="10" r="3"/><path d="M12 7V2.5M9.5 12 5 16.5M14.5 12l4.5 4.5"/><circle cx="4" cy="18" r="1.5"/><circle cx="20" cy="18" r="1.5"/>', '<path d="M7 2.5c0 7 10 7 10 13v6M17 2.5c0 7-10 7-10 13v6M8.5 6h7M8.5 18h7M10 9.5h4M10 14h4"/>', '<rect x="2.5" y="9" width="8" height="6" rx="3"/><rect x="13.5" y="9" width="8" height="6" rx="3"/><path d="M8 12h8"/>', '<path d="M5 19C4 9.5 10 4 20.5 4c0 10.5-6 16-15.5 15z"/><path d="M3.5 21C6 15 9.5 12 14 10"/>'],
  'maths': ['<circle cx="9" cy="12" r="6"/><circle cx="15" cy="12" r="6"/>', '<path d="M7 3H4v18h3M17 3h3v18h-3M9 8h.01M15 8h.01M9 16h.01M15 16h.01M12 12h.01"/>', '<path d="M4 20h16V5zM16.5 20v-3.5H20M8 20a5 5 0 0 0-1.300-3"/>', '<path d="M4 3l16 18M20 3 4 21M2 12h20" />', '<path d="M4 20 19 5m0 0h-6m6 0v6M4 20h13"/>', '<path d="M2 16 8 8h14l-6 8zM12 2v10M12 16v6"/>', '<path d="M4 3v17h17M4 8l6 3 4 9M8 4l12 11"/>', '<path d="M3 20C9 20 8 6 21 5M6 20 20 9"/><circle cx="12.5" cy="14" r="1.5"/>', '<path d="M3 20c3 0 4-13 8-13s4 8 10 8M7 7h8"/>', '<path d="M16 5c0-3-4-3-4 1v12c0 4-4 4-4 1"/>', '<path d="M14 6c0-3-4-3-4 1v10c0 4-4 4-4 1M16 4h3M14 20h3"/>', '<path d="M3 4v16h18M5 17c3-11 8-11 14-1M9 20v-9M12.5 20V9.5M16 20v-8"/>', '<path d="M3 12c3-7 6-7 9 0s6 7 9 0M12 3v18M3 21h18"/>', '<path d="M4 20V12M9 20V6M14 20V9M19 20v-6M2.5 20h19"/>', '<circle cx="12" cy="4" r="1.5"/><circle cx="8" cy="11" r="1.5"/><circle cx="16" cy="11" r="1.5"/><circle cx="4" cy="19" r="1.5"/><circle cx="12" cy="19" r="1.5"/><circle cx="20" cy="19" r="1.5"/><path d="m11 5.5-2.200 4M13 5.5l2.200 4M7 12.5l-2.200 5M9 12.5l2.200 5M15 12.5l-2.200 5M17 12.5l2.200 5"/>']}
X = EXAM
def years(y, ex=None): return ', '.join((ex or X)[c] for c in y)

# ---------- answers as points ----------
ABB = {'e.g', 'i.e', 'vs', 'fig', 'no', 'conc', 'dil', 'aq', 'approx', 'eq', 'etc', 'temp'}
def sentences(t):
    out, buf, math, bold, i = [], '', False, False, 0
    while i < len(t):
        if t.startswith('**', i): bold = not bold; buf += '**'; i += 2; continue
        c = t[i]; buf += c; i += 1
        if c == '$': math = not math
        if c in '.?' and not math:
            j = i + 2 if t.startswith('**', i) and bold else i
            if t[j:j+1] == ' ' and (j > i or not bold) and re.match(r'(\*\*)?[A-Z$]', t[j+1:]):
                word = re.split(r'[\s(]', buf[:-1])[-1].lower()
                if word in ABB or re.fullmatch(r'[a-z]|\d+', word): continue
                buf += t[i:j]; bold = False if j > i else bold; out.append(buf.strip()); buf = ''; i = j + 1
    if buf.strip(): out.append(buf.strip())
    return out
fmt = lambda t: EQ(re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', PU(t)))
def para(t, solo=False):   # a long paragraph becomes a label and short points
    s = sentences(t); m = re.match(r'(\*\*[^*]+:\*\*) (.+)', t, re.S)
    if len(s) < 3: return f'<p>{fmt(t)}</p>'
    if m:
        s = sentences(m[2])
        return f'<p>{fmt(m[1])}</p><ul class="in">' + ''.join(f'<li>{fmt(x[0].upper() + x[1:])}</li>' for x in s) + '</ul>'
    return '<ul class="in">' + ''.join(f'<li>{fmt(x)}</li>' for x in s) + '</ul>'
def points(lines, k):
    if k == '1': return '<div class="key">' + body(lines) + '</div>'
    blocks, step = [], None      # blocks: ['step', html, has_eq, has_text] or ['raw', html]
    paras = [l for l in lines if not l.startswith(('- ', '[[', '<table', '$$'))]
    if k == '2' and len(lines) == 1 and paras and len(sentences(lines[0])) > 1:
        return '<ul class="pts">' + ''.join(f'<li><p>{fmt(x)}</p></li>' for x in sentences(lines[0])) + '</ul>'
    li = []
    def flush():
        nonlocal li, step
        if not li: return
        h = [fmt(x) for x in li]; li = []
        if step: step[1] += '<ul class="in">' + ''.join(f'<li>{x}</li>' for x in h) + '</ul>'; step[2] = True
        else: blocks.extend(['step', f'<p>{x}</p>', False, True] for x in h)
    for n, l in enumerate(lines):
        if l.startswith('- '): li.append(l[2:]); continue
        flush()
        if l.startswith('[[') or l.startswith('<table'): blocks.append(['raw', body([l]).replace('class="bq-tw"', 'class="tw"')]); step = None
        elif l.startswith('$$') and l.endswith('$$') and l.count('$$') == 2:
            if step and not (k == '4' and step[2]): step[1] += l; step[2] = True
            else: step = ['step', l, True, False]; blocks.append(step)
        elif k == '4' and n == len(lines) - 1 and n and l.startswith('**') and l.endswith('**') and not re.match(r'\*\*\(', l): blocks.append(['raw', f'<div class="key"><p>{fmt(l)}</p></div>']); step = None
        elif step and re.match(r'[a-z]|\$=', l): step[1] += f'<p>{fmt(l)}</p>'
        else: step = ['step', para(l), False, True]; blocks.append(step)
    flush()
    n = sum(b[0] == 'step' for b in blocks); out, op = '', False
    own = any(re.match(r'<p>(<span class="eq">)?<b>\(?[0-9ivxabc]+[.)]', b[1]) for b in blocks if b[0] == 'step')   # the answer has its own numbering
    ol = k in '34' and not own
    if n < 2: return ''.join(b[1] for b in blocks)
    for b in blocks:
        if b[0] == 'step':
            if not op: out += '<ol class="steps">' if ol else '<ul class="pts">'; op = True
            out += f'<li>{b[1]}</li>'
        else:
            if op: out += '</ol>' if ol else '</ul>'; op = False
            out += b[1]
    return out + (('</ol>' if ol else '</ul>') if op else '')
def text_answer(lines):   # plain text for structured data; None when the answer needs formulas, diagrams or tables
    t = ' '.join(l[2:] if l.startswith('- ') else l for l in lines)
    return None if re.search(r'\$|\[\[|<', t) else t.replace('**', '')

# ---------- data ----------
def load():
    data = {}
    for sid, S in SUBJECTS.items():
        chs = []
        for i, (title, slug, mk, mko) in enumerate(S['chapters']):
            qs = parse(os.path.join(HERE, sid, f'{i+1:02d}.txt'))
            r = katex([esc_q(q['q']) for q in qs] + [points(q['a'], q['k']) for q in qs])
            for j, q in enumerate(qs): q.update(id=f'q{j+1}', qh=r[j], ah=r[len(qs) + j], no=j + 1)
            rep = sorted([q for q in qs if len(q['y']) > 1 and q['k'] != '1'], key=lambda q: (-len(q['y']), -q['m'], q['no']))
            if len(rep) < 4: rep += [q for q in sorted(qs, key=lambda q: (-q['m'], q['no'])) if q not in rep and q['k'] in ('34' if 'kind' in S else '3') and q['y']][:4 - len(rep)]
            for q in rep[:7]: q['x'] = 1
            chs.append(dict(i=i, t=title, slug=slug, mk=mk, mko=mko, qs=qs, rep=rep[:7], url=f'/12th/{sid}/{slug}.html', g=ico(GLYPH[sid][i], 1.9)))
        by = lambda x: (-len(x[0]['y']), -x[0]['m'], x[1]['i'])
        best = sorted(((q, c) for c in chs for q in c['rep']), key=by)                        # most expected: the first questions to learn in every chapter
        again = sorted(((q, c) for c in chs for q in c['qs'] if len(q['y']) > 1), key=by)     # repeated: asked in two or more papers
        data[sid] = dict(S, sid=sid, chs=chs, best=best, again=again, N=sum(len(c['qs']) for c in chs), A=sum(bool(q['y']) for c in chs for q in c['qs']), D=sum(q['k'] == '3' for c in chs for q in c['qs']), M=sum(q['k'] == '4' for c in chs for q in c['qs']))
    return data
EXP = 'most-expected-questions-2027'; REP = 'repeated-questions'
pdf_name = lambda sid, slug: f'mindskyra-class-12-{sid}-{slug}.pdf'

fit = lambda n, *o: next((x for x in o if len(x) <= n), o[-1])   # first wording that Google shows in full

# ---------- page parts ----------
VER = '2'
def page(title, desc, url, main, schemas, js='', key='', og='/assets/og-cover.jpg', sub='', extra_js='', kw='', brand='Class 12 Board Hacks', nav=None, foot=None):
    ld = ''.join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False).replace('</', '<\\/') for s in schemas)
    path = url.replace(SITE, '')
    cur = lambda u: ' aria-current="page"' if (key or path) == u else ''
    # (link, name in the top bar, name in the phone bar, icon). A subject page shows only that subject.
    if nav: pass
    elif sub: n = SUBJECTS[sub]['name']; nav = [('/', 'Home', 'Home', 'home'), ('/12th/', 'Class 12', '', ''), (f'/12th/{sub}/', n, n, sub), (f'/12th/{sub}/{EXP}.html', 'Most expected', 'Expected', 'star'), (f'/12th/{sub}/{REP}.html', 'Repeated', 'Repeated', 'repeat'), (f'/12th/mock-tests/{sub}/', 'Practice papers', 'Practice', 'papers')]
    else: nav = [('/', 'Home', 'Home', 'home'), ('/free-library.html', 'Free Study Resources', 'Free study', 'free')] + [(f'/12th/{k}/', v['name'], v['name'], k) for k, v in SUBJECTS.items()]
    if not foot:
        foot = (f'<div><b>Class 12 {SUBJECTS[sub]["name"]}</b><a href="/12th/{sub}/">All chapters</a><a href="/12th/{sub}/{EXP}.html">Most expected questions 2027</a><a href="/12th/{sub}/{REP}.html">Repeated questions</a><a href="/12th/mock-tests/{sub}/">10 papers to practise</a></div>' if sub else
                '<div><b>Class 12 Board Hacks</b>' + ''.join(f'<a href="/12th/{k}/">{v["name"]} important questions</a>' for k, v in SUBJECTS.items()) + '<a href="/12th/mock-tests/">Practice papers 2027</a></div>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">{f'<meta name="keywords" content="{E(kw)}">' if kw else ''}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#cfe2ff"><meta name="color-scheme" content="light dark">
<script>(function(){{var t='light';try{{t=localStorage.getItem('msk-theme')||t}}catch(e){{}}document.documentElement.setAttribute('data-theme',t)}})();</script>
<meta property="og:type" content="article"><meta property="og:site_name" content="MindSkyra Institute"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_IN"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}{og}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/plus-jakarta-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/free-library/glass.css?v={VER}">{'<link rel="stylesheet" href="/free-library/katex/katex.min.css">' if 'class="katex' in main else ''}
{ld}
</head>
<body>
<header class="top"><div class="wrap">
<a class="lg" href="/"><img src="/assets/logo-mark-160.png" alt="MindSkyra Institute home" width="42" height="42"><span><b>MindSkyra</b><small>{brand}</small></span></a>
<nav class="tn" aria-label="Main">{"".join(f'<a href="{u}"{cur(u)}>{n}</a>' for u, n, _, _ in nav)}</nav>
<button class="pill g theme-t" type="button" onclick="toggleTheme()" aria-label="Switch between day and night mode"><span class="d"><svg viewBox="0 0 24 24" fill="none" stroke="#f59a10" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.3" fill="#ffc23d"/><path d="M12 2v2M12 20v2M4.9 4.900l1.4 1.400M17.7 17.700l1.4 1.400M2 12h2M20 12h2M4.9 19.100l1.4-1.400M17.7 6.300l1.4-1.4"/></svg>Day</span><span class="n"><svg viewBox="0 0 24 24" fill="#ffd470" aria-hidden="true"><path d="M21 12.800A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.800z"/></svg>Night</span></button>
<a class="pill g login" href="{LOGIN}" aria-label="Student login">{I["user"]}<span>Login</span></a>
</div></header>
{main}
<footer><div class="wrap"><div class="fg">
<div><b>MindSkyra Institute</b>Coaching classes in Uttam Nagar, Pune for Class 7 to 12, MHT-CET, JEE and NEET. Online classes for all of Maharashtra and India.<a href="{LOCAL}">Coaching classes in Uttam Nagar, Pune</a><a href="{STATE}">Choosing a coaching institute in Maharashtra</a></div>
{foot}
<div><b>More</b><a href="/free-library.html">Free Study Resources</a><a href="/12th/">Class 12 Board Hacks</a><a href="/10th/">Class 10 Board Hacks</a><a href="/tests/">MHT-CET, JEE and NEET tests</a></div>
<div><b>Contact</b><a href="/#contact">Book a free demo</a><a href="https://wa.me/{WA}">WhatsApp us</a><a href="{LOGIN}">Student login</a></div>
</div><p class="fc">© 2026 MindSkyra Institute, Uttam Nagar, Pune</p></div></footer>
<nav class="bn g" aria-label="Quick links">{"".join(f'<a href="{u}"{cur(u)}>{I[k]}{n}</a>' for u, _, n, k in nav if n)}</nav>
<script src="/free-library/glass.js?v={VER}" defer></script>{extra_js}{f'<script>{js}</script>' if js else ''}
<script src="/install.js" defer></script>
</body>
</html>
"""
ORG = {'@type': 'EducationalOrganization', '@id': SITE + '/#org', 'name': 'MindSkyra Institute', 'url': SITE + '/', 'logo': SITE + '/assets/logo.png', 'telephone': '+91-7058623898', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Uttam Nagar, Pune', 'addressRegion': 'Maharashtra', 'postalCode': '411023', 'addressCountry': 'IN'}}
def crumbs(items): return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}
def crumb_html(items):   # a clear way back (one step, and home), then the full path
    n, u = items[-2]; home = f'<a class="pill g" href="/">{I["home"]}Home</a>' if u != '/' else ''
    return f'<nav class="bk" aria-label="Go back"><a class="pill g" href="{u}">{I["left"]}Back to {n}</a>{home}</nav><nav class="crumbs" aria-label="Breadcrumb">' + ' › '.join(f'<a href="{u}">{n}</a>' for n, u in items[:-1]) + f' › <span aria-current="page">{items[-1][0]}</span></nav>'
TOP = [('Home', '/'), ('Free Study Resources', '/free-library.html'), ('Class 12 Board Hacks', '/12th/')]
def acts(url, text, story, pdf=''):
    from urllib.parse import quote
    full = SITE + url
    if pdf:
        p = os.path.join(ROOT, pdf.lstrip('/')); kb = f'{os.path.getsize(p)/1024:.0f} KB' if os.path.exists(p) else ''
        pdf = f'<a class="act pdf g" href="{pdf}" download>{I["dl"]}<span>Download PDF <small>{kb}</small></span></a>'
    return f'<div class="acts" data-u="{full}" data-t="{E(text)}" data-i="{story}">{pdf}<a class="act g" data-s="wa" target="_blank" rel="noopener" href="https://wa.me/?text={quote(text + chr(10) + full)}"><span class="wa">{I["wa"]}</span>WhatsApp</a><button class="act g" type="button" data-s="ig"><span class="ig">{I["ig"]}</span>Instagram</button><button class="act g" type="button" data-s="cp">{I["link"]}Copy link</button></div>'
def ring(p, label): return f'<div class="ring"><svg viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="rg"><stop stop-color="#35a4ff"/><stop offset="1" stop-color="#0a48dc"/></linearGradient></defs><circle class="r0" cx="60" cy="60" r="52"/><circle class="r1" cx="60" cy="60" r="52" stroke-dasharray="{p*3.267:.1f} 326.7"/></svg><div><b>{p}%</b><small>{label}</small></div></div>'
def overview(h, asked, rows): return f'<section class="ov g"><h2>{h}</h2><div>{ring(asked, "from real<br>board papers")}<ul>{"".join(f"<li>{a}<b>{b}</b></li>" for a, b in rows)}</ul></div></section>'
def kinds(S):   # section names: Maths has its own, the others use KIND with the subject's word for long answers
    return S['kind'] if 'kind' in S else {k: (a, S['long'][0].upper() + S['long'][1:] if k == '3' else n, d) for k, (a, n, d) in KIND.items()}
def btn(S): return (('1', S.get('one', '1 mark')), ('2', 'Short answers'), ('3', S['longbtn']), ('4', S.get('numbtn', 'Numericals')))
def qcard(q, S, no, ident, chapter=None):
    kid = kinds(S)[q['k']][0]; n = len(q['y'])
    tags = f'<span>{q["m"]} mark{"s" if q["m"] > 1 else ""}</span>' + (f'<span>{years(q["y"], S["exam"])}</span>' if n else '<span>Extra practice</span>') + (f'<span class="x">Asked {n} times</span>' if n > 1 else '<span class="x">Expected 2027</span>' if q.get('x') else '') + (f'<a href="{chapter["url"]}">{E(chapter["t"])}</a>' if chapter else '')
    share = E(f'Class 12 {S["name"]}: {plain(q["q"])}')
    return f'<details open class="q" id="{ident}" data-k="{kid}"{" data-x=1" if q.get("x") or chapter else ""}><summary><span class="no" data-t="{share}">{no}</span><div><h3>{q["qh"]}</h3><div class="tags">{tags}</div></div>{CHEV}</summary><div class="a"><p class="lb">Answer</p>{q["ah"]}<button class="qs" type="button" data-s="q">{I["share"]}Share this question</button></div></details>\n'
def sections(qs, S, start, ch=False):
    out = ''; no = 0
    for k, (kid, kn, kd) in kinds(S).items():
        group = [x for x in qs if (x[0] if ch else x)['k'] == k]
        if not group: continue
        out += f'<section class="sec qsec" id="{kid}"><h2>{kn}</h2><p>{kd}</p>'
        for x in group:
            q, c = x if ch else (x, None); no += 1
            out += qcard(q, S, no if ch else q['no'], f'e{no}' if ch else q['id'], c)
        out += '</section>'
    return out
def bar(btns): return '<div class="bar"><div class="wrap" role="group" aria-label="Filter questions">' + ''.join(f'<button type="button" data-f="{f}" aria-pressed="{"true" if f == "all" else "false"}">{n}</button>' for f, n in btns) + '</div></div>'
TOOLS = '<div class="tools" id="list"><span id="cnt" role="status"></span><button class="g" type="button" id="tg">Hide answers</button></div>'
def flash(qs, name, url, about):   # question and answer pairs that are plain text on the page
    parts = [(q, text_answer(q['a'])) for q in qs if '$' not in q['q']]
    parts = [{'@type': 'Question', 'eduQuestionType': 'Flashcard', 'text': plain(q['q']), 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in parts if a]
    return [{'@context': 'https://schema.org', '@type': 'Quiz', 'name': name, 'url': SITE + url, 'about': {'@type': 'Thing', 'name': about}, 'educationalLevel': 'Class 12', 'educationalAlignment': [{'@type': 'AlignmentObject', 'alignmentType': 'educationalSubject', 'targetName': about}], 'hasPart': parts}] if parts else []
NOTE_T = ('<p class="note">Year tags are for the Maharashtra Board HSC papers of %s. %sQuestions are reworded for clarity, so the printed paper may read slightly differently. All answers are written by MindSkyra. “Extra practice” questions are from the syllabus but were not in those papers. '
          '“Most expected” is based on repeated and high-mark questions. It is a guide for revision, not a guarantee. Found a mistake? <a href="https://wa.me/917058623898">Tell us on WhatsApp</a>.</p>')
def chapter_cards(S, cls='c3'):
    pl = lambda n, w: f'{n} {w}' + ('' if n == 1 else 's')
    def one(c):
        m = sum(q['k'] == '4' for q in c['qs'])
        return f'<li><a class="g" href="{c["url"]}"><span class="ic">{c["g"]}</span><span><b>{c["i"]+1}. {E(c["t"])}</b><small>{pl(len(c["qs"]), "question")}{", " + pl(m, S.get("num", "numericals")[:-1]) if m else ""}</small>{f"""<small class="hot">{c["mk"]} marks, {c["mko"]} with option</small>""" if c["mk"] else ""}</span>{I["right"]}</a></li>'
    return f'<ol class="chs {cls}">' + ''.join(one(c) for c in S['chs']) + '</ol>'

# ---------- pages ----------
def write(url, h):
    p = ROOT + url + ('index.html' if url.endswith('/') else ''); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(h)
def chapter_page(S, c):
    sid, nm, qs, url, i = S['sid'], S['name'], c['qs'], c['url'], c['i']; chs = S['chs']; t = c['t']
    cnt = {k: sum(q['k'] == k for q in qs) for k in KIND}; asked = sum(bool(q['y']) for q in qs)
    items = TOP + [(nm, f'/12th/{sid}/'), (E(t), url)]
    li = ''.join(f'<li><a href="#{q["id"]}"><span>{q["qh"]}<small>{q["m"]} marks, {f"asked {len(q[chr(121)])} times" if len(q["y"]) > 1 else "asked in " + years(q["y"], S["exam"])}</small></span></a></li>' for q in c['rep'])
    pv = f'<a class="g{"" if i + 1 < len(chs) else " solo"}" href="{chs[i-1]["url"]}"><small>Previous chapter</small><b>{E(chs[i-1]["t"])}</b></a>' if i else ''
    nx = f'<a class="n g" href="{chs[i+1]["url"]}"><span class="ic">{chs[i+1]["g"]}</span><span><small>Next: chapter {i+2}</small><b>{E(chs[i+1]["t"])}</b></span>{I["arrow"]}</a>' if i + 1 < len(chs) else f'<a class="n g" href="/12th/{sid}/{EXP}.html"><span class="ic">{I["star"]}</span><span><small>All chapters done. Next:</small><b>Most expected {nm} questions 2027</b></span>{I["arrow"]}</a>'
    cet = f'/free-library/hsc-class-12-pcm/{sid}{("-1" if i < 7 else "-2") if sid == "maths" else ""}-{c["slug"]}.html'
    more = f'<p class="txt">Preparing for MHT-CET too? <a href="{cet}">Practise {E(t)} MHT-CET questions with formulas</a>.</p>' if os.path.exists(ROOT + cet) else ''
    d0 = f'{asked} Maharashtra Board questions (2022–2026) with point-wise answers'; nu = f' and {cnt["4"]} solved {S.get("num", "numericals")}' if cnt['4'] else ''
    d = fit(160, f'{t} Class 12 {nm} important questions for HSC 2027: {d0}{nu}. Free PDF.', f'{t} Class 12 important questions, HSC 2027: {d0}. Free PDF.', f'{t}, Class 12: {d0}. Free PDF.')
    btns = [('all', f'All {len(qs)}'), ('exp', 'Most expected 2027')] + [(kinds(S)[k][0], n) for k, n in btn(S) if cnt[k]]
    main = f"""<main><div class="wrap">{crumb_html(items)}
<div class="head"><div class="hi"><h1>{E(t)}<small>Class 12 {nm} important questions with answers, HSC 2027</small></h1><span class="ic">{c["g"]}</span></div>
<p>Chapter {i+1}. Every question is from the Maharashtra Board syllabus, and {asked} of the {len(qs)} came in board papers from March 2022 to February 2026.</p></div>
{acts(url, f"{t}: Class 12 {nm} important questions with answers for HSC 2027. Free PDF.", f"/12th/share/{sid}-{c['slug']}-story.jpg", f"/12th/pdf/{pdf_name(sid, c['slug'])}")}
<section class="exp g"><div class="sh"><img src="/assets/board/expected.svg" alt="" width="46" height="46"><div><h2>Most expected in 2027</h2><p>Repeated and high-mark board questions. Prepare these first.</p></div></div><ol>{li}</ol></section></div>
{bar(btns)}
<div class="wrap">{TOOLS}{sections(qs, S, 0)}
<nav class="nx" aria-label="Chapters">{nx}{pv}<a class="g{"" if i else " solo"}" href="/12th/{sid}/"><small>Go back</small><b>All {nm} chapters</b></a></nav>{more}{S["note"]}</div></main>"""
    ti = fit(65, f'{t} Class 12 {nm} Important Questions 2027 with Answers', f'{t} Class 12 Important Questions 2027 with Answers', f'{t} Class 12 Important Questions 2027', f'{t}: Class 12 Questions 2027')
    sch = [crumbs([(n.replace('&#x27;', "'").replace('&amp;', '&'), u) for n, u in items]), {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': f'{t}: Class 12 {nm} important questions with answers', 'description': d, 'url': SITE + url, 'image': f'{SITE}/12th/share/{sid}-{c["slug"]}.jpg', 'inLanguage': 'en-IN', 'educationalLevel': 'Class 12', 'learningResourceType': 'Question bank with solutions',
           'teaches': t, 'isAccessibleForFree': True, 'dateModified': TODAY, 'publisher': ORG, 'isPartOf': {'@type': 'CollectionPage', 'name': f'Class 12 {nm} important questions', 'url': f'{SITE}/12th/{sid}/'}}] + flash(qs, f'{t}: Class 12 {nm} questions and answers', url, f'{nm}: {t}')
    write(url, page(ti, d, SITE + url, main, sch, key=f'/12th/{sid}/', og=f'/12th/share/{sid}-{c["slug"]}.jpg', sub=sid))
def expected_page(S):
    sid, nm = S['sid'], S['name']; url = f'/12th/{sid}/{EXP}.html'; B = S['best']; items = TOP + [(nm, f'/12th/{sid}/'), ('Most expected 2027', url)]
    ks = {q['k'] for q, _ in B}
    main = f"""<main><div class="wrap">{crumb_html(items)}
<div class="head"><div class="hi"><h1>Most expected {nm} questions 2027<small>Class 12 HSC, Maharashtra Board, with answers</small></h1><img src="/assets/board/expected.svg" alt="" width="70" height="70"></div>
<p>{len(B)} {nm} questions to learn first, picked from all {len(S["chs"])} chapters. All of them came in board papers from March 2022 to February 2026: the repeated ones, and the high-mark ones.</p></div>
{acts(url, f"Most expected Class 12 {nm} questions for HSC 2027, with answers. Free PDF.", f"/12th/share/{sid}-{EXP}-story.jpg", f"/12th/pdf/{pdf_name(sid, EXP)}")}</div>
{bar([('all', f'All {len(B)}')] + [(kinds(S)[k][0], n) for k, n in btn(S) if k in ks])}
<div class="wrap">{TOOLS}{sections(B, S, 0, True)}
<nav class="nx" aria-label="More"><a class="n g" href="/12th/mock-tests/{sid}/"><span class="ic">{I["papers"]}</span><span><small>Next: test yourself</small><b>10 {nm} papers to practise</b></span>{I["arrow"]}</a><a class="g" href="/12th/{sid}/{REP}.html"><small>Also learn</small><b>Repeated {nm} questions</b></a><a class="g" href="/12th/{sid}/"><small>Go back</small><b>All of {nm}</b></a></nav>{S["note"]}</div></main>"""
    t = f'Most Expected {nm} Questions 2027 | Class 12 HSC Board'
    d = f'{len(B)} most expected Class 12 {nm} questions for the Maharashtra HSC exam 2027, from every chapter, with answers. Based on 2022–2026 board papers. Free PDF.'
    sch = [crumbs(items), {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': f'Most expected Class 12 {nm} questions 2027', 'description': d, 'url': SITE + url, 'inLanguage': 'en-IN', 'educationalLevel': 'Class 12', 'learningResourceType': 'Question bank with solutions', 'isAccessibleForFree': True, 'dateModified': TODAY, 'publisher': ORG}]
    write(url, page(t, d, SITE + url, main, sch, og=f'/12th/share/{sid}-{EXP}.jpg', sub=sid)); return url
def repeated_page(S):
    sid, nm = S['sid'], S['name']; url = f'/12th/{sid}/{REP}.html'; B = S['again']; items = TOP + [(nm, f'/12th/{sid}/'), ('Repeated questions', url)]
    ks = {q['k'] for q, _ in B}; no = 0; out = ''; many = sum(len(q['y']) > 2 for q, _ in B)
    for n in sorted({len(q['y']) for q, _ in B}, reverse=True):
        g = [x for x in B if len(x[0]['y']) == n]
        out += f'<section class="sec qsec" id="asked-{n}"><h2>Asked {n} times</h2><p>{len(g)} question{"s" if len(g) > 1 else ""} from the 8 board papers of 2022 to 2026.</p>'
        for q, c in g: no += 1; out += qcard(q, S, no, f'r{no}', c)
        out += '</section>'
    main = f"""<main><div class="wrap">{crumb_html(items)}
<div class="head"><div class="hi"><h1>Repeated {nm} questions<small>Class 12 HSC, Maharashtra Board, 2022 to 2026, with answers</small></h1><img src="/assets/board/repeated.svg" alt="" width="70" height="70"></div>
<p>{len(B)} {nm} questions that the board asked in two or more papers. {many} of them came three or more times. The most repeated are first.</p></div>
{acts(url, f"Repeated Class 12 {nm} board questions 2022 to 2026, with answers. Free PDF.", f"/12th/share/{sid}-{REP}-story.jpg", f"/12th/pdf/{pdf_name(sid, REP)}")}</div>
{bar([('all', f'All {len(B)}')] + [(kinds(S)[k][0], n) for k, n in btn(S) if k in ks])}
<div class="wrap">{TOOLS}{out}
<nav class="nx" aria-label="More"><a class="n g" href="/12th/mock-tests/{sid}/"><span class="ic">{I["papers"]}</span><span><small>Next: test yourself</small><b>10 {nm} papers to practise</b></span>{I["arrow"]}</a><a class="g" href="/12th/{sid}/{EXP}.html"><small>Also learn</small><b>Most expected {nm} questions</b></a><a class="g" href="/12th/{sid}/"><small>Go back</small><b>All of {nm}</b></a></nav>{S["note"]}</div></main>"""
    t = f'Most Repeated {nm} Questions, Class 12 HSC Board 2022–2026'
    d = f'{len(B)} repeated Class 12 {nm} questions from Maharashtra HSC board papers 2022 to 2026, with years and point-wise answers. PYQ revision for 2027. Free PDF.'
    sch = [crumbs(items), {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': f'Repeated Class 12 {nm} board questions 2022 to 2026', 'description': d, 'url': SITE + url, 'inLanguage': 'en-IN', 'educationalLevel': 'Class 12', 'learningResourceType': 'Previous year questions with solutions', 'isAccessibleForFree': True, 'dateModified': TODAY, 'publisher': ORG}]
    write(url, page(t, d, SITE + url, main, sch, og=f'/12th/share/{sid}-{REP}.jpg', sub=sid)); return url
def three(S):   # the three boxes of a subject
    sid = S['sid']
    b = [(f'/12th/{sid}/{EXP}.html', 'expected', 'Most expected questions', f'{len(S["best"])} questions for 2027, from every chapter'), (f'/12th/{sid}/{REP}.html', 'repeated', 'Repeated questions', f'{len(S["again"])} questions asked in 2 or more board papers'),
         (f'/12th/mock-tests/{sid}/', 'papers', 'Questions to practice', '10 full papers: 5 PYQ sets and 5 expected sets')]
    return '<nav class="three" aria-label="' + S['name'] + '">' + ''.join(f'<a class="g" href="{u}"><img src="/assets/board/{i}.svg" alt="" width="66" height="66"><span><b>{n}</b><small>{x}</small></span>{I["right"]}</a>' for u, i, n, x in b) + '</nav>'
PATTERN = ((('A', '10 MCQs and 8 very short answers, 1 mark each', 18), ('B', 'Any 8 of 12, 2 marks each', 16), ('C', 'Any 8 of 12, 3 marks each', 24), ('D', 'Any 3 of 5, 4 marks each', 12)),
           (('A', '8 MCQs of 2 marks each and 4 very short answers of 1 mark each', 20), ('B', 'Any 8 of 12, 2 marks each', 16), ('C', 'Any 8 of 12, 3 marks each', 24), ('D', 'Any 5 of 8, 4 marks each', 20)))
def subject_page(S):
    sid, nm = S['sid'], S['name']; url = f'/12th/{sid}/'; items = TOP + [(nm, url)]; chs = S['chs']
    main = f"""<main><div class="wrap">{crumb_html(items)}
<div class="head"><div class="hi"><h1>Class 12 {nm}<small>Important questions with answers, all {len(chs)} chapters, HSC 2027</small></h1><img src="/assets/board/{sid}.svg" alt="" width="76" height="76"></div>
<p>Start with one of these three, or go chapter by chapter below. Free, no login.</p></div>
{three(S)}
<section class="sec" id="chapters"><h2>All {len(chs)} {nm} chapters</h2><p>Every board question of the chapter with its answer, on one page.</p>{chapter_cards(S)}</section>
{overview("What you get in " + nm, round(100*S["A"]/S["N"]), [("Questions with answers", S["N"]), ("From board papers", S["A"]), (S["longbtn"], S["D"]), ((S["num"][0].upper() + S["num"][1:]) if "num" in S else "Solved numericals", S["M"])])}
<section class="sec"><h2>Share {nm} with your class</h2><p>Send this page to your group.</p>{acts(url, f"Class 12 {nm}: all chapters, important questions with answers for HSC 2027. Free.", f"/12th/share/{sid}-story.jpg")}</section>
<section class="sec"><h2>Paper pattern</h2><p>The {nm} theory paper is {80 if sid == "maths" else 70} marks in 3 hours.</p><div class="tw g"><table><thead><tr><th>Section</th><th>Questions</th><th>Marks</th></tr></thead><tbody>{"".join(f"<tr><td>{x}</td><td>{y}</td><td>{z}</td></tr>" for x, y, z in PATTERN[sid == "maths"])}</tbody></table></div></section>
<nav class="nx" aria-label="More"><a class="n g" href="/12th/mock-tests/{sid}/"><span class="ic">{I["papers"]}</span><span><small>Next: test yourself</small><b>10 {nm} papers to practise</b></span>{I["arrow"]}</a><a class="g solo" href="/12th/"><small>Go back</small><b>Class 12 Board Hacks</b></a></nav>
{f'<p class="note" style="margin-bottom:-14px">{S["src"]}</p>' if S["src"] else ""}{S["note"]}</div></main>"""
    t = f'Class 12 {nm} Important Questions 2027 with Answers, HSC'
    d = f'Class 12 {nm} important questions for HSC 2027: all {len(chs)} chapters, {S["A"]} Maharashtra Board questions with answers, step by step. Free PDFs.'
    sch = [crumbs(items), {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': t, 'description': d, 'url': SITE + url, 'publisher': ORG, 'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': j + 1, 'name': c['t'], 'url': SITE + c['url']} for j, c in enumerate(chs)]}}]
    write(url, page(t, d, SITE + url, main, sch, og=f'/12th/share/{sid}.jpg', sub=sid)); return url
FAQ = [('Is Class 12 Board Hacks free?', 'Yes. Every chapter and every PDF is free, with no login and no phone number.'),
       ('Which board is this for?', 'HSC Class 12 Science, Maharashtra State Board. Physics, Chemistry and Maths are ready now.'),
       ('What is inside each chapter?', 'Each chapter has the questions asked in the Maharashtra Board HSC papers from 2022 to 2026, with point-wise answers. Physics has derivations, diagrams and numericals, Chemistry has reactions and structures, and Maths has proofs, graphs and step-by-step solutions. Every chapter has a free PDF.'),
       ('Will the expected questions come in the 2027 exam?', 'No one can promise that. They are repeated and high-mark questions from the 2022 to 2026 board papers, so they are a good place to start.'),
       ('Where is MindSkyra Institute?', 'Uttam Nagar, Pune, near NDA Road. We teach Class 7 to 12 in the classroom for students of Uttam Nagar, Shivane, Warje, NDA Road and Kothrud, and online for students across Maharashtra and India. WhatsApp +91 70586 23898 to book a free demo.')]
def hub(data):
    ALL = list(data.values()); url = '/12th/'; items = TOP
    N, A = (sum(S[k] for S in ALL) for k in 'NA')
    tiles = [(f'/12th/{S["sid"]}/', S['sid'], S['name'], f'{len(S["chs"])} chapters, 10 papers') for S in ALL]
    idx = [[c['t'], c['url'], S['name'], f'{len(c["qs"])} questions'] for S in ALL for c in S['chs']]
    old = {'maths': 'math'}   # older links point to /12th/#math
    lists = ''.join(f'<div class="g" id="{old.get(S["sid"], S["sid"])}"><h3><a href="/12th/{S["sid"]}/">{S["name"]}</a></h3>' + ''.join(f'<a href="{c["url"]}">{c["i"]+1}. {E(c["t"])}</a>' for c in S['chs']) + '</div>' for S in ALL)
    main = f"""<main><div class="wrap">{crumb_html(items)}
<div class="head"><h1>Class 12 Board Hacks<small>HSC Science, Maharashtra Board, exam 2027</small></h1><p>Choose your subject. Each one has most expected questions, repeated questions, 10 papers to practise, and every chapter with answers. Free, no login.</p></div>
<nav class="tiles subj" aria-label="Subjects">{"".join(f'<a class="tile g" href="{u}"><img src="/assets/board/{i}.svg" alt="" width="58" height="58"><b>{n}</b><small>{s}</small></a>' for u, i, n, s in tiles)}</nav>
<div class="find">{I["search"]}<input id="lxSearch" type="search" placeholder="Search a chapter" autocomplete="off" aria-label="Search Class 12 chapters"><div class="res" id="lxResults" hidden></div></div>
{overview("Your 2027 question bank", round(100*A/N), [("Questions with answers", f"{N:,}")] + [(S["name"], S["N"]) for S in ALL])}
<section class="sec"><h2>Share with your class</h2><p>Free for everyone, no login.</p>{acts(url, "Class 12 Board Hacks: Physics, Chemistry and Maths important questions with answers for HSC 2027. Free.", "/12th/share/class-12-story.jpg")}</section>
<section class="sec"><h2>All chapters</h2><p>In textbook order.</p><div class="map" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{lists}</div></section>
<p class="txt">Preparing for MHT-CET? <a href="/free-library/hsc-class-12-pcm.html">Open formulas and solved MHT-CET questions for every chapter</a>.</p>
<div id="pdfs"></div>
<section class="sec faq"><h2>Questions students ask</h2><p></p>{"".join(f'<details class="g"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}</section></div></main>
{READER}<script type="application/json" id="idx">{json.dumps(idx, ensure_ascii=False)}</script>"""
    t = 'Class 12 Board Hacks: HSC Important Questions 2027 | MindSkyra'
    d = f'{N:,} Class 12 Physics, Chemistry and Maths important questions with answers for the Maharashtra HSC 2027 exam. Chapter PDFs and expected papers. Free.'
    sch = [crumbs(items), {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': t, 'url': SITE + url, 'description': d, 'publisher': ORG, 'hasPart': [{'@type': 'CollectionPage', 'name': f'Class 12 {S["name"]} important questions', 'url': f'{SITE}/12th/{S["sid"]}/'} for S in ALL]},
           {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]
    write(url, page(t, d, SITE + url, main, sch, og='/12th/share/class-12.jpg', extra_js=f'<script src="/free-library/board-hub.js?v={VER}" defer></script>'))
READER = open(os.path.join(HERE, 'reader.html'), encoding='utf-8').read()
for _S in SUBJECTS.values(): _S['note'] = NOTE_T % (_S['papers'], _S['extra'])

def main():
    data = load(); urls = []; summary = {}
    for sid, S in data.items():
        for c in S['chs']: chapter_page(S, c); urls.append((c['url'], '0.85'))
        urls += [(subject_page(S), '0.95'), (expected_page(S), '0.95'), (repeated_page(S), '0.95')]
        summary[sid] = {'total': S['N'], 'asked': S['A'], 'deriv': S['D'], 'num': S['M'], 'expected': len(S['best']), 'repeated': len(S['again']), 'chapters': [{'t': c['t'], 'u': c['url'], 'n': len(c['qs'])} for c in S['chs']]}
        print(sid, S['N'], 'questions,', S['A'], 'from papers,', S['D'], 'long,', S['M'], 'numericals,', len(S['best']), 'expected,', len(S['again']), 'repeated')
    hub(data)
    json.dump(summary, open(os.path.join(HERE, 'summary.json'), 'w'), indent=1)
    sm = os.path.join(ROOT, 'sitemap.xml'); x = open(sm, encoding='utf-8').read()
    x = re.sub(r'  <url><loc>[^<]*/12th/(physics|chemistry|maths)/[^\n]*\n', '', x)
    x = re.sub(r'(<loc>[^<]*/12th/</loc><lastmod>)[^<]*', r'\g<1>' + TODAY, x)
    x = x.replace('</urlset>', ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in urls) + '</urlset>')
    open(sm, 'w', encoding='utf-8').write(x)
if __name__ == '__main__':
    main()
    # the class and subject pages come from study-src, so write them again
    import subprocess, sys; subprocess.run([sys.executable, os.path.join(HERE, '..', 'study-src', 'build_study.py')], check=True)
