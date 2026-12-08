"""Shared builder for JEE Main full mock tests (static page + CBT engine).

A question is a tuple:
    (unit, difficulty, statement, correct, wrong_options_or_None, solution_steps)          – original question
    (source, unit, difficulty, statement, correct, wrong_options_or_None, solution_steps)  – PYQ, source like
        "JEE Main 2025 · 28 Jan · Shift 2 (Evening)"
wrong_options None  → Section B integer question; `correct` is the integer as a string.
"""
import json, os, random, re, subprocess, html
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SITE = "https://www.mindskyra.com"
SYL = json.load(open(os.path.join(ROOT, "exam-data", "jee-main", "syllabus-2027.json")))
UNIT = {s["name"]: {u["n"]: u["title"] for u in s["units"]} for s in SYL["subjects"]}
SUBJ = ("Physics", "Chemistry", "Mathematics")

def _render(strings):
    out = subprocess.run(["node", os.path.join(HERE, "..", "katex-render.js")], input=json.dumps(strings),
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)

def _norm(t):
    if isinstance(t[0], str):
        src, u, d, q, a, w, sol = t
    else:
        src = None; u, d, q, a, w, sol = t
    return src, u, d, q, a, w, sol

def build_questions(data, seed, all_units=True):
    qs = []
    for subj in SUBJ:
        items = [_norm(t) for t in data[subj]]
        mcq = [i for i in items if i[5] is not None]; num = [i for i in items if i[5] is None]
        assert len(mcq) == 20 and len(num) == 5, (subj, len(mcq), len(num))
        if all_units:
            missing = set(UNIT[subj]) - {i[1] for i in items}
            assert not missing, (subj, "units not covered", missing)
        rng = random.Random(seed + subj)
        for src, u, d, q, ans, wrong, sol in mcq + num:
            assert u in UNIT[subj], (subj, u)
            it = {"s": subj, "u": u, "ut": UNIT[subj][u], "d": d, "q": q, "sol": sol, "sec": "A" if wrong else "B"}
            if src:
                it["src"] = src
                m = re.search(r"(20\d\d)", src); it["y"] = m.group(1)
            if wrong:
                assert len(set([ans] + wrong)) == 4, q[:60]
                opts = [ans] + wrong; rng.shuffle(opts)
                it["o"] = opts; it["a"] = opts.index(ans)
            else:
                assert re.fullmatch(r"-?\d+", ans), ans
                it["a"] = int(ans)
            qs.append(it)
    flat = []
    for it in qs:
        flat += [it["q"]] + it.get("o", []) + it["sol"]
    r = iter(_render(flat))
    for it in qs:
        it["q"] = next(r)
        if "o" in it: it["o"] = [next(r) for _ in it["o"]]
        it["sol"] = [next(r) for _ in it["sol"]]
    return qs

def static_block(qs, intro_html, faqs):
    """Crawlable summary of the paper: chapter coverage table + FAQ (rendered under the start card)."""
    rows = defaultdict(lambda: {"n": 0, "years": set()})
    for q in qs:
        k = (SUBJ.index(q["s"]), q["u"]); rows[k]["n"] += 1; rows[k]["t"] = q["ut"]; rows[k]["s"] = q["s"]
        if q.get("y"): rows[k]["years"].add(q["y"])
    has_y = any(q.get("y") for q in qs)
    tr = "".join(
        f'<tr><td>{v["s"]}</td><td>Unit {k[1]} · {html.escape(v["t"])}</td><td>{v["n"]}</td>'
        + (f'<td>{", ".join(sorted(v["years"], reverse=True))}</td>' if has_y else "") + "</tr>"
        for k, v in sorted(rows.items()))
    head = "<tr><th>Subject</th><th>Syllabus unit (NTA 2027)</th><th>Qs</th>" + ("<th>Asked in</th>" if has_y else "") + "</tr>"
    faq = "".join(f"<h3 style='font-size:16px;margin:16px 0 4px'>{html.escape(q)}</h3><p class='mut' style='margin:0'>{a}</p>" for q, a in faqs)
    return (f'<section class="card static">{intro_html}<h2>Chapter-wise coverage of this paper</h2>'
            f'<div style="overflow-x:auto"><table>{head}{tr}</table></div>'
            f'<h2>Frequently asked questions</h2>{faq}'
            f'<p class="mut" style="font-size:13px;margin-top:18px">More: <a href="/jee-main/">all JEE Main mock tests &amp; PYQs</a> · '
            f'<a href="/jee.html">JEE Main syllabus &amp; weightage guide</a> · <a href="/free-library.html">Free study library</a></p></section>')

def write_page(slug, cfg, qs):
    tpl = open(os.path.join(HERE, "mock_template.html")).read()
    canon = f"{SITE}{cfg.get('hub', '/jee-main/')}{slug}.html"
    ld = [
        {"@context": "https://schema.org", "@type": "Quiz", "name": cfg["h1"], "description": cfg["desc"], "url": canon,
         "educationalLevel": cfg.get("level", "Class 11–12 / JEE Main"), "learningResourceType": "Practice test", "inLanguage": "en-IN",
         "isAccessibleForFree": True, "numberOfQuestions": len(qs), "timeRequired": "PT3H",
         "about": [{"@type": "Thing", "name": s} for s in cfg.get("subjects", SUBJ)],
         "provider": {"@type": "EducationalOrganization", "name": "MindSkyra Institute", "url": SITE + "/"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": cfg.get("hubld", "JEE Main mock tests & PYQs"), "item": SITE + cfg.get("hub", "/jee-main/")},
            {"@type": "ListItem", "position": 3, "name": cfg["crumb"], "item": canon}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in cfg["faqs"]]},
    ]
    jee_stats = ('<div class="grid3" style="margin:18px 0">\n   <div class="stat"><div class="mut">Questions</div><div class="v">75</div><div class="mut">25 per subject</div></div>\n'
                 '   <div class="stat"><div class="mut">Maximum marks</div><div class="v">300</div><div class="mut">100 per subject</div></div>\n'
                 '   <div class="stat"><div class="mut">Duration</div><div class="v">3 hours</div><div class="mut">auto-submits at 0:00</div></div>\n  </div>')
    jee_ins = ("<li>Each subject has <b>Section A</b> (20 multiple-choice questions, one correct option) and <b>Section B</b> (5 numerical questions — enter an <b>integer</b>).</li>"
               "<li>Marking for both sections: <b>+4</b> for a correct answer, <b>−1</b> for a wrong answer, <b>0</b> if not answered.</li>"
               "<li><b>Save &amp; Next</b> saves your answer. <b>Mark for Review</b> flags a question; a marked question that has an answer is still evaluated.</li>"
               "<li>Use the question palette to jump to any question. Your answers are saved on this device, so a page refresh does not lose them.</li>"
               "<li>After submitting you will see your score, subject-wise and chapter-wise analysis, and the full solution of every question.</li>")
    rep = {"__TITLE__": cfg["title"], "__DESC__": cfg["desc"], "__KW__": cfg["kw"], "__CANON__": canon,
           "__HEADER__": cfg["header"], "__CRUMB__": html.escape(cfg["crumb"]), "__H1__": cfg["h1"], "__SUB__": cfg["sub"],
           "__NOTE__": cfg["note"], "__KEY__": cfg["key"],
           "__JSONLD__": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"),
           "__STATIC__": cfg.get("static") or static_block(qs, cfg["intro"], cfg["faqs"]),
           "__STATS__": cfg.get("stats", jee_stats), "__INS__": cfg.get("ins", jee_ins),
           "__DUR__": str(cfg.get("dur", 3 * 60 * 60)), "__SUBJS__": json.dumps(cfg.get("subjects", list(SUBJ))),
           "__MAXT__": str(cfg.get("maxt", 300)), "__PER__": str(cfg.get("per", 100)), "__THEME__": cfg.get("theme", ""),
           "__HUB__": cfg.get("hub", "/jee-main/"), "__HUBNAME__": cfg.get("hubname", "JEE Main tests &amp; PYQs"),
           "__EXITTXT__": cfg.get("exittxt", "All JEE tests"), "__EXAM__": cfg.get("exam", "JEE Main")}
    for k, v in rep.items():
        assert k in tpl, k
        tpl = tpl.replace(k, v)
    page = tpl.replace("/*__DATA__*/", "const QS=" + json.dumps(qs, ensure_ascii=False).replace("</", "<\\/") + ";")
    outdir = os.path.join(ROOT, cfg.get("hub", "/jee-main/").strip("/"))
    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir, slug + ".html"), "w").write(page)
    c = Counter(q["s"] for q in qs); yrs = Counter(q.get("y") for q in qs if q.get("y"))
    print(f"{slug}: {len(qs)} Qs {dict(c)} · answer positions {dict(Counter(q['a'] for q in qs if q['sec']=='A'))}"
          + (f" · years {dict(sorted(yrs.items()))}" if yrs else ""))
