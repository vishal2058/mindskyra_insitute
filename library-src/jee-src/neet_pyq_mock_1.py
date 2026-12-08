#!/usr/bin/env python3
"""NEET (UG) PYQ Mock Test 1 — 180 questions from NEET 2020–2026 papers, 720 marks, leaf theme.
Run: python3 neet_pyq_mock_1.py  → /neet/pyq-mock-test-1.html
"""
import html, json, random, re
from collections import Counter, defaultdict
from mockgen import _render, write_page, SITE
from neet_q_pc import PHYSICS, CHEMISTRY
from neet_q_bio import BOTANY, ZOOLOGY

SUBJECTS = ["Physics", "Chemistry", "Botany", "Zoology"]
DATA = {"Physics": PHYSICS, "Chemistry": CHEMISTRY, "Botany": BOTANY, "Zoology": ZOOLOGY}

# NMC NEET (UG) syllabus order of chapters, used for chapter numbers in the analysis
ORDER = {
 "Physics": ["Units and Measurements", "Motion in a Straight Line", "Motion in a Plane", "Laws of Motion", "Work, Energy and Power",
   "System of Particles and Rotational Motion", "Gravitation", "Mechanical Properties of Solids and Fluids", "Thermal Properties and Thermodynamics",
   "Oscillations", "Waves", "Electric Charges and Fields", "Electrostatic Potential and Capacitance", "Current Electricity",
   "Moving Charges and Magnetism", "Magnetism and Matter", "Alternating Current", "Electromagnetic Waves", "Ray Optics and Optical Instruments",
   "Wave Optics", "Dual Nature of Radiation and Matter", "Nuclei", "Semiconductor Electronics"],
 "Chemistry": ["Some Basic Concepts of Chemistry", "Structure of Atom", "Classification of Elements and Periodicity", "Chemical Bonding and Molecular Structure",
   "Thermodynamics", "Equilibrium", "Solutions", "Redox Reactions and Electrochemistry", "Chemical Kinetics", "p-Block Elements", "d- and f-Block Elements",
   "Coordination Compounds", "Purification and Characterisation of Organic Compounds", "Some Basic Principles of Organic Chemistry", "Hydrocarbons",
   "Haloalkanes and Haloarenes", "Alcohols, Phenols and Ethers", "Aldehydes, Ketones and Carboxylic Acids", "Organic Compounds Containing Nitrogen",
   "Biomolecules", "Principles Related to Practical Chemistry"],
 "Botany": ["The Living World", "Biological Classification", "Plant Kingdom", "Morphology of Flowering Plants", "Anatomy of Flowering Plants",
   "Cell: The Unit of Life", "Biomolecules", "Cell Cycle and Cell Division", "Photosynthesis in Higher Plants", "Respiration in Plants",
   "Plant Growth and Development", "Sexual Reproduction in Flowering Plants", "Principles of Inheritance and Variation", "Molecular Basis of Inheritance",
   "Organisms and Populations", "Ecosystem", "Biodiversity and Conservation"],
 "Zoology": ["Animal Kingdom", "Structural Organisation in Animals", "Breathing and Exchange of Gases", "Body Fluids and Circulation",
   "Excretory Products and their Elimination", "Locomotion and Movement", "Neural Control and Coordination", "Chemical Coordination and Integration",
   "Human Reproduction", "Reproductive Health", "Principles of Inheritance and Variation", "Evolution", "Human Health and Disease",
   "Biotechnology: Principles and Processes", "Biotechnology and its Applications"],
}

INK = "#1f3a2b"
def _svg(w, h, body, cap):
    return (f'<figure class="qfig"><svg viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{html.escape(cap)}" '
            f'font-family="system-ui,sans-serif" font-size="13" fill="none" stroke="{INK}" stroke-width="1.6">{body}</svg>'
            f'<figcaption>{cap}</figcaption></figure>')

def _res(x, y, w=36):  # horizontal zig-zag resistor starting at (x,y)
    pts = [f"{x},{y}"] + [f"{x + 3 + i * (w - 6) / 6:.1f},{y + (-6 if i % 2 == 0 else 6)}" for i in range(6)] + [f"{x + w - 3},{y}", f"{x + w},{y}"]
    return f'<polyline points="{" ".join(pts)}"/>'

def fig_rods():
    b = ('<rect x="70" y="40" width="150" height="34" rx="3" fill="#f3d2b5"/><rect x="220" y="40" width="150" height="34" rx="3" fill="#d9dee3"/>'
         '<text x="145" y="62" text-anchor="middle" stroke="none" fill="#1f3a2b">Copper, K = 385</text>'
         '<text x="295" y="62" text-anchor="middle" stroke="none" fill="#1f3a2b">Steel, K = 50</text>'
         '<text x="64" y="62" text-anchor="end" stroke="none" fill="#b91c1c">100 °C</text><text x="378" y="62" stroke="none" fill="#1d4ed8">0 °C</text>'
         '<line x1="220" y1="30" x2="220" y2="86" stroke-dasharray="4 3"/><text x="220" y="102" text-anchor="middle" stroke="none" fill="#1f3a2b">junction, T = ?</text>'
         '<path d="M90 24 H350" marker-end="url(#ah)"/><text x="220" y="18" text-anchor="middle" stroke="none" fill="#1f3a2b">heat flow</text>'
         '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1f3a2b" stroke="none"/></marker></defs>')
    return _svg(420, 112, b, "Two rods of equal length and area joined in series")

def fig_network():
    b = ""
    x = 20
    for i in range(5):
        b += _res(x, 60)
        x += 36
        if i < 4: b += f'<line x1="{x}" y1="60" x2="{x + 6}" y2="60"/>'; x += 6
    b += f'<line x1="{x}" y1="60" x2="{x + 20}" y2="60"/>'; x0 = x + 20
    b += f'<line x1="{x0}" y1="16" x2="{x0}" y2="104"/><line x1="{x0 + 76}" y1="16" x2="{x0 + 76}" y2="104"/>'
    for j, y in enumerate([16, 38, 60, 82, 104]):
        b += f'<line x1="{x0}" y1="{y}" x2="{x0 + 20}" y2="{y}"/>' + _res(x0 + 20, y) + f'<line x1="{x0 + 56}" y1="{y}" x2="{x0 + 76}" y2="{y}"/>'
    b += f'<line x1="{x0 + 76}" y1="60" x2="{x0 + 100}" y2="60"/>'
    b += (f'<circle cx="16" cy="60" r="3" fill="{INK}"/><circle cx="{x0 + 102}" cy="60" r="3" fill="{INK}"/>'
          f'<text x="12" y="88" stroke="none" fill="{INK}">A</text><text x="{x0 + 98}" y="88" stroke="none" fill="{INK}">B</text>'
          f'<text x="130" y="36" text-anchor="middle" stroke="none" fill="{INK}">5 parts in series</text>'
          f'<text x="{x0 + 38}" y="128" text-anchor="middle" stroke="none" fill="{INK}">5 parts in parallel</text>'
          f'<text x="{(x0 + 110) / 2}" y="148" text-anchor="middle" stroke="none" fill="#4b6b58" font-size="12">each part = R/10</text>')
    return _svg(x0 + 116, 156, b, "Ten equal parts of the wire: five in series, then five in parallel")

def fig_coils():
    import math
    a = 90
    tri = f'<polygon points="70,140 {70 + a},140 {70 + a / 2:.1f},{140 - a * math.sqrt(3) / 2:.1f}"/>'
    tri += ''.join(f'<polygon points="{70 - k},{140 + k * .6:.1f} {70 + a + k},{140 + k * .6:.1f} {70 + a / 2:.1f},{140 - a * math.sqrt(3) / 2 - k:.1f}" stroke-opacity=".35"/>' for k in (3, 6, 9))
    sq = f'<rect x="250" y="50" width="{a}" height="{a}"/>' + ''.join(f'<rect x="{250 - k}" y="{50 - k}" width="{a + 2 * k}" height="{a + 2 * k}" stroke-opacity=".35"/>' for k in (3, 6))
    b = (tri + sq + f'<text x="{70 + a / 2:.0f}" y="166" text-anchor="middle" stroke="none" fill="{INK}">side a · 4 turns</text>'
         f'<text x="{250 + a / 2:.0f}" y="166" text-anchor="middle" stroke="none" fill="{INK}">side a · 3 turns</text>'
         f'<text x="{70 + a / 2:.0f}" y="186" text-anchor="middle" stroke="none" fill="#4b6b58" font-size="12">(i) triangle</text>'
         f'<text x="{250 + a / 2:.0f}" y="186" text-anchor="middle" stroke="none" fill="#4b6b58" font-size="12">(ii) square</text>')
    return _svg(400, 196, b, "The same wire of length 12a wound as triangular and square coils")

def fig_rectifier():
    b = ('<circle cx="40" cy="70" r="18"/><path d="M28 70 q6 -12 12 0 t12 0"/>'
         '<line x1="40" y1="52" x2="40" y2="30"/><line x1="40" y1="30" x2="130" y2="30"/><line x1="40" y1="88" x2="40" y2="110"/><line x1="40" y1="110" x2="250" y2="110"/>'
         '<polygon points="130,20 130,40 150,30" fill="#1f3a2b"/><line x1="150" y1="20" x2="150" y2="40"/><line x1="150" y1="30" x2="250" y2="30"/>'
         '<line x1="250" y1="30" x2="250" y2="50"/>' + '<polyline points="250,50 244,54 256,60 244,66 256,72 244,78 256,84 250,88"/>' + '<line x1="250" y1="88" x2="250" y2="110"/>'
         '<text x="264" y="74" stroke="none" fill="#1f3a2b">R<tspan font-size="10" dy="3">L</tspan></text>'
         '<text x="40" y="132" text-anchor="middle" stroke="none" fill="#1f3a2b">AC input</text><text x="140" y="14" text-anchor="middle" stroke="none" fill="#1f3a2b">diode</text>'
         '<line x1="300" y1="70" x2="470" y2="70" stroke-opacity=".4"/><path d="M300 70 q14 -36 28 0 q14 36 28 0 q14 -36 28 0 q14 36 28 0 q14 -36 28 0" stroke="#94a3b8"/>'
         '<path d="M300 70 q14 -36 28 0 h28 q14 -36 28 0 h28 q14 -36 28 0" stroke="#15803d" stroke-width="2.4"/>'
         '<text x="385" y="104" text-anchor="middle" stroke="none" fill="#15803d">output: one pulse</text><text x="385" y="120" text-anchor="middle" stroke="none" fill="#15803d">per input cycle</text>')
    return _svg(490, 140, b, "Half-wave rectifier and its output waveform")

FIGS = {"rods": fig_rods(), "network": fig_network(), "coils": fig_coils(), "rectifier": fig_rectifier()}

def build():
    qs = []
    for subj in SUBJECTS:
        items = DATA[subj]
        assert len(items) == 45, (subj, len(items))
        rng = random.Random("neet-pyq-1-" + subj)
        for t in items:
            src, ch, d, q, ans, wrong, sol = t[:7]; fig = t[7] if len(t) > 7 else None
            assert ch in ORDER[subj], (subj, ch)
            assert len(set([ans] + wrong)) == 4, q[:60]
            opts = [ans] + list(wrong); rng.shuffle(opts)
            it = {"s": subj, "u": ORDER[subj].index(ch) + 1, "ut": ch, "d": d, "q": q, "sol": sol, "sec": "A", "secl": "MCQ · single correct",
                  "o": opts, "a": opts.index(ans), "src": src, "y": re.search(r"20\d\d", src).group(0), "_fig": fig}
            qs.append(it)
    flat = []
    for it in qs: flat += [it["q"]] + it["o"] + it["sol"]
    r = iter(_render(flat))
    for it in qs:
        it["q"] = next(r); it["o"] = [next(r) for _ in it["o"]]; it["sol"] = [next(r) for _ in it["sol"]]
        if it["_fig"]: it["q"] += FIGS[it["_fig"]]
        del it["_fig"]
    return qs

LEAF = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 120'><g fill='none' stroke='%23ffffff' stroke-opacity='.10' stroke-width='1.4'>"
        "<path d='M20 100 C 20 50, 60 20, 100 20 C 100 60, 70 100, 20 100 Z'/><path d='M20 100 L 100 20'/>"
        "<path d='M40 80 L 44 58 M40 80 L 62 76 M58 62 L 62 42 M58 62 L 80 58 M74 46 L 78 30 M74 46 L 90 42'/></g></svg>")
LEAF_BG = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 160 160'><g fill='none' stroke='%2316a34a' stroke-opacity='.06' stroke-width='1.2'>"
           "<path d='M30 130 C 30 70, 80 30, 130 30 C 130 80, 90 130, 30 130 Z'/><path d='M30 130 L 130 30'/>"
           "<path d='M55 105 L 60 80 M55 105 L 82 100 M78 82 L 84 56 M78 82 L 104 76'/></g></svg>")

THEME = f"""
:root{{--ink:#17301f;--mut:#5b6f62;--line:#dfe9e2;--bg:#f4f8f3;--pri:#166534;--pri2:#15803d;--rev:#7c3aed}}
body{{background:#f4f8f3 url("data:image/svg+xml,{LEAF_BG}") repeat;background-size:220px}}
.top{{background:#14532d url("data:image/svg+xml,{LEAF}") repeat;background-size:90px;box-shadow:0 2px 10px rgba(20,83,45,.25)}}
.top b::before{{content:"";display:inline-block;width:18px;height:18px;margin-right:8px;vertical-align:-3px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M4 20C4 10 11 4 20 4c0 9-6 16-16 16z' fill='%2386efac'/%3E%3Cpath d='M4 20L20 4M9 15l1-5M9 15l5 0M13 11l1-4M13 11l4-1' stroke='%2314532d' stroke-width='1.3' fill='none'/%3E%3C/svg%3E") no-repeat center/contain}}
.top a{{color:#bbf7d0}}
.card{{border-color:#dbe8de;box-shadow:0 6px 22px rgba(22,101,52,.06)}}
#start .card:first-child{{position:relative;overflow:hidden;border-top:5px solid #166534}}
#start .card:first-child::after{{content:"";position:absolute;right:-40px;top:-40px;width:220px;height:220px;opacity:.13;pointer-events:none;
 background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M10 90C10 45 45 10 90 10c0 45-35 80-80 80z' fill='%2316a34a'/%3E%3Cpath d='M10 90L90 10M30 70l3-20M30 70l20-3M50 50l3-20M50 50l20-3M68 32l2-14M68 32l14-2' stroke='%23fff' stroke-width='2' fill='none'/%3E%3C/svg%3E") no-repeat center/contain}}
.stat{{background:#f6fbf6;border-color:#d7e8da}}.stat .v{{color:#14532d}}
.opt:hover{{border-color:#86efac}}.opt.sel{{background:#f0fdf4;border-color:#166534}}
.pill{{background:#ecf5ee}}.pill.src{{background:#fef3c7;color:#92400e}}
.tab.on{{background:#166534;border-color:#166534}}
.sol{{background:#f5fbf6;border-color:#bfe3c8}}
.btn.pri{{background:#166534}}.btn.pri:hover{{background:#15803d}}.btn.ok{{background:#15803d}}
.big{{color:#166534}}.bar i{{background:linear-gradient(90deg,#16a34a,#166534)}}
.pb.ans{{background:#16a34a;border-color:#16a34a}}
"""

STATS = ('<div class="gridS" style="margin:18px 0">'
 '<div class="stat"><div class="mut">Questions</div><div class="v">180</div><div class="mut">45 each: Physics, Chemistry, Botany, Zoology</div></div>'
 '<div class="stat"><div class="mut">Maximum marks</div><div class="v">720</div><div class="mut">180 per section</div></div>'
 '<div class="stat"><div class="mut">Duration</div><div class="v">3 hours</div><div class="mut">auto-submits at 0:00</div></div>'
 '<div class="stat"><div class="mut">Source</div><div class="v">PYQs</div><div class="mut">NEET 2020–2026 papers</div></div></div>')

INS = ("<li>All <b>180 questions are compulsory</b>, as in NEET (UG) 2026: 45 each in Physics, Chemistry, Botany and Zoology. Each has four options with <b>one correct answer</b>.</li>"
       "<li>Marking: <b>+4</b> for a correct answer, <b>−1</b> for a wrong answer, <b>0</b> if left blank.</li>"
       "<li>Every question shows the NEET paper it was asked in (e.g. <i>NEET 2024</i>, <i>Re-NEET 2026</i>).</li>"
       "<li><b>Save &amp; Next</b> saves your answer; <b>Mark for Review</b> flags it (a marked answer is still evaluated). Use the palette to jump between questions and the tabs to switch sections.</li>"
       "<li>Answers are saved on this device, so a refresh does not lose your attempt. After submitting you get your score out of 720, section-wise, chapter-wise and year-wise analysis and a solution for every question.</li>")

FAQS = [
 ("Is this NEET PYQ mock test free?", "Yes — free, no login, works on mobile and computer, with a real 3-hour timer and +4/−1 marking."),
 ("Are these real NEET previous year questions?", "Yes. All 180 questions were asked in NEET papers from 2020 to 2026 (including NEET 2024 Re-exam and Re-NEET 2026), and each shows its paper. The wording is MindSkyra’s and options are re-set; the data and answers are the original questions’, and every solution is our own."),
 ("Does it follow the latest NEET pattern?", "Yes: 180 compulsory questions (45 each in Physics, Chemistry, Botany and Zoology), 720 marks, 3 hours, +4 for correct and −1 for wrong — the NEET (UG) 2026 pattern."),
 ("Are deleted-syllabus questions included?", "No. Questions from topics removed in the NMC NEET (UG) syllabus — such as solid state, surface chemistry, s-block, transport in plants, mineral nutrition and digestion — were left out."),
 ("Do diagram questions have figures?", "Yes. Where a question needs a figure, MindSkyra has redrawn it as a clean diagram on the page."),
]

def static_neet(qs):
    rows = defaultdict(lambda: {"n": 0, "y": set()})
    for q in qs:
        k = (SUBJECTS.index(q["s"]), q["u"]); r = rows[k]; r["n"] += 1; r["t"] = q["ut"]; r["s"] = q["s"]; r["y"].add(q["y"])
    tr = "".join(f'<tr><td>{v["s"]}</td><td>{html.escape(v["t"])}</td><td>{v["n"]}</td><td>{", ".join(sorted(v["y"], reverse=True))}</td></tr>' for k, v in sorted(rows.items()))
    papers = Counter(q["src"] for q in qs)
    ptab = "".join(f"<tr><td>{html.escape(p)}</td><td>{n}</td></tr>" for p, n in sorted(papers.items(), key=lambda x: (x[0][-4:] if x[0].startswith('Re') else re.search(r'20\d\d', x[0]).group(0), x[0]), reverse=True))
    faq = "".join(f"<h3 style='font-size:16px;margin:16px 0 4px'>{html.escape(q)}</h3><p class='mut' style='margin:0'>{a}</p>" for q, a in FAQS)
    return (f'<section class="card static"><h2>About this NEET PYQ mock test</h2>'
            f'<p>A full-length, free <b>NEET previous year questions (PYQ) mock test</b> of 720 marks. All 180 questions come from the NEET papers of the last seven years — 2020 to 2026 — chosen chapter by chapter from the current NMC syllabus so that the paper mirrors how NEET actually tests each chapter. Attempt it in one sitting under the 3-hour timer to find your real score and the chapters that need revision.</p>'
            f'<h2>Questions by NEET paper</h2><div style="overflow-x:auto"><table><tr><th>Paper</th><th>Questions</th></tr>{ptab}</table></div>'
            f'<h2>Chapter-wise coverage</h2><div style="overflow-x:auto"><table><tr><th>Section</th><th>Chapter</th><th>Qs</th><th>Asked in</th></tr>{tr}</table></div>'
            f'<h2>Frequently asked questions</h2>{faq}'
            f'<p class="mut" style="font-size:13px;margin-top:18px">More: <a href="/neet/">all NEET mock tests &amp; PYQs</a> · <a href="/free-library.html">Free study library</a> · <a href="/jee-main/">JEE Main tests</a></p></section>')

CFG = {
 "slug": "pyq-mock-test-1", "key": "msk-neet-pyq1", "hub": "/neet/", "hubname": "NEET mock tests &amp; PYQs", "hubld": "NEET mock tests & PYQs",
 "exittxt": "All NEET tests", "exam": "NEET", "level": "Class 11–12 / NEET (UG)",
 "title": "NEET PYQ Mock Test 1 – 720 Marks, Previous Year Questions 2020–2026 with Solutions (Free) | MindSkyra",
 "desc": "Free NEET PYQ mock test: 180 previous year questions from NEET 2020–2026 (incl. Re-NEET 2026), 720 marks, 3 hours, +4/−1, timer, instant score, section-wise, chapter-wise and year-wise analysis and full solutions.",
 "kw": "NEET PYQ, NEET PYQ mock test, NEET mock test, NEET previous year questions, NEET mock test 720 marks, NEET 2026 PYQ, NEET 2025 PYQ, free NEET mock test online, NEET test series",
 "header": "MindSkyra · NEET PYQ Mock Test 1", "crumb": "PYQ Mock Test 1",
 "h1": "NEET PYQ Mock Test 1 — 720 Marks (2020–2026 Previous Year Questions)",
 "sub": "180 questions from NEET papers 2020–2026 · Physics, Chemistry, Botany, Zoology · NEET (UG) 2026 pattern, +4/−1",
 "note": "Every question was asked in a NEET paper between 2020 and 2026 — the paper is shown with each question. The wording is MindSkyra’s, options are re-set, figures are redrawn, and all solutions are MindSkyra’s own. Topics deleted from the current NMC syllabus are left out.",
 "intro": "", "faqs": FAQS,
 "subjects": SUBJECTS, "dur": 3 * 60 * 60, "maxt": 720, "per": 180, "theme": THEME, "stats": STATS, "ins": INS,
}

if __name__ == "__main__":
    qs = build()
    CFG["static"] = static_neet(qs)
    write_page(CFG["slug"], CFG, qs)
    print("years:", dict(sorted(Counter(q["y"] for q in qs).items())))
