#!/usr/bin/env python3
"""/neet/ hub page — landing page for "NEET PYQ", "NEET mock test" and "NEET PYQ mock test" searches."""
import json, os, re, html
from collections import Counter
from mockgen import ROOT, SITE
from neet_pyq_mock_1 import ORDER, LEAF, LEAF_BG

def load_qs(slug):
    s = open(os.path.join(ROOT, "neet", slug + ".html")).read()
    return json.loads(re.search(r"const QS=(\[.*?\]);\n", s, re.S).group(1).replace("<\\/", "</"))

FAQS = [
 ("Is the NEET PYQ mock test free?", "Yes. It is 100% free, needs no login, no sign-up and no phone number, and works on mobile and computer."),
 ("Do I have to give my phone number or Google account?", "No. MindSkyra asks for nothing — no phone number, no OTP, no email, no Google sign-in. Open the test and start."),
 ("What are the most expected questions for NEET 2027?", "See the free <a href='/neet/most-expected-questions-2027.html'>NEET 2027 most expected questions</a> page: real NEET PYQs from the high-yield chapters with full solutions."),
 ("What is the NEET 2026 exam pattern?", "180 compulsory multiple-choice questions — 45 each in Physics, Chemistry, Botany and Zoology — for 720 marks in 3 hours. A correct answer gets +4 and a wrong answer −1."),
 ("Are these real NEET previous year questions?", "Yes. Every question in the PYQ mock test was asked in a NEET paper from 2020 to 2026 (including NEET 2024 Re-exam and Re-NEET 2026) and shows its paper. Wording and options are MindSkyra’s; solutions are our own."),
 ("Will I see my score and solutions?", "Yes. When you submit you get your score out of 720, section-wise, chapter-wise and year-wise analysis, and a step-by-step solution for every question."),
 ("Does the test include deleted NEET syllabus?", "No. Only chapters in the current NMC NEET (UG) syllabus are included."),
]

def main():
    qs = load_qs("pyq-mock-test-1")
    yrs = Counter(q["y"] for q in qs); papers = Counter(q["src"] for q in qs)
    ptab = "".join(f"<tr><td>{html.escape(p)}</td><td>{n}</td></tr>" for p, n in sorted(papers.items(), key=lambda x: (re.search(r'20\d\d', x[0]).group(0), x[0]), reverse=True))
    chap = "".join(f'<details{" open" if s == "Botany" else ""}><summary>{s} — {len(ORDER[s])} chapters in this test</summary><p class="mut sm">{" · ".join(html.escape(c) for c in ORDER[s])}</p></details>' for s in ORDER)
    faq = "".join(f"<h3>{html.escape(q)}</h3><p class='mut'>{a}</p>" for q, a in FAQS)
    canon = SITE + "/neet/"
    ld = [
     {"@context": "https://schema.org", "@type": "CollectionPage", "name": "NEET PYQ Mock Tests (Free) — 720 Marks", "url": canon,
      "description": "Free NEET PYQ mock tests: full 720-mark papers of NEET previous year questions 2020–2026 with timer, score and solutions.",
      "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": 1, "url": f"{SITE}/neet/pyq-mock-test-1.html", "name": "NEET PYQ Mock Test 1"}, {"@type": "ListItem", "position": 2, "url": f"{SITE}/neet/most-expected-questions-2027.html", "name": "NEET 2027 Most Expected Questions"}]}},
     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "NEET mock tests & PYQs", "item": canon}]},
     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in FAQS]},
    ]
    title = "NEET PYQ Mock Test (720 Marks) – Free NEET Previous Year Questions 2020–2026 with Solutions | MindSkyra"
    desc = ("Free NEET PYQ mock test online: 180 real NEET previous year questions (2020–2026, incl. Re-NEET 2026), 720 marks, 3-hour timer, "
            "+4/−1 marking, instant score, chapter-wise and year-wise analysis and full solutions.")
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="NEET PYQ, NEET PYQ mock test, NEET mock test, NEET previous year questions, NEET mock test 720 marks, free NEET mock test online, NEET test series, NEET 2026 PYQ, NEET 2025 PYQ">
<link rel="canonical" href="{canon}"><link rel="icon" href="/favicon-96x96.png">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="MindSkyra Institute"><meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
:root{{--ink:#17301f;--mut:#5b6f62;--line:#dfe9e2;--pri:#166534}}
*{{box-sizing:border-box}}body{{margin:0;font:15.5px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:#f4f8f3 url("data:image/svg+xml,{LEAF_BG}") repeat;background-size:220px}}
a{{color:var(--pri)}}.mut{{color:var(--mut)}}.sm{{font-size:13.5px}}
.top{{background:#14532d url("data:image/svg+xml,{LEAF}") repeat;background-size:90px;color:#fff;padding:12px 20px;display:flex;gap:16px;align-items:center}}.top a{{color:#bbf7d0;text-decoration:none;font-size:14px}}.top .sp{{flex:1}}
.hero{{background:linear-gradient(135deg,#14532d,#166534 55%,#15803d) ;color:#fff;padding:46px 20px 56px;position:relative;overflow:hidden}}
.hero::after{{content:"";position:absolute;right:-60px;bottom:-80px;width:360px;height:360px;opacity:.18;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M10 90C10 45 45 10 90 10c0 45-35 80-80 80z' fill='%2386efac'/%3E%3Cpath d='M10 90L90 10M30 70l3-20M30 70l20-3M50 50l3-20M50 50l20-3M68 32l2-14M68 32l14-2' stroke='%2314532d' stroke-width='2' fill='none'/%3E%3C/svg%3E") no-repeat center/contain}}
.hero .in,.wrap{{max-width:1080px;margin:0 auto;position:relative;z-index:1}}.hero h1{{font-size:clamp(26px,4vw,40px);margin:6px 0 10px;line-height:1.2}}.hero p{{max-width:760px;opacity:.93;margin:0}}
.chips{{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}}.chips span{{background:rgba(255,255,255,.14);padding:6px 12px;border-radius:999px;font-size:13.5px}}
.wrap{{padding:0 20px 40px}}
.tc{{display:flex;gap:22px;flex-wrap:wrap;align-items:center;background:#fff;border:1px solid var(--line);border-top:5px solid #166534;border-radius:18px;padding:26px;margin-top:-34px;text-decoration:none;color:var(--ink);box-shadow:0 14px 36px rgba(20,83,45,.12);transition:transform .15s}}
.tc:hover{{transform:translateY(-3px)}}.tc h2{{margin:6px 0 4px;font-size:24px}}.tag{{background:#dcfce7;color:#166534;font-weight:800;font-size:12px;padding:4px 10px;border-radius:999px;letter-spacing:.04em}}
.meta{{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0 0}}.meta span{{background:#f0f7f1;border-radius:8px;padding:4px 10px;font-size:13px}}
.go{{background:#166534;color:#fff;font-weight:700;padding:13px 22px;border-radius:12px;white-space:nowrap}}
.card{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px;margin-top:18px;box-shadow:0 6px 22px rgba(22,101,52,.05)}}h2{{font-size:22px;margin:0 0 10px}}h3{{font-size:16.5px;margin:18px 0 4px}}
table{{border-collapse:collapse}}td,th{{padding:7px 14px;border-bottom:1px solid var(--line);text-align:left}}
details{{border:1px solid var(--line);border-radius:12px;padding:10px 16px;margin:10px 0;background:#f9fcf9}}summary{{font-weight:700;cursor:pointer}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:18px}}@media(max-width:800px){{.two{{grid-template-columns:1fr}}}}
footer{{text-align:center;color:var(--mut);font-size:13.5px;padding:24px}}
</style></head><body>
<header class="top"><b>🌿 MindSkyra Institute</b><span class="sp"></span><a href="/">Home</a><a href="/jee-main/">JEE tests</a><a href="/free-library.html">Free library</a></header>
<section class="hero"><div class="in">
 <nav class="sm" style="opacity:.85"><a href="/" style="color:#bbf7d0">Home</a> › NEET mock tests &amp; PYQs</nav>
 <h1>NEET PYQ Mock Test — 720 Marks, Free, with Solutions</h1>
 <p>Practise a full NEET paper built only from <b>NEET previous year questions (2020–2026)</b>. Real exam timing, +4/−1 marking and an OMR-style question palette — then see your score out of 720, your weak chapters and a clear solution for every question.</p>
 <div class="chips"><span>180 questions · 720 marks</span><span>3-hour timer</span><span>+4 / −1</span><span>Physics · Chemistry · Botany · Zoology</span><span>Free · no login · no phone number</span></div>
</div></section>
<main class="wrap">
 <a class="tc" href="/neet/pyq-mock-test-1.html"><div style="flex:1;min-width:260px"><span class="tag">FREE · PYQ · LIVE</span><h2>NEET PYQ Mock Test 1</h2>
  <p class="mut" style="margin:0">180 questions from NEET 2020–2026 papers, each tagged with its paper. Section-wise, chapter-wise and year-wise report after you submit.</p>
  <div class="meta"><span>180 Qs</span><span>720 marks</span><span>3 hours</span><span>+4 / −1</span><span>Diagrams redrawn</span></div></div>
  <span class="go">Start test →</span></a>
 <a class="card" href="/neet/most-expected-questions-2027.html" style="display:block;text-decoration:none;color:inherit;border-left:5px solid #047857">
  <b style="color:#047857;font-size:12px;letter-spacing:.04em">NEW · FREE</b><h2 style="margin-top:6px">NEET 2027 Most Expected Questions — with Solutions</h2>
  <p class="mut" style="margin:0">High-yield NEET previous year questions (2020–2026) from the chapters asked most, every one with a step-by-step solution. Read them right on the page. <b style="color:#047857">Open →</b></p></a>
 <p class="card" style="background:#ecfdf5;border-color:#a7f3d0;color:#065f46">✅ <b>Really free:</b> no login, no sign-up, no phone number, no OTP and no Google account.</p>
 <div class="two">
  <section class="card"><h2>Questions by NEET paper</h2><p class="mut">Every question shows the paper it came from:</p>
   <table><tr><th>Paper</th><th>Questions</th></tr>{ptab}</table></section>
  <section class="card"><h2>NEET 2026 exam pattern</h2>
   <table><tr><td>Questions</td><td><b>180</b>, all compulsory</td></tr><tr><td>Per section</td><td>45 each: Physics, Chemistry, Botany, Zoology</td></tr>
   <tr><td>Marks</td><td><b>720</b></td></tr><tr><td>Marking</td><td>+4 correct, −1 wrong, 0 blank</td></tr><tr><td>Duration</td><td>3 hours (180 minutes)</td></tr></table>
   <p class="sm mut" style="margin-top:12px">As announced by NTA for NEET (UG) 2026.</p></section>
 </div>
 <section class="card"><h2>Chapters covered</h2><p class="mut">Questions are picked chapter by chapter from the current NMC NEET (UG) syllabus — deleted topics are left out.</p>{chap}</section>
 <section class="card"><h2>Frequently asked questions</h2>{faq}</section>
</main>
<footer>© MindSkyra Institute · <a href="/">mindskyra.com</a> · <a href="/free-library.html">Free study library</a> · <a href="/jee-main/">JEE Main mock tests</a></footer>
<script src="/visitors.js" async></script></body></html>'''
    open(os.path.join(ROOT, "neet", "index.html"), "w").write(page)
    print("hub /neet/ written;", dict(sorted(yrs.items())))

if __name__ == "__main__":
    main()
