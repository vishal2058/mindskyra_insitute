#!/usr/bin/env python3
""""Most expected questions 2027" pages for JEE Main and NEET.

Landing pages for searches like "JEE Main 2027 most expected questions", "JEE Main important questions 2027",
"NEET 2027 expected questions". Every question, option and solution is printed in the HTML (not only in JS),
so search engines and AI assistants can read and cite the page. Questions come from the existing MindSkyra
tests: real PYQs (with exam date and shift) plus the 2027-pattern mock questions, picked from the
high-weightage chapters listed below.
Run after the test pages are built:  python3 expected_2027.py
"""
import json, os, re, html
from mockgen import ROOT, SITE

FREE = "100% free · no login · no sign-up · no phone number · no Google account"

def load(path):
    s = open(os.path.join(ROOT, path)).read()
    return json.loads(re.search(r"const QS=(\[.*?\]);\n", s, re.S).group(1).replace("<\\/", "</"))

# (subject, unit number) → why it is a high-priority chapter. Order = order on the page.
JEE_UNITS = {
 "Physics": [
  (11, "Electrostatics — Coulomb’s law, field, potential, capacitors. One of the most-asked Physics units."),
  (12, "Current Electricity — Kirchhoff’s laws, cells, meter bridge and potentiometer ideas; easy marks."),
  (13, "Magnetic Effects of Current — Biot–Savart, Ampère, force on charges and wires."),
  (14, "EMI and AC — Faraday’s law, LR/LC/LCR circuits, rms values."),
  (16, "Optics — lenses, mirrors, refraction, YDSE and interference."),
  (17, "Dual Nature — photoelectric effect and de Broglie wavelength; short, formula-based."),
  (18, "Atoms and Nuclei — Bohr model, spectra, radioactivity, binding energy."),
  (5, "Rotational Motion — moment of inertia, torque, rolling."),
  (9, "Kinetic Theory of Gases — degrees of freedom, Cv/Cp of mixtures."),
  (8, "Thermodynamics — processes, Carnot engine, first law."),
  (19, "Electronic Devices — diodes, logic gates; fast scoring."),
  (1, "Units and Measurements — dimensions and errors; asked almost every year."),
 ],
 "Chemistry": [
  (3, "Chemical Bonding — VSEPR, hybridisation, MOT, bond order."),
  (12, "Coordination Compounds — IUPAC names, isomerism, CFT, magnetic moment."),
  (11, "d- and f-Block — properties, KMnO₄/K₂Cr₂O₇, lanthanoid contraction."),
  (10, "p-Block Elements — structures and reactions of oxides and oxoacids."),
  (7, "Redox and Electrochemistry — Nernst equation, cells, conductance."),
  (8, "Chemical Kinetics — order, half-life, Arrhenius equation."),
  (4, "Chemical Thermodynamics — ΔH, ΔS, ΔG, Hess’s law."),
  (1, "Some Basic Concepts — mole concept and stoichiometry."),
  (14, "General Organic Chemistry — resonance, inductive effect, stability of intermediates."),
  (17, "Organic Compounds Containing Oxygen — alcohols, aldehydes, ketones, acids; named reactions."),
  (19, "Biomolecules — carbohydrates, proteins, vitamins; direct NCERT questions."),
  (6, "Equilibrium — Kp/Kc, pH, buffers, solubility product."),
 ],
 "Mathematics": [
  (8, "Integral Calculus — definite integrals, properties, area under curves. Highest-weightage maths unit."),
  (10, "Coordinate Geometry — straight lines, circles, parabola, ellipse, hyperbola."),
  (3, "Matrices and Determinants — adjoint, inverse, systems of equations."),
  (13, "Statistics and Probability — Bayes’ theorem, distributions, mean and variance."),
  (6, "Sequence and Series — AP, GP, special sums."),
  (2, "Complex Numbers and Quadratic Equations — modulus–argument, roots."),
  (7, "Limits, Continuity and Differentiability — limits, LMVT, maxima–minima."),
  (9, "Differential Equations — variable separable and linear equations."),
  (4, "Permutations and Combinations — counting problems."),
  (5, "Binomial Theorem — general term, coefficients."),
  (12, "Vector Algebra — dot and cross product."),
  (11, "Three Dimensional Geometry — lines, shortest distance."),
 ],
}

NEET_UNITS = {
 "Physics": [
  (13, "Electrostatic Potential and Capacitance."), (15, "Moving Charges and Magnetism."), (14, "Current Electricity."),
  (23, "Semiconductor Electronics — logic gates and diodes; easy scoring."), (21, "Dual Nature of Radiation and Matter."),
  (22, "Nuclei."), (6, "System of Particles and Rotational Motion."), (5, "Work, Energy and Power."),
  (10, "Oscillations."), (19, "Ray Optics."), (20, "Wave Optics."), (17, "Alternating Current."),
 ],
 "Chemistry": [
  (2, "Structure of Atom."), (4, "Chemical Bonding."), (6, "Equilibrium."), (8, "Redox Reactions and Electrochemistry."),
  (10, "p-Block Elements."), (11, "d- and f-Block Elements."), (12, "Coordination Compounds."), (5, "Thermodynamics."),
  (9, "Chemical Kinetics."), (1, "Some Basic Concepts — mole concept."), (14, "General Organic Chemistry."),
  (19, "Organic Compounds Containing Nitrogen."),
 ],
 "Botany": [
  (13, "Principles of Inheritance and Variation — genetics problems every year."), (14, "Molecular Basis of Inheritance."),
  (4, "Morphology of Flowering Plants."), (2, "Biological Classification."), (3, "Plant Kingdom."),
  (8, "Cell Cycle and Cell Division."), (9, "Photosynthesis in Higher Plants."), (10, "Respiration in Plants."),
  (12, "Sexual Reproduction in Flowering Plants."), (7, "Biomolecules."), (11, "Plant Growth and Development."),
  (17, "Biodiversity and Conservation."),
 ],
 "Zoology": [
  (1, "Animal Kingdom — the most-asked Zoology chapter."), (2, "Structural Organisation in Animals."),
  (9, "Human Reproduction."), (10, "Reproductive Health."), (14, "Biotechnology: Principles and Processes."),
  (12, "Evolution."), (13, "Human Health and Disease."), (5, "Excretory Products and their Elimination."),
  (6, "Locomotion and Movement."), (4, "Body Fluids and Circulation."), (8, "Chemical Coordination and Integration."),
  (11, "Principles of Inheritance and Variation."),
 ],
}

CSS = """
:root{--ink:#1f1b2e;--mut:#6b6480;--line:#e6e1f0;--bg:#f7f5fb;--pri:#5b21b6;--ok:#047857}
*{box-sizing:border-box}body{margin:0;font:15.5px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--pri)}.mut{color:var(--mut)}.sm{font-size:13.5px}
.top{background:var(--g1);color:#fff;padding:12px 20px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}.top a{color:#fff;opacity:.85;text-decoration:none;font-size:14px}.top .sp{flex:1}
.top b a{opacity:1;font-size:15.5px}
.hero{background:var(--g2);color:#fff;padding:40px 20px 48px}
.hero .in,.wrap{max-width:900px;margin:0 auto}.hero h1{font-size:clamp(25px,4vw,38px);margin:6px 0 10px;line-height:1.2}.hero p{opacity:.93;margin:0}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px}.chips span{background:rgba(255,255,255,.16);padding:6px 12px;border-radius:999px;font-size:13.5px}
.free{background:#ecfdf5;border:1px solid #a7f3d0;color:#065f46;border-radius:14px;padding:14px 18px;margin-top:-26px;position:relative;font-size:14.5px}
.free b{color:#047857}
.wrap{padding:0 16px 40px}.card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px;margin-top:18px}
h2{font-size:22px;margin:0 0 8px}h3{font-size:18px;margin:26px 0 4px}
.toc{display:flex;flex-wrap:wrap;gap:8px}.toc a{background:#f4f1fa;border-radius:999px;padding:5px 12px;text-decoration:none;font-size:14px}
.q{border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:12px 0;background:#fff}
.qh{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:6px;font-size:12.5px}
.n{font-weight:800;color:var(--pri)}.tag{background:#fff4e0;color:#b45309;font-weight:700;padding:2px 9px;border-radius:999px}
.tag.m{background:#f1ecff;color:#5b21b6}.lvl{background:#f4f1fa;color:var(--mut);padding:2px 9px;border-radius:999px}
ol.o{list-style:upper-alpha;margin:8px 0 4px;padding-left:26px}ol.o li{padding:2px 0}
details{margin-top:8px}summary{cursor:pointer;font-weight:700;color:var(--ok)}
.ans{background:#ecfdf5;border-radius:10px;padding:10px 14px;margin-top:8px}.ans p{margin:4px 0}
.why{color:var(--mut);font-size:14px;margin:0 0 6px}
.cta{display:inline-block;background:var(--pri);color:#fff;text-decoration:none;font-weight:700;padding:11px 18px;border-radius:12px;margin:6px 8px 0 0}
.cta.o{background:#fff;color:var(--pri);border:2px solid var(--pri)}
.katex{font-size:1.04em}.q svg,.q img{max-width:100%;height:auto}.katex-display{overflow-x:auto;overflow-y:hidden}
footer{text-align:center;color:var(--mut);font-size:13.5px;padding:24px}
"""

LEVEL = {"E": "Easy", "M": "Medium", "H": "Hard"}

def q_html(i, q):
    src = q.get("src")
    tag = f'<span class="tag">PYQ · {html.escape(src)}</span>' if src else '<span class="tag m">MindSkyra 2027-pattern question</span>'
    lvl = f'<span class="lvl">{LEVEL.get(q.get("d"), "")}</span>' if q.get("d") in LEVEL else ""
    if "o" in q:
        opts = "<ol class='o'>" + "".join(f"<li>{o}</li>" for o in q["o"]) + "</ol>"
        ans = f'Correct option: <b>({"ABCD"[q["a"]]})</b> {q["o"][q["a"]]}'
    else:
        opts = '<p class="mut sm" style="margin:6px 0">Numerical-value question — answer is an integer.</p>'
        ans = f'Answer: <b>{q["a"]}</b>'
    steps = "".join(f"<p>{s}</p>" for s in q["sol"])
    return (f'<article class="q" id="q{i}"><div class="qh"><span class="n">Q{i}.</span>{tag}{lvl}</div>'
            f'<div>{q["q"]}</div>{opts}<details><summary>Show answer &amp; solution</summary>'
            f'<div class="ans"><p>{ans}</p>{steps}</div></details></article>')

def build(exam, pools, plan, cfg):
    bykey = {}
    for qs in pools:
        for q in qs:
            bykey.setdefault((q["s"], q["u"]), []).append(q)
    # PYQs first (newest year first), then 2027-pattern questions
    for v in bykey.values():
        v.sort(key=lambda q: (0, -int(q["y"])) if q.get("y") else (1, 0))
    body, toc, ld_items, n, total = "", "", [], 0, 0
    for subj, units in plan.items():
        sid = subj.lower()
        toc += f'<a href="#{sid}">{subj}</a>'
        body += f'<section class="card" id="{sid}"><h2>{subj} — most expected chapters &amp; questions</h2>'
        for u, why in units:
            qs = bykey.get((subj, u), [])[: cfg["per_unit"]]
            if not qs:
                continue
            title = qs[0]["ut"]
            body += f'<h3>{html.escape(title)}</h3>'
            if " — " in why:
                body += f'<p class="why">{html.escape(why)}</p>'
            for q in qs:
                n += 1
                body += q_html(n, q)
            ld_items.append(f"{subj}: {title}")
        body += "</section>"
    total = n
    canon = SITE + cfg["path"]
    faqs = cfg["faqs"](total)
    ld = [
     {"@context": "https://schema.org", "@type": "LearningResource", "name": cfg["h1"], "url": canon, "description": cfg["desc"],
      "learningResourceType": "Practice questions with solutions", "educationalLevel": "Class 11–12", "inLanguage": "en-IN",
      "isAccessibleForFree": True, "conditionsOfAccess": "Free. No login, no sign-up, no phone number required.",
      "teaches": ld_items, "datePublished": "2026-12-08", "dateModified": "2026-12-08",
      "provider": {"@type": "EducationalOrganization", "name": "MindSkyra Institute", "url": SITE + "/"}},
     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": cfg["hubname"], "item": SITE + cfg["hub"]},
        {"@type": "ListItem", "position": 3, "name": cfg["crumb"], "item": canon}]},
     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs]},
    ]
    faq = "".join(f"<h3 style='font-size:16px;margin:16px 0 4px'>{html.escape(q)}</h3><p class='mut' style='margin:0'>{a}</p>" for q, a in faqs)
    ctas = "".join(f'<a class="cta{" o" if i else ""}" href="{h}">{t}</a>' for i, (h, t) in enumerate(cfg["ctas"]))
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{cfg["title"]}</title>
<meta name="description" content="{html.escape(cfg["desc"])}">
<meta name="keywords" content="{cfg["kw"]}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{canon}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="article"><meta property="og:title" content="{cfg["title"]}"><meta property="og:description" content="{html.escape(cfg["desc"])}">
<meta property="og:url" content="{canon}"><meta property="og:site_name" content="MindSkyra Institute"><meta property="og:image" content="{SITE}/assets/og-cover.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/free-library/katex/katex.min.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>
<style>:root{{--g1:{cfg["g1"]};--g2:{cfg["g2"]}}}{CSS}</style></head><body>
<header class="top"><b><a href="/">MindSkyra Institute</a></b><span class="sp"></span><a href="{cfg["hub"]}">{cfg["hubshort"]}</a><a href="/free-library.html">Free library</a></header>
<section class="hero"><div class="in">
 <nav class="sm" style="opacity:.85"><a href="/" style="color:#fff">Home</a> › <a href="{cfg["hub"]}" style="color:#fff">{cfg["hubname"]}</a> › {html.escape(cfg["crumb"])}</nav>
 <h1>{cfg["h1"]}</h1>
 <p>{cfg["sub"].format(n=total)}</p>
 <div class="chips">{cfg["chips"]}</div>
</div></section>
<main class="wrap">
 <div class="free">✅ <b>Really free.</b> No login, no sign-up, no phone number, no OTP, no Google account, no app download. Just open the page and study — on mobile or computer.</div>
 <section class="card"><h2>How these questions were chosen</h2>
  <p>{cfg["how"]}</p>
  <p class="mut sm">Nobody knows the actual 2027 paper. These are high-probability questions: the concepts below come back again and again, so practising them gives the best return for your time.</p>
  <div class="toc">{toc}</div>
  <div style="margin-top:12px">{ctas}</div></section>
 {body}
 <section class="card"><h2>Frequently asked questions</h2>{faq}
  <div style="margin-top:16px">{ctas}</div></section>
</main>
<footer>© MindSkyra Institute, Uttam Nagar, Pune · <a href="/">mindskyra.com</a> · <a href="{cfg["hub"]}">{cfg["hubshort"]}</a> · <a href="/free-library.html">Free study library</a><br>{FREE}</footer>
<script src="/visitors.js" async></script></body></html>'''
    out = os.path.join(ROOT, cfg["path"].lstrip("/"))
    open(out, "w").write(page)
    print(f"{cfg['path']}: {total} questions, {len(page)//1024} KB")
    return total

def main():
    jee = build("JEE Main", [load("jee-main/pyq-mock-test-2.html"), load("jee-main/mock-test-1.html")], JEE_UNITS, {
     "path": "/jee-main/most-expected-questions-2027.html", "hub": "/jee-main/", "hubname": "JEE Main mock tests & PYQs", "hubshort": "JEE Main tests",
     "crumb": "Most expected questions 2027", "per_unit": 3, "g1": "linear-gradient(90deg,#3b0764,#5b21b6)", "g2": "linear-gradient(135deg,#3b0764,#6d28d9 60%,#7c3aed)",
     "title": "JEE Main 2027 Most Expected Questions with Solutions (PYQ-Based, Free, No Login) | MindSkyra",
     "desc": "JEE Main 2027 most expected questions from high-weightage chapters of Physics, Chemistry and Maths — real JEE Main PYQs 2021–2026 with date and shift plus 2027-pattern questions, each with a step-by-step solution. 100% free, no login, no phone number.",
     "kw": "JEE Main 2027 most expected questions, JEE Main 2027 important questions, JEE Main expected questions, JEE Main PYQ, JEE Main previous year questions with solutions, JEE Main 2027 PYQ, important chapters JEE Main 2027, free JEE Main questions no login",
     "h1": "JEE Main 2027 Most Expected Questions — with Solutions (Free)",
     "sub": "{n} high-probability questions from the highest-weightage chapters of the NTA 2027 syllabus. Real JEE Main PYQs (2021–2026, with exam date and shift) plus 2027-pattern questions. Every question has a step-by-step solution.",
     "chips": "<span>Physics · Chemistry · Maths</span><span>Real PYQs 2021–2026</span><span>Step-by-step solutions</span><span>Free · no login</span>",
     "how": "We took the chapters that carry the most marks in recent JEE Main papers and that are in the official NTA JEE (Main) 2027 syllabus, then picked real previous-year questions on the concepts that repeat most often. Where a chapter needed more coverage we added a MindSkyra question on the 2027 pattern. Tap <b>Show answer &amp; solution</b> under any question.",
     "ctas": [("/jee-main/pyq-mock-test-2.html", "Take the full PYQ mock test (timer + score) →"), ("/jee-main/mock-test-1.html", "JEE Main 2027 full mock test")],
     "faqs": lambda n: [
      ("What are the most expected questions for JEE Main 2027?", f"Questions from high-weightage chapters: Electrostatics, Current Electricity, Magnetism, EMI & AC, Optics and Modern Physics in Physics; Chemical Bonding, Coordination Compounds, d- and p-Block, Electrochemistry and Kinetics in Chemistry; Integral Calculus, Coordinate Geometry, Matrices, Probability and Sequences in Maths. This page has {n} such questions with solutions."),
      ("Are these real JEE Main previous year questions?", "Questions tagged PYQ were asked in JEE Main 2021–2026 and show the exam date and shift. Questions tagged “2027-pattern” are MindSkyra’s own questions on the same concepts."),
      ("Do I need to log in or give my phone number?", "No. Everything on MindSkyra’s JEE pages is free and open — no login, no sign-up, no phone number, no OTP and no Google account."),
      ("Is the JEE Main 2027 syllabus the same as 2026?", "Yes. NTA reported no change; the official 2027 syllabus has 54 units (20 Physics, 20 Chemistry, 14 Maths). Only current-syllabus topics are used here."),
      ("How should I use these questions?", "Solve each question first, then open the solution. After that, take the full JEE Main PYQ mock test with a 3-hour timer to check your speed and score."),
     ]})
    neet = build("NEET", [load("neet/pyq-mock-test-1.html")], NEET_UNITS, {
     "path": "/neet/most-expected-questions-2027.html", "hub": "/neet/", "hubname": "NEET PYQ mock tests", "hubshort": "NEET tests",
     "crumb": "Most expected questions 2027", "per_unit": 3, "g1": "linear-gradient(90deg,#064e3b,#047857)", "g2": "linear-gradient(135deg,#064e3b,#047857 60%,#059669)",
     "title": "NEET 2027 Most Expected Questions with Solutions (PYQ-Based, Free, No Login) | MindSkyra",
     "desc": "NEET 2027 most expected questions from high-yield chapters of Physics, Chemistry, Botany and Zoology — real NEET PYQs 2020–2026 with step-by-step solutions. 100% free, no login, no phone number.",
     "kw": "NEET 2027 most expected questions, NEET 2027 important questions, NEET expected questions, NEET PYQ, NEET previous year questions with solutions, NEET 2027 PYQ, high yield chapters NEET 2027, free NEET questions no login",
     "h1": "NEET 2027 Most Expected Questions — with Solutions (Free)",
     "sub": "{n} high-probability questions from the high-yield chapters of Physics, Chemistry, Botany and Zoology. All are real NEET previous year questions (2020–2026), each with a step-by-step solution.",
     "chips": "<span>Physics · Chemistry · Biology</span><span>Real PYQs 2020–2026</span><span>Step-by-step solutions</span><span>Free · no login</span>",
     "how": "We picked the NEET chapters that carry the most questions in recent papers and are in the current NMC NEET (UG) syllabus, then chose real NEET previous-year questions on the concepts asked again and again. Tap <b>Show answer &amp; solution</b> under any question.",
     "ctas": [("/neet/pyq-mock-test-1.html", "Take the full NEET PYQ mock test (720 marks) →"), ("/neet/", "All NEET tests")],
     "faqs": lambda n: [
      ("What are the most expected chapters for NEET 2027?", f"In Biology: Genetics (Principles of Inheritance, Molecular Basis), Animal Kingdom, Human Reproduction, Reproductive Health, Biotechnology, Evolution, Plant Kingdom and Cell Division. In Physics: Electrostatics, Current Electricity, Magnetism, Modern Physics and Semiconductors. In Chemistry: Atomic Structure, Bonding, Equilibrium, Electrochemistry, Coordination Compounds and p-, d-Block. This page has {n} questions from them."),
      ("Are these real NEET previous year questions?", "Yes. Every question here was asked in a NEET paper from 2020 to 2026 and shows the paper it came from."),
      ("Do I need to log in or give my phone number?", "No. MindSkyra’s NEET questions and tests are completely free — no login, no sign-up, no phone number, no OTP and no Google account."),
      ("How should I use these questions?", "Solve each question first, then open the solution. Then take the full 720-mark NEET PYQ mock test with a 3-hour timer."),
     ]})
    return jee, neet

if __name__ == "__main__":
    main()
