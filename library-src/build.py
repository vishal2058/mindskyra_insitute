#!/usr/bin/env python3
"""
MindSkyra Free Library — static page generator
==============================================
Turns library-src/library.json + library-src/chapters/*.html into fast, SEO-ready HTML pages:

  /free-library.html                                   (library home)
  /free-library/<class>.html                           (e.g. ssc-class-10.html — all subjects & chapters)
  /free-library/<class>/<subject>-<chapter-slug>.html  (one page per chapter)

HOW TO ADD A NEW CHAPTER
  1. Write the notes as HTML in library-src/chapters/<name>.html (copy the gravitation file as a template).
  2. In library.json, on that chapter add: "file", "description", "keywords", "toc", "formulas", "dpp", "important".
  3. Run:  python3 library-src/build.py      (also refreshes sitemap.xml)
  4. Commit & push — Vercel publishes automatically.
"""
import json, html, os, re, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'library-src')
DATA = json.load(open(os.path.join(SRC, 'library.json'), encoding='utf-8'))
SITE = DATA['site']
TODAY = datetime.date.today().isoformat()
WA = '917058623898'
E = html.escape

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230f1450'/%3E"
           "%3Cpath d='M12 48 L24 16 L32 34 L40 16 L52 48 L44 48 L39 33 L32 48 L25 33 L20 48 Z' fill='%237c3aed'/%3E%3C/svg%3E")
LOGO = ('<svg viewBox="0 0 64 48" aria-hidden="true"><defs><linearGradient id="mg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e3fd8"/>'
        '<stop offset="1" stop-color="#7c3aed"/></linearGradient></defs><path fill="url(#mg)" d="M2 46 L16 4 Q18 -1 21 4 L32 26 L43 4 Q46 -1 48 4 L62 46 H50 L44 24 L36 40 Q32 46 28 40 L20 24 L14 46 Z"/></svg>')
ORG = {"@type": "EducationalOrganization", "name": "MindSkyra Institute", "url": SITE + "/",
       "address": {"@type": "PostalAddress", "addressLocality": "Uttam Nagar, Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"}}


def page(title, desc, keywords, canonical, body, schemas, og_type='website'):
    ld = ''.join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schemas)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="keywords" content="{E(keywords)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#090c38">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="MindSkyra Institute">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{SITE}/assets/og-cover.jpg"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{FAVICON}">
{FONTS}
<link rel="stylesheet" href="/free-library/library.css">
{ld}
</head>
<body>
<header class="top"><div class="wrap">
  <a class="lg" href="/">{LOGO}<span><b>MindSkyra</b><small>FREE LIBRARY</small></span></a>
  <nav class="tn"><a href="/">Home</a><a href="/free-library.html">Free Library</a><a href="/#courses">Courses</a><a class="cta" href="/login.html?role=student">Student Login</a></nav>
</div></header>
<!-- print-only branding (shows in the downloaded PDF) -->
<div class="pr-head" aria-hidden="true">{LOGO.replace('id="mg"', 'id="mg3"').replace('url(#mg)', 'url(#mg3)')}<div><b>MindSkyra Institute</b><span>Learn · Practice · Excel — Free Library</span></div>
  <div class="pr-contact">{SITE.replace("https://", "")}<br>WhatsApp: +91 70586 23898<br>Uttam Nagar, Pune</div></div>
<div class="pr-mark" aria-hidden="true">{LOGO.replace('id="mg"', 'id="mg2"').replace('url(#mg)', 'url(#mg2)')}<span>MindSkyra</span></div>
{body}
<div class="pr-foot" aria-hidden="true"><b>MindSkyra Institute</b> · Uttam Nagar, Pune · {SITE.replace("https://", "")} · WhatsApp +91 70586 23898<br>Free notes, DPPs &amp; important questions for every chapter — visit our Free Library.</div>
<footer><div class="wrap"><span>© {datetime.date.today().year} MindSkyra Institute, Uttam Nagar, Pune · Free notes for Maharashtra Board students</span>
<span><a href="/">Home</a> · <a href="/free-library.html">Free Library</a> · <a href="https://wa.me/{WA}">WhatsApp</a></span></div></footer>
<script>
/* table-of-contents highlight */
(function(){{var l=[].slice.call(document.querySelectorAll('.toc a'));if(!l.length||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{l.forEach(function(a){{a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)}})}}}})}},{{rootMargin:'-30% 0px -65% 0px'}});
l.forEach(function(a){{var s=document.querySelector(a.getAttribute('href'));if(s)io.observe(s)}});}})();
/* DPP checker */
function checkDpp(){{var qs=document.querySelectorAll('.q'),s=0;qs.forEach(function(q){{q.classList.add('done');var a=+q.dataset.a;
q.querySelectorAll('label').forEach(function(l,i){{l.classList.toggle('right',i===a);var inp=l.querySelector('input');l.classList.toggle('wrong',inp.checked&&i!==a);if(inp.checked&&i===a)s++;}});}});
var el=document.getElementById('score');if(el)el.textContent='Score: '+s+' / '+qs.length;}}
function resetDpp(){{document.querySelectorAll('.q').forEach(function(q){{q.classList.remove('done');q.querySelectorAll('input').forEach(function(i){{i.checked=false}});q.querySelectorAll('label').forEach(function(l){{l.classList.remove('right','wrong')}})}});var el=document.getElementById('score');if(el)el.textContent='';}}
/* open answers before printing so the PDF contains them */
window.addEventListener('beforeprint',function(){{document.querySelectorAll('details').forEach(function(d){{d.open=true}})}});
</script>
</body>
</html>
'''


def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def crumbs_html(items):
    out = []
    for i, (n, u) in enumerate(items):
        out.append(E(n) if i == len(items) - 1 else f'<a href="{u.replace(SITE, "")}">{E(n)}</a> ›')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' '.join(out) + '</nav>'


def chapter_url(c, s, ch, absolute=True):
    p = f'/free-library/{c["slug"]}/{s["slug"]}-{ch["slug"]}.html'
    return SITE + p if absolute else p


def is_ready(ch):
    return bool(ch.get('file')) and os.path.exists(os.path.join(SRC, 'chapters', ch['file']))


urls = [(SITE + '/free-library.html', '0.9')]

# ───────── chapter pages ─────────
for c in DATA['classes']:
    for s in c['subjects']:
        ready = [ch for ch in s['chapters'] if is_ready(ch)]
        for idx, ch in enumerate(ready):
            body_src = open(os.path.join(SRC, 'chapters', ch['file']), encoding='utf-8').read()
            url = chapter_url(c, s, ch)
            name = f'{ch["title"]} Class 10 Notes'
            title = f'{ch["title"]} Class 10 Notes, DPP & Important Questions | Maharashtra Board {s["short"]} Chapter {ch["n"]} | MindSkyra'
            items = [('Home', SITE + '/'), ('Free Library', SITE + '/free-library.html'), (c['name'], SITE + f'/free-library/{c["slug"]}.html'),
                     (f'{s["short"]} · Ch {ch["n"]} {ch["title"]}', url)]
            toc = ''.join(f'<li><a href="#{i}">{E(t)}</a></li>' for i, t in ch.get('toc', []))
            formulas = ''
            if ch.get('formulas'):
                rows = ''.join(f'<tr><td>{E(a)}</td><td><b>{E(b)}</b></td></tr>' for a, b in ch['formulas'])
                formulas = f'<section id="formulas"><h2>Formula Sheet – {E(ch["title"])}</h2><div class="tblwrap"><table><thead><tr><th>Concept</th><th>Formula</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
            dpp = ''
            if ch.get('dpp'):
                qs = ''
                for qi, q in enumerate(ch['dpp']):
                    opts = ''.join(f'<label><input type="radio" name="q{qi}"> {chr(65 + oi)}. {E(o)}</label>' for oi, o in enumerate(q['o']))
                    qs += f'<div class="q" data-a="{q["a"]}"><p>Q{qi + 1}. {E(q["q"])}</p>{opts}</div>'
                key = ', '.join(f'{qi + 1}-{chr(65 + q["a"])}' for qi, q in enumerate(ch['dpp']))
                dpp = (f'<section id="dpp"><h2>DPP – Daily Practice Problems ({len(ch["dpp"])} MCQs)</h2>'
                       f'<p>Attempt all questions, then press <b>Check Answers</b> to see your score.</p>{qs}'
                       f'<div class="dpp-bar"><button class="btn b1" onclick="checkDpp()">Check Answers</button><button class="btn b2" onclick="resetDpp()">Try Again</button><span class="score" id="score"></span></div>'
                       f'<details class="iq" style="margin-top:12px"><summary>Answer key</summary><p>{key}</p></details></section>')
            imp = ''
            if ch.get('important'):
                qa = ''.join(f'<details class="iq"><summary>{E(x["q"])}</summary><p>{E(x["a"])}</p></details>' for x in ch['important'])
                imp = f'<section id="important"><h2>Important Board Exam Questions with Answers</h2>{qa}</section>'
            prev_ = ready[idx - 1] if idx > 0 else None
            next_ = ready[idx + 1] if idx + 1 < len(ready) else None
            pager = '<div class="pager">'
            pager += (f'<a href="{chapter_url(c, s, prev_, False)}"><small>← Previous chapter</small><b>{E(prev_["title"])}</b></a>' if prev_ else
                      f'<a href="/free-library/{c["slug"]}.html"><small>← Back to</small><b>All {E(c["name"])} chapters</b></a>')
            pager += (f'<a href="{chapter_url(c, s, next_, False)}" style="text-align:right"><small>Next chapter →</small><b>{E(next_["title"])}</b></a>' if next_ else '')
            pager += '</div>'
            share = f'https://wa.me/?text={html.escape("Free notes, DPP & important questions: " + ch["title"] + " (Class 10) – " + url)}'
            body = f'''
<section class="hero"><div class="wrap">
  {crumbs_html(items)}
  <h1>{E(ch["title"])} – Class 10 Notes, DPP &amp; Important Questions</h1>
  <p class="lead">{E(c["board"])} · {E(s["name"])} · Chapter {ch["n"]}. Simple notes, formulas, solved numericals, a free DPP and the questions most asked in board exams.</p>
  <div class="chips"><span>Class 10</span><span>{E(c["board"])}</span><span>{E(s["short"])} · Ch {ch["n"]}</span><span>100% Free</span></div>
  <div class="acts">
    <button class="btn b1" onclick="window.print()">⬇ Download PDF</button>
    <a class="btn b3" href="{share}" target="_blank" rel="noopener">Share on WhatsApp</a>
    <a class="btn b2" href="#dpp">Start DPP</a>
  </div>
</div></section>
<div class="wrap ch">
  <aside class="toc"><b>In this chapter</b><ol>{toc}</ol></aside>
  <article class="content">
    {body_src}
    {formulas}
    {dpp}
    {imp}
    {pager}
    <div class="cta-box"><div><h3>Want weekly tests &amp; doubt solving?</h3><p>Join MindSkyra Institute, Uttam Nagar, Pune — classroom &amp; online batches for Class 7–12.</p></div>
      <a class="btn" href="/#contact">Book a Free Demo →</a></div>
  </article>
</div>'''
            schemas = [crumbs_schema(items),
                       {"@context": "https://schema.org", "@type": "LearningResource", "name": name, "headline": title,
                        "description": ch['description'], "url": url, "inLanguage": "en-IN", "isAccessibleForFree": True,
                        "learningResourceType": ["Notes", "Practice problems", "Question bank"],
                        "educationalLevel": "Class 10", "educationalAlignment": {"@type": "AlignmentObject", "alignmentType": "educationalSubject",
                                                                                  "educationalFramework": c['board'], "targetName": s['name']},
                        "teaches": ch['title'], "dateModified": TODAY, "provider": ORG, "publisher": ORG}]
            if ch.get('important'):
                schemas.append({"@context": "https://schema.org", "@type": "FAQPage",
                                "mainEntity": [{"@type": "Question", "name": x['q'], "acceptedAnswer": {"@type": "Answer", "text": x['a']}} for x in ch['important']]})
            out = os.path.join(ROOT, chapter_url(c, s, ch, False).lstrip('/'))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w', encoding='utf-8').write(page(title, ch['description'], ch['keywords'], url, body, schemas, 'article'))
            urls.append((url, '0.8'))
            print('chapter  ', out.replace(ROOT, ''))

# ───────── class pages ─────────
for c in DATA['classes']:
    url = SITE + f'/free-library/{c["slug"]}.html'
    items = [('Home', SITE + '/'), ('Free Library', SITE + '/free-library.html'), (c['name'], url)]
    blocks, listed = '', []
    for s in c['subjects']:
        cards = ''
        for ch in s['chapters']:
            if is_ready(ch):
                u = chapter_url(c, s, ch, False)
                listed.append((ch['title'], SITE + u))
                cards += f'<a class="card" href="{u}"><span class="tag free">FREE</span><div class="n">Chapter {ch["n"]}</div><h3>{E(ch["title"])}</h3><p>Notes · DPP · Important Qs</p></a>'
            else:
                cards += f'<div class="card soon"><span class="tag soon">SOON</span><div class="n">Chapter {ch["n"]}</div><h3>{E(ch["title"])}</h3><p>Coming soon</p></div>'
        blocks += f'<div class="subj"><h2>{E(s["name"])} <span>{len(s["chapters"])} chapters</span></h2><div class="grid">{cards}</div></div>'
    title = f'{c["name"]} Notes, DPP & Important Questions – All Subjects | Maharashtra Board | MindSkyra'
    body = f'''<section class="hero"><div class="wrap">{crumbs_html(items)}<h1>{E(c["name"])} – Free Notes, DPP &amp; Important Questions</h1>
<p class="lead">{E(c["blurb"])}</p><div class="chips"><span>{E(c["board"])}</span><span>Chapter-wise</span><span>100% Free</span></div></div></section>
<section class="sec"><div class="wrap">{blocks}</div></section>'''
    schemas = [crumbs_schema(items), {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "description": c['blurb'], "publisher": ORG,
                                      "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(listed)]}}]
    open(os.path.join(ROOT, 'free-library', c['slug'] + '.html'), 'w', encoding='utf-8').write(
        page(title, c['blurb'], f'{c["name"].lower()} notes, {c["name"].lower()} maharashtra board notes, ssc class 10 science notes, ssc class 10 maths notes, class 10 dpp, class 10 important questions', url, body, schemas))
    urls.append((url, '0.85'))
    print('class    ', '/free-library/' + c['slug'] + '.html')

# ───────── library home ─────────
cls_cards = ''.join(f'<a class="card" href="/free-library/{c["slug"]}.html"><span class="tag free">FREE</span><div class="n">{E(c["board"])}</div><h3>{E(c["name"])}</h3><p>{E(c["blurb"])}</p></a>' for c in DATA['classes'])
cls_cards += ''.join(f'<div class="card soon"><span class="tag soon">SOON</span><div class="n">{b}</div><h3>{n}</h3><p>Notes, DPPs &amp; important questions</p></div>'
                     for n, b in [('SSC Class 9', 'Maharashtra State Board'), ('HSC Class 11 Science', 'PCM / PCB'), ('HSC Class 12 Science', 'PCM / PCB'), ('CBSE Class 10', 'CBSE')])
guides = ('<a class="card" href="/jee.html"><div class="n">Exam Guide</div><h3>JEE Main</h3><p>Pattern, syllabus &amp; preparation</p></a>'
          '<a class="card" href="/mhtcet.html"><div class="n">Exam Guide</div><h3>MHT-CET</h3><p>Pattern, syllabus &amp; preparation</p></a>'
          '<a class="card" href="https://mindskyra-institute.vercel.app/"><div class="n">Board Strategy</div><h3>Class 10 SSC Board Hack</h3><p>Key questions &amp; strategy</p></a>')
url = SITE + '/free-library.html'
items = [('Home', SITE + '/'), ('Free Library', url)]
desc = 'Free chapter-wise notes, DPPs, formula sheets and important board questions for Maharashtra Board SSC & HSC students — by MindSkyra Institute, Uttam Nagar, Pune.'
body = f'''<section class="hero"><div class="wrap">{crumbs_html(items)}<h1>MindSkyra Free Library</h1>
<p class="lead">{desc}</p><div class="chips"><span>Maharashtra Board</span><span>SSC &amp; HSC</span><span>Notes · DPP · Important Qs</span><span>100% Free</span></div></div></section>
<section class="sec"><div class="wrap"><h2>Choose your class</h2><p class="sub">Simple notes written by our teachers, with practice problems for every chapter.</p><div class="grid">{cls_cards}</div></div></section>
<section class="sec" style="background:var(--bg2)"><div class="wrap"><h2>Exam guides</h2><p class="sub">Everything about competitive and board exams.</p><div class="grid">{guides}</div></div></section>'''
open(os.path.join(ROOT, 'free-library.html'), 'w', encoding='utf-8').write(
    page('Free Notes, DPP & Important Questions for Maharashtra Board SSC & HSC | MindSkyra Free Library', desc,
         'free notes maharashtra board, ssc notes free, hsc notes free, class 10 notes maharashtra board, class 12 science notes, free dpp, important questions board exam, mindskyra free library',
         url, body, [crumbs_schema(items), {"@context": "https://schema.org", "@type": "CollectionPage", "name": "MindSkyra Free Library", "url": url, "description": desc, "publisher": ORG}]))
print('library  ', '/free-library.html')

# ───────── sitemap ─────────
base = [(SITE + '/', '1.0'), (SITE + '/jee.html', '0.7'), (SITE + '/mhtcet.html', '0.7')]
xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
xml += ''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in base + urls)
xml += '</urlset>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(xml)
print('sitemap   /sitemap.xml (%d URLs)' % (len(base) + len(urls)))
