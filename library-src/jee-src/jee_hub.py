#!/usr/bin/env python3
"""/jee-main/ hub page — landing page for "JEE Main mock test" and "JEE Main PYQ" searches.
Lists the tests and the full NTA JEE (Main) 2027 syllabus (54 units). Run after the test pages are built."""
import json, os, re, html
from collections import Counter
from mockgen import ROOT, SITE, SYL

def load_qs(slug):
    s = open(os.path.join(ROOT, "jee-main", slug + ".html")).read()
    return json.loads(re.search(r"const QS=(\[.*?\]);\n", s, re.S).group(1).replace("<\\/", "</"))

TESTS = [
 ("pyq-mock-test-2.html", "JEE Main PYQ Mock Test 2", "Previous year questions · 2021–2026",
  "75 real JEE Main previous-year questions, each tagged with exam date and shift. Year-wise and chapter-wise report.", "PYQ", "#b45309", "#fff4e0"),
 ("mock-test-1.html", "JEE Main 2027 Mock Test 1", "Full-length · NTA 2027 pattern",
  "75 original questions over all 54 units of the 2027 syllabus. Score, chapter analysis and solutions.", "MOCK", "#5b21b6", "#f1ecff"),
]

FAQS = [
 ("Are these JEE Main mock tests free?", "Yes. Every MindSkyra JEE Main mock test and PYQ test is 100% free, needs no login, no sign-up and no phone number, and works on mobile and computer."),
 ("Do I have to give my phone number or Google account?", "No. Unlike most test series, MindSkyra asks for nothing — no phone number, no OTP, no email, no Google sign-in. Open the test and start."),
 ("What are the most expected questions for JEE Main 2027?", "See the free <a href='/jee-main/most-expected-questions-2027.html'>JEE Main 2027 most expected questions</a> page: high-weightage chapter questions (real PYQs 2021–2026 plus 2027-pattern questions) with full solutions."),
 ("What is the JEE Main 2027 exam pattern?", "Paper 1 has 75 questions (25 each in Physics, Chemistry and Mathematics: 20 MCQs + 5 integer-answer questions), 300 marks and 3 hours. A correct answer gets +4 and a wrong answer −1 in both sections, as per the NTA JEE (Main) 2027 Information Bulletin."),
 ("Where can I practise JEE Main previous year questions (PYQs)?", "Take the JEE Main PYQ Mock Test 2 on this page. All 75 questions were asked in JEE Main 2021–2026 and each shows its exam date and shift."),
 ("How many units are in the JEE Main 2027 syllabus?", "54 units: 20 in Physics, 20 in Chemistry and 14 in Mathematics, as listed below from the official NTA syllabus PDF."),
 ("Are there JEE Main 2027 previous year questions?", "Not yet — JEE Main 2027 Session 1 is in January 2027. Our PYQ tests use the latest available papers, 2021–2026."),
]

def main():
    pyq = load_qs("pyq-mock-test-2")
    yrs = Counter(q["y"] for q in pyq)
    cards = "".join(
        f'<a class="tc" href="/jee-main/{h}" style="--c:{c};--cs:{cs}"><span class="tag">{t}</span><h3>{html.escape(n)}</h3>'
        f'<p class="mut sm">{s}</p><p>{d}</p><div class="meta"><span>75 Qs</span><span>300 marks</span><span>3 hours</span><span>+4 / −1</span></div>'
        f'<b class="go">Start test →</b></a>' for h, n, s, d, t, c, cs in TESTS)
    ytab = "".join(f"<tr><td>JEE Main {y}</td><td>{yrs[y]}</td></tr>" for y in sorted(yrs, reverse=True))
    syl = ""
    for s in SYL["subjects"]:
        lis = "".join(
            f'<li><b>Unit {u["n"]}: {html.escape(u["title"])}</b>'
            + (f' <span class="mut sm">· {u["branch"]}</span>' if u.get("branch") else "")
            + '<br><span class="mut sm">' + html.escape("; ".join(t["title"] for t in u["topics"])) + "</span></li>"
            for u in s["units"])
        syl += f'<details{" open" if s["key"]=="physics" else ""}><summary>{s["name"]} — {len(s["units"])} units</summary><ol class="syl">{lis}</ol></details>'
    faq = "".join(f"<h3>{html.escape(q)}</h3><p class='mut'>{a}</p>" for q, a in FAQS)
    canon = SITE + "/jee-main/"
    ld = [
     {"@context": "https://schema.org", "@type": "CollectionPage", "name": "JEE Main Mock Tests & PYQs (Free) — 2027", "url": canon,
      "description": "Free JEE Main mock tests, previous year question (PYQ) tests and 2027 most expected questions with solutions, on the NTA 2027 pattern. No login, no phone number.",
      "mainEntity": {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/jee-main/{t[0]}", "name": t[1]} for i, t in enumerate(TESTS)] + [{"@type": "ListItem", "position": len(TESTS) + 1, "url": f"{SITE}/jee-main/most-expected-questions-2027.html", "name": "JEE Main 2027 Most Expected Questions"}]}},
     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "JEE Main mock tests & PYQs", "item": canon}]},
     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in FAQS]},
    ]
    title = "JEE Main Mock Test 2027 & PYQ Tests – Free Online with Solutions | MindSkyra"
    desc = ("Free JEE Main mock tests and PYQ tests for 2027: full-length 300-mark papers on the NTA pattern, real JEE Main previous year "
            "questions 2021–2026, 2027 most expected questions, instant score and step-by-step solutions. No login, no phone number.")
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="JEE Main mock test, JEE mock test, JEE Main PYQ, JEE PYQ, JEE Main previous year questions, JEE Main 2027 mock test, free JEE mock test online, JEE Main test series, JEE Main 2027 most expected questions, free JEE mock test without login">
<link rel="canonical" href="{canon}"><link rel="icon" href="/favicon-96x96.png">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}"><meta property="og:site_name" content="MindSkyra Institute"><meta name="twitter:card" content="summary">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
:root{{--ink:#1f1b2e;--mut:#6b6480;--line:#e6e1f0;--bg:#f7f5fb;--pri:#5b21b6}}
*{{box-sizing:border-box}}body{{margin:0;font:15.5px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}}
a{{color:var(--pri)}}.mut{{color:var(--mut)}}.sm{{font-size:13.5px}}
.top{{background:linear-gradient(90deg,#3b0764,#5b21b6);color:#fff;padding:12px 20px;display:flex;gap:16px;align-items:center}}.top a{{color:#e9d5ff;text-decoration:none;font-size:14px}}.top .sp{{flex:1}}
.hero{{background:linear-gradient(135deg,#3b0764,#6d28d9 60%,#7c3aed);color:#fff;padding:44px 20px 52px}}
.hero .in,.wrap{{max-width:1080px;margin:0 auto}}.hero h1{{font-size:clamp(26px,4vw,40px);margin:6px 0 10px;line-height:1.2}}.hero p{{max-width:760px;opacity:.92;margin:0}}
.chips{{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}}.chips span{{background:rgba(255,255,255,.14);padding:6px 12px;border-radius:999px;font-size:13.5px}}
.wrap{{padding:0 20px 40px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;margin-top:-30px}}
.tc{{display:block;background:#fff;border:1px solid var(--line);border-top:4px solid var(--c);border-radius:16px;padding:22px;text-decoration:none;color:var(--ink);box-shadow:0 10px 30px rgba(60,20,120,.08);transition:transform .15s}}
.tc:hover{{transform:translateY(-3px)}}.tc h3{{margin:8px 0 2px;font-size:20px}}.tag{{background:var(--cs);color:var(--c);font-weight:800;font-size:12px;padding:4px 10px;border-radius:999px;letter-spacing:.04em}}
.meta{{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0}}.meta span{{background:#f4f1fa;border-radius:8px;padding:3px 9px;font-size:13px}}.go{{color:var(--c)}}
.card{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px;margin-top:18px}}h2{{font-size:22px;margin:0 0 10px}}h3{{font-size:16.5px;margin:18px 0 4px}}
table{{border-collapse:collapse}}td,th{{padding:7px 14px;border-bottom:1px solid var(--line);text-align:left}}
details{{border:1px solid var(--line);border-radius:12px;padding:10px 16px;margin:10px 0;background:#fcfbfe}}summary{{font-weight:700;cursor:pointer;font-size:16.5px}}
ol.syl{{list-style:none;padding:0;margin:10px 0 0}}ol.syl li{{padding:8px 0;border-top:1px dashed var(--line)}}
.two{{display:grid;grid-template-columns:1.2fr 1fr;gap:18px}}@media(max-width:800px){{.two{{grid-template-columns:1fr}}}}
footer{{text-align:center;color:var(--mut);font-size:13.5px;padding:24px}}
</style></head><body>
<header class="top"><b>MindSkyra Institute</b><span class="sp"></span><a href="/">Home</a><a href="/jee.html">JEE guide</a><a href="/free-library.html">Free library</a></header>
<section class="hero"><div class="in">
 <nav class="sm" style="opacity:.85"><a href="/" style="color:#e9d5ff">Home</a> › JEE Main mock tests &amp; PYQs</nav>
 <h1>JEE Main Mock Tests &amp; PYQ Tests 2027 — Free, with Solutions</h1>
 <p>Full-length JEE Main mock tests on the official NTA 2027 pattern and PYQ tests built from real JEE Main previous year questions (2021–2026). Take them in a real exam-style interface, then see your score, year-wise and chapter-wise analysis and a step-by-step solution for every question.</p>
 <div class="chips"><span>75 questions · 300 marks</span><span>3-hour timer</span><span>+4 / −1 marking</span><span>NTA CBT-style palette</span><span>Free · no login · no phone number</span></div>
</div></section>
<main class="wrap">
 <div class="grid">{cards}</div>
 <a class="card" href="/jee-main/most-expected-questions-2027.html" style="display:block;text-decoration:none;color:inherit;border-left:5px solid #b45309">
  <span class="tag" style="--c:#b45309;--cs:#fff4e0">NEW · FREE</span><h2 style="margin-top:8px">JEE Main 2027 Most Expected Questions — with Solutions</h2>
  <p class="mut" style="margin:0">High-probability questions from the highest-weightage chapters: real JEE Main PYQs 2021–2026 plus 2027-pattern questions, every one with a step-by-step solution. Read them right on the page. <b style="color:#b45309">Open →</b></p></a>
 <p class="card" style="background:#ecfdf5;border-color:#a7f3d0;color:#065f46;margin-top:18px">✅ <b>Really free:</b> no login, no sign-up, no phone number, no OTP and no Google account — on every MindSkyra test and question page.</p>
 <div class="two">
  <section class="card"><h2>JEE Main PYQs in PYQ Mock Test 2</h2><p class="mut">Questions per year in the PYQ test — every one shows its exam date and shift:</p>
   <table><tr><th>Year</th><th>Questions</th></tr>{ytab}</table>
   <p class="sm mut" style="margin-top:12px">Questions are reworded with the original data; options and solutions are MindSkyra’s own. Only topics in the current syllabus are included.</p></section>
  <section class="card"><h2>JEE Main 2027 exam pattern</h2>
   <table><tr><td>Questions</td><td><b>75</b> (25 per subject)</td></tr><tr><td>Per subject</td><td>20 MCQs + 5 integer answers</td></tr>
   <tr><td>Marks</td><td><b>300</b> (100 per subject)</td></tr><tr><td>Marking</td><td>+4 correct, −1 wrong (both sections)</td></tr><tr><td>Duration</td><td>3 hours</td></tr></table>
   <p class="sm mut" style="margin-top:12px">Source: NTA JEE (Main) 2027 Information Bulletin.</p></section>
 </div>
 <section class="card"><h2>JEE Main 2027 syllabus — all 54 units</h2>
  <p class="mut">From the official NTA “Syllabus for JEE (Main) - 2027” (Paper 1). Every MindSkyra JEE test covers these units only.</p>{syl}
  <p class="sm"><a href="/jee.html">Chapter-wise weightage and strategy →</a></p></section>
 <section class="card"><h2>Frequently asked questions</h2>{faq}</section>
</main>
<footer>© MindSkyra Institute · <a href="/">mindskyra.com</a> · <a href="/free-library.html">Free study library</a> · <a href="/jee.html">JEE Main guide</a></footer>
<script src="/visitors.js" async></script></body></html>'''
    open(os.path.join(ROOT, "jee-main", "index.html"), "w").write(page)
    print("hub /jee-main/ written;", dict(yrs))

if __name__ == "__main__":
    main()
