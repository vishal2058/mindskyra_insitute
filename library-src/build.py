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
LOGO = '<img src="/assets/logo-mark-160.png" alt="MindSkyra Institute logo" width="44" height="44">'
ORG = {"@type": "EducationalOrganization", "name": "MindSkyra Institute", "url": SITE + "/", "logo": SITE + "/assets/logo.png",
       "address": {"@type": "PostalAddress", "addressLocality": "Uttam Nagar, Pune", "addressRegion": "Maharashtra", "addressCountry": "IN"}}


def page(title, desc, keywords, canonical, body, schemas, og_type='website', og_img=None, extra_head='', body_class=''):
    og_img = og_img or SITE + '/assets/og-cover.jpg'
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
<meta name="color-scheme" content="light dark">
<script>(function(){{try{{var t=localStorage.getItem('msk-theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}}})();</script>
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="MindSkyra Institute">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_IN">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
{FONTS}
<link rel="stylesheet" href="/free-library/library.css">
{extra_head}{ld}
</head>
<body class="{body_class}">
<header class="top"><div class="wrap">
  <a class="lg" href="/">{LOGO}<span><b>MindSkyra</b><small>FREE LIBRARY</small></span></a>
  <nav class="tn"><a href="/">Home</a><a href="/free-library.html">Free Library</a><a href="/#courses">Courses</a><button class="theme-t" type="button" onclick="toggleTheme()" aria-label="Switch between dark and light mode" title="Dark / light mode"><svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2v2.5M12 19.5V22M4.2 4.2l1.8 1.8M18 18l1.8 1.8M2 12h2.5M19.5 12H22M4.2 19.8 6 18M18 6l1.8-1.8"/></svg></button><a class="cta" href="/login.html?role=student">Student Login</a></nav>
</div></header>
<!-- print-only branding (shows in the downloaded PDF) -->
<div class="pr-head" aria-hidden="true">{LOGO}<div><b>MindSkyra Institute</b><span>Learn · Practice · Excel — Free Library</span></div>
  <div class="pr-contact">{SITE.replace("https://", "")}<br>WhatsApp: +91 70586 23898<br>Uttam Nagar, Pune</div></div>
<div class="pr-mark" aria-hidden="true">{LOGO}<span>MindSkyra</span></div>
{body}
<div class="pr-foot" aria-hidden="true"><b>MindSkyra Institute</b> · Uttam Nagar, Pune · {SITE.replace("https://", "")} · WhatsApp +91 70586 23898<br>Free notes, DPPs &amp; important questions for every chapter — visit our Free Library.</div>
<footer><div class="wrap fgrid2">
<div><b class="fh">MindSkyra Institute</b><p>Coaching classes for Class 7–12 (SSC, CBSE, HSC Science) with MHT-CET, JEE &amp; NEET preparation — Uttam Nagar, Pune, and online across India.</p></div>
<div><b class="fh">Free Library</b><a href="/free-library/hsc-class-12-pcm.html">Class 12 PCM · MHT-CET PYQs</a><a href="/free-library/hsc-class-11-pcm.html">Class 11 PCM · MHT-CET PYQs</a><a href="/free-library/ssc-class-10.html">SSC Class 10 Notes</a></div>
<div><b class="fh">Exam guides</b><a href="/mhtcet.html">MHT-CET Guide</a><a href="/jee.html">JEE Main Guide</a><a href="/#contact">Book a free demo</a><a href="https://wa.me/{WA}">WhatsApp us</a></div>
</div><div class="wrap fcopy">© {datetime.date.today().year} MindSkyra Institute, Uttam Nagar, Pune · Free MHT-CET PYQs, notes &amp; formulas for Maharashtra Board students</div></footer>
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
/* WhatsApp share + copy link — always uses this page's real address */
function pageUrl(){{var c=document.querySelector('link[rel=canonical]');var u=location.href.split('#')[0];return (location.hostname.indexOf('mindskyra')>-1||!c)?u:c.href;}}
function shareWA(b){{var t=b.getAttribute('data-msg')+'\\n'+pageUrl();location.href='https://wa.me/?text='+encodeURIComponent(t);}}
function copyLink(b){{var u=pageUrl(),done=function(){{var o=b.textContent;b.textContent='✓ Link copied';setTimeout(function(){{b.textContent=o}},1800)}};
if(navigator.clipboard&&window.isSecureContext){{navigator.clipboard.writeText(u).then(done,function(){{prompt('Copy this link:',u)}})}}else{{prompt('Copy this link:',u)}}}}
/* dark / light mode */
function toggleTheme(){{var d=document.documentElement,t=d.getAttribute('data-theme')==='dark'?'light':'dark';d.setAttribute('data-theme',t);try{{localStorage.setItem('msk-theme',t)}}catch(e){{}}}}
</script>
<script src="/install.js" defer></script>
<script>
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
    if ch.get('practice'):
        return os.path.exists(os.path.join(SRC, 'practice', ch['practice']))
    return bool(ch.get('file')) and os.path.exists(os.path.join(SRC, 'chapters', ch['file']))


RICH = re.compile(r'&lt;(/?)(sub|sup|b|i)&gt;')
def rich(t):
    # escape authored text but keep simple <sub>/<sup>/<b>/<i> tags
    return RICH.sub(r'<\1\2>', E(t))


# ── math: $...$ / $$...$$ rendered once per build with KaTeX (node library-src/katex-render.js) ──
import subprocess
MATH = re.compile(r'\$\$(.+?)\$\$|\$(.+?)\$', re.S)
class MathBatch:
    def __init__(self): self.items = []
    def fmt(self, t, raw=False):
        # escape the text parts (unless raw HTML), keep math parts as placeholders
        out, pos = [], 0
        for m in MATH.finditer(t):
            txt = t[pos:m.start()]; out.append(txt if raw else rich(txt))
            self.items.append(m.group(0)); out.append('\x00%d\x00' % (len(self.items) - 1)); pos = m.end()
        txt = t[pos:]; out.append(txt if raw else rich(txt))
        return ''.join(out)
    def finish(self, html_):
        if not self.items: return html_
        done = json.loads(subprocess.run(['node', os.path.join(SRC, 'katex-render.js')], input=json.dumps(self.items),
                                         capture_output=True, text=True, check=True).stdout)
        return re.sub('\x00(\\d+)\x00', lambda m: done[int(m.group(1))], html_)


# ───────── social preview images (WhatsApp / Facebook thumbnail) ─────────
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FDIR = os.path.join(SRC, 'fonts')
def font(w, size): return ImageFont.truetype(os.path.join(FDIR, f'outfit-latin-{w}-normal.woff'), size)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def make_og(title, subtitle, out, tag='FREE NOTES'):
    W, H = 1200, 630
    im = Image.new('RGB', (W, H)); px = im.load()
    for y in range(H):                       # navy → violet gradient
        for x in range(0, W, 2):
            t = x / W * .7 + y / H * .3
            c = (int(9 + 40 * t), int(12 + 16 * t), int(56 + 90 * t)); px[x, y] = c
            if x + 1 < W: px[x + 1, y] = c
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse((700, -200, 1400, 500), fill=150)
    im = Image.composite(Image.new('RGB', (W, H), (124, 58, 237)), im, glow.filter(ImageFilter.GaussianBlur(120)))
    hero = os.path.join(ROOT, 'assets', 'hero-students.webp')
    if os.path.exists(hero):                  # students photo on the right
        ph = Image.open(hero).convert('RGBA'); ph = ph.resize((int(ph.width * 520 / ph.height), 520))
        a = ph.split()[3].point(lambda v: int(v * .9)); ph.putalpha(a)
        im.paste(ph, (W - ph.width + 140, H - 520), ph)
        shade = Image.new('L', (W, H), 0); sd = ImageDraw.Draw(shade)
        for x in range(W):
            sd.line([(x, 0), (x, H)], fill=max(0, min(255, int(255 * (1 - (x - 520) / 260)))) if x > 520 else 255)
        base = Image.new('RGB', (W, H), (12, 15, 70)); im = Image.composite(im, im, shade)
    d = ImageDraw.Draw(im)
    # logo
    lx, ly, s = 60, 52, 1.05
    mk = Image.open(os.path.join(ROOT, 'assets', 'logo-mark.png')).convert('RGBA').resize((70, 70), Image.LANCZOS)
    im.paste(mk, (lx - 2, ly - 12), mk)
    d.text((lx + 82, ly - 2), 'MindSkyra Institute', font=font(800, 36), fill='white')
    d.text((lx + 84, ly + 40), 'Learn · Practice · Excel', font=font(600, 20), fill=(196, 181, 253))
    # tag pill
    f = font(800, 22); tw = d.textlength(tag, font=f)
    d.rounded_rectangle((60, 170, 60 + tw + 36, 214), radius=22, fill=(245, 179, 1)); d.text((78, 177), tag, font=f, fill=(27, 19, 0))
    # title
    f = font(800, 64 if len(title) < 22 else 54); y = 236
    for line in wrap(d, title, f, 520)[:3]:
        d.text((60, y), line, font=f, fill='white'); y += f.size + 8
    for line in wrap(d, subtitle, font(600, 27), 450)[:3]:
        d.text((60, y + 14), line, font=font(600, 27), fill=(221, 214, 254)); y += 36
    d.rounded_rectangle((60, H - 84, 470, H - 36), radius=14, fill=(255, 255, 255))
    d.text((80, H - 77), 'mindskyra.com  ·  Uttam Nagar, Pune', font=font(600, 22), fill=(20, 26, 94))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, 'JPEG', quality=86, optimize=True, progressive=True)

make_og('Learn · Practice · Excel with MindSkyra', 'Coaching for Class 7–12 · SSC · CBSE · Science (PCM/PCB)', os.path.join(ROOT, 'assets', 'og-cover.jpg'), 'ADMISSIONS OPEN')
make_og('Free Library', 'Notes · DPP · Important Questions for Maharashtra Board', os.path.join(ROOT, 'free-library', 'og', 'free-library.jpg'))

urls = [(SITE + '/free-library.html', '0.9')]

# ───────── practice (PYQ) chapter pages — Class 12 / MHT-CET ─────────
def build_practice(c, s, ch, ready, idx):
    data = json.load(open(os.path.join(SRC, 'practice', ch['practice']), encoding='utf-8'))
    mb = MathBatch(); fm = mb.fmt
    lvl = c.get('level', 'Class 12')
    url = chapter_url(c, s, ch)
    total = data['total']; topics = data['topics']
    items = [('Home', SITE + '/'), ('Free Library', SITE + '/free-library.html'), (c['name'], SITE + f'/free-library/{c["slug"]}.html'),
             (f'{s["short"]} · Ch {ch["n"]} {ch["title"]}', url)]
    title = f'{ch["title"]} MHT-CET PYQs with Solutions, Formulas & Topic-wise MCQs | {lvl} {s["short"]} Ch {ch["n"]} | MindSkyra'
    toc = ''.join(f'<li><a href="#{t["id"]}"><span>{E(t["title"])}</span><small>0/{len(t["qs"])}</small></a></li>' for t in topics)
    toc += '<li><a href="#result"><span>Your result</span></a></li>'
    secs, qn = '', 0
    for ti, t in enumerate(topics):
        latex = data.get('math', False)   # True when formulas are written in LaTeX
        fc = ''.join(f'<div class="fcard"><small>{E(a)}</small><div class="fm">{fm("$$" + b + "$$") if latex else rich(b)}</div></div>' for a, b in t['formulas'])
        qh = ''
        for q in t['qs']:
            qn += 1
            opts = ''.join(f'<button class="opt" type="button" aria-pressed="false"><span class="l">{"ABCD"[i]}</span><span class="ot">{fm(o)}</span></button>' for i, o in enumerate(q['o']))
            exp = q['exp']
            exp_html = (f'<p class="exp">{fm(exp)}</p>' if isinstance(exp, str) else
                        '<div class="exp"><ol class="steps">' + ''.join(f'<li>{fm(x)}</li>' for x in exp) + '</ol></div>')
            pr = ' pr' if q['tag'].startswith('Practice') else ''
            qh += (f'<div class="qc" id="q{qn}" data-a="{q["a"]}" data-n="{qn}"><div class="qtop"><span class="qn">Q{qn}</span><span class="src{pr}">{E(q["tag"])}</span></div>'
                   f'<p class="qt">{fm(q["q"])}</p><div class="opts" role="group" aria-label="Options for question {qn}">{opts}</div>'
                   f'<div class="fb" aria-live="polite"><div class="msg"></div><div class="ca"></div><div class="exl">Explanation</div>{exp_html}<button class="again" type="button">↺ Try this question again</button></div></div>')
        tip = f'<div class="tip"><i>💡</i><div><b>CET tip:</b> {fm(t["tip"])}</div></div>' if t.get('tip') else ''
        secs += (f'<section class="topic" id="{t["id"]}" data-title="{E(t["title"])}"><div class="thead"><span class="tn">Topic {ti + 1}</span><h2>{E(t["title"])}</h2><span class="cnt">{len(t["qs"])} questions</span></div>'
                 f'<h3 class="sub-h">Concept in short</h3><div class="notes">{fm(t["notes"], raw=True)}</div>'
                 f'<h3 class="sub-h">Formulas to remember</h3><div class="fgrid">{fc}</div>{tip}'
                 f'<h3 class="sub-h">MHT-CET previous year questions</h3>{qh}<div class="tscore" role="status"></div></section>')
    prev_ = ready[idx - 1] if idx > 0 else None
    next_ = ready[idx + 1] if idx + 1 < len(ready) else None
    pager = '<div class="pager">'
    pager += (f'<a href="{chapter_url(c, s, prev_, False)}"><small>← Previous chapter</small><b>{E(prev_["title"])}</b></a>' if prev_ else
              f'<a href="/free-library/{c["slug"]}.html"><small>← Back to</small><b>All {E(c["name"])} chapters</b></a>')
    pager += (f'<a href="{chapter_url(c, s, next_, False)}" style="text-align:right"><small>Next chapter →</small><b>{E(next_["title"])}</b></a>' if next_ else '')
    pager += '</div>'
    og = f'{SITE}/free-library/og/{c["slug"]}-{s["slug"]}-{ch["slug"]}.jpg'
    make_og(ch['title'], f'{lvl} {s["short"]} · Ch {ch["n"]} · {total} MHT-CET PYQs with solutions', os.path.join(ROOT, og.replace(SITE + '/', '')), 'FREE PYQs')
    # chapter at a glance (weightage, size, time, topic jump-links)
    wt = ch.get('weightage')
    mins = max(10, round(total * 1.5 / 5) * 5)
    glance = ('<div class="glance"><div class="g-head"><b>Chapter at a glance</b>' +
              (f'<span class="wt wt-{wt.lower().replace(" ", "-")}">MHT-CET weightage: {E(wt)}</span>' if wt else '') + '</div>'
              f'<div class="g-stats"><div><b>{len(topics)}</b><span>topics</span></div><div><b>{total}</b><span>PYQs</span></div>'
              f'<div><b>{sum(len(t["formulas"]) for t in topics)}</b><span>formulas</span></div><div><b>~{mins}</b><span>minutes</span></div></div>'
              '<div class="g-topics">' + ''.join(f'<a href="#{t["id"]}"><i>{i + 1:02d}</i>{E(t["title"])}</a>' for i, t in enumerate(topics)) + '</div></div>')
    # related chapters (internal links help students and search engines)
    others = [(cc, x) for x in s['chapters'] if is_ready(x) and x is not ch for cc in [c]]
    related = ''
    if others:
        related = ('<section class="related"><h2>More ' + E(c.get('level', '')) + ' ' + E(s['name']) + ' chapters</h2><div class="grid">' +
                   ''.join(f'<a class="card" href="{chapter_url(c, s, x, False)}"><div class="n">Chapter {x["n"]}' +
                           (f' · {E(x["weightage"])}' if x.get('weightage') else '') + f'</div><h3>{E(x["title"])}</h3><p>MHT-CET PYQs · formulas · solutions</p></a>'
                           for _, x in others) + '</div></section>')
    share_msg = f'🎯 *{ch["title"]} – {total} MHT-CET PYQs with solutions*\n{lvl} {s["short"]} Chapter {ch["n"]} · formulas + topic-wise practice\n\nFree from MindSkyra Institute 👇'
    body = f'''
<section class="hero"><div class="wrap">
  {crumbs_html(items)}
  <h1>{E(ch["title"])} – MHT-CET PYQs, Formulas &amp; Topic-wise Practice</h1>
  <p class="lead">{E(c["board"])} · {E(s["name"])} · Chapter {ch["n"]}. Every topic explained in short, the formulas you need, and {total} MHT-CET previous year questions — tap an option to check it instantly.</p>
  <div class="chips"><span>{E(lvl)} · PCM</span><span>{E(s["short"])} · Ch {ch["n"]}</span><span>{total} PYQs · {len(topics)} topics</span><span>100% Free</span></div>
  <div class="trust"><span><i>✓</i>No login needed</span><span><i>✓</i>No marks recorded — practise freely</span><span><i>✓</i>Progress saved on your device</span><span><i>✓</i>Simple explanation for every answer</span></div>
  <div class="acts">
    <a class="btn b1" href="#{topics[0]["id"]}">Start practising →</a>
    <button class="btn b3" data-msg="{E(share_msg)}" onclick="shareWA(this)">Share on WhatsApp</button>
    <button class="btn b2" onclick="window.print()">⬇ PDF with answers</button>
    <button class="btn b2" onclick="copyLink(this)">🔗 Copy Link</button>
  </div>
</div></section>
<div class="prog" role="region" aria-label="Your progress"><div class="wrap">
  <span class="stat"><span class="lw">Attempted</span><span class="sw">Done</span> <b id="pAtt">0</b>/{total}</span><span class="stat"><span class="lw">Correct</span><span class="sw">✓</span> <b id="pCor">0</b></span><span class="stat"><span class="lw">Accuracy</span><span class="sw">Acc</span> <b id="pAcc">—</b></span>
  <div class="bar" aria-hidden="true"><span class="g" id="pG" style="width:0"></span><span class="r" id="pR" style="width:0"></span></div>
  <div class="tg"><button class="chipbtn" id="mOnly" type="button" aria-pressed="false"><span class="lw">Only my mistakes</span><span class="sw">Mistakes</span></button><button class="chipbtn" id="pReset" type="button">Reset</button></div>
</div></div>
<div class="wrap ch" data-practice="{E(c["slug"] + "-" + s["slug"] + "-" + ch["slug"])}">
  <aside class="toc"><b>Topics</b><ol>{toc}</ol></aside>
  <article class="content">
    {glance}
    <div class="howto">
      <div><b><span>1</span>Read the concept</b><p>A short, simple summary of each topic — no heavy theory.</p></div>
      <div><b><span>2</span>Revise formulas</b><p>Every formula used in the questions, in one place.</p></div>
      <div><b><span>3</span>Solve the PYQs</b><p>Tap an option. You’ll see the right answer and why, instantly.</p></div>
    </div>
    <p class="honest"><b>About these questions:</b> MHT-CET is an online exam and official papers are not published. These questions are rebuilt from student-reported (memory-based) papers of the session shown on each card, solved and checked by our teachers. Numbers may differ slightly from the actual shift; cards marked “Practice” are extra questions in the same pattern.</p>''' + (f'\n    <p class="honest"><b>Syllabus note:</b> {E(ch["note"])}</p>' if ch.get('note') else '') + f'''
    <div class="empty-m">🎉 No mistakes to show right now. Answer some questions, or turn off “Only my mistakes”.</div>
    {secs}
    <section class="result" id="result"><h2>Your result</h2><div class="big" id="resBig">0 / {total}</div><p id="resMsg"></p><div class="rows" id="resRows"></div></section>
    {pager}
    {related}
    <div class="cta-box"><div><h3>Preparing for MHT-CET &amp; HSC boards?</h3><p>Join MindSkyra Institute, Uttam Nagar, Pune — weekly CET tests, doubt solving and classroom &amp; online batches.</p></div>
      <a class="btn" href="/#contact">Book a Free Demo →</a></div>
  </article>
</div>
<div class="toast" id="toast" role="status"></div>
<script src="/free-library/practice.js" defer></script>'''
    schemas = [crumbs_schema(items),
               {"@context": "https://schema.org", "@type": "LearningResource", "name": f'{ch["title"]} MHT-CET PYQs', "headline": title,
                "description": ch['description'], "url": url, "inLanguage": "en-IN", "isAccessibleForFree": True,
                "learningResourceType": ["Practice problems", "Question bank", "Formula sheet"],
                "educationalLevel": lvl, "educationalAlignment": {"@type": "AlignmentObject", "alignmentType": "educationalSubject",
                                                                 "educationalFramework": c['board'], "targetName": s['name']},
                "teaches": ch['title'], "dateModified": TODAY, "provider": ORG, "publisher": ORG}]
    out = os.path.join(ROOT, chapter_url(c, s, ch, False).lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    body = mb.finish(body)
    katex_css = '<link rel="stylesheet" href="/free-library/katex/katex.min.css">\n' if mb.items else ''
    open(out, 'w', encoding='utf-8').write(page(title, ch['description'], ch['keywords'], url, body, schemas, 'article', og,
                                                katex_css + '<link rel="stylesheet" href="/free-library/practice.css">\n', ('pq ' + c.get('theme', '')).strip()))
    urls.append((url, '0.8'))
    print('practice ', out.replace(ROOT, ''))


# ───────── chapter pages ─────────
for c in DATA['classes']:
    for s in c['subjects']:
        ready = [ch for ch in s['chapters'] if is_ready(ch)]
        for idx, ch in enumerate(ready):
            if ch.get('practice'):
                build_practice(c, s, ch, ready, idx)
                continue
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
            og = f'{SITE}/free-library/og/{c["slug"]}-{s["slug"]}-{ch["slug"]}.jpg'
            make_og(f'{ch["title"]}', f'Class 10 · {s["short"]} · Chapter {ch["n"]} · Notes, DPP & Important Questions', os.path.join(ROOT, og.replace(SITE + '/', '')))
            share_msg = f'📘 *{ch["title"]} – Class 10 Notes, DPP & Important Questions*\n{c["board"]} · {s["short"]} Chapter {ch["n"]}\n\nFree from MindSkyra Institute 👇'
            body = f'''
<section class="hero"><div class="wrap">
  {crumbs_html(items)}
  <h1>{E(ch["title"])} – Class 10 Notes, DPP &amp; Important Questions</h1>
  <p class="lead">{E(c["board"])} · {E(s["name"])} · Chapter {ch["n"]}. Simple notes, formulas, solved numericals, a free DPP and the questions most asked in board exams.</p>
  <div class="chips"><span>Class 10</span><span>{E(c["board"])}</span><span>{E(s["short"])} · Ch {ch["n"]}</span><span>100% Free</span></div>
  <div class="acts">
    <button class="btn b1" onclick="window.print()">⬇ Download PDF</button>
    <button class="btn b3" data-msg="{E(share_msg)}" onclick="shareWA(this)">Share on WhatsApp</button>
    <button class="btn b2" onclick="copyLink(this)">🔗 Copy Link</button>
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
            open(out, 'w', encoding='utf-8').write(page(title, ch['description'], ch['keywords'], url, body, schemas, 'article', og))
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
                what = c.get('card_label', 'Notes · DPP · Important Qs')
                wtag = f' · {E(ch["weightage"])}' if ch.get('weightage') else ''
                cards += f'<a class="card" href="{u}"><span class="tag free">FREE</span><div class="n">Chapter {ch["n"]}{wtag}</div><h3>{E(ch["title"])}</h3><p>{E(what)}</p></a>'
            else:
                cards += f'<div class="card soon"><span class="tag soon">SOON</span><div class="n">Chapter {ch["n"]}</div><h3>{E(ch["title"])}</h3><p>Coming soon</p></div>'
        if not s['chapters']:
            cards = f'<div class="card soon wide"><span class="tag soon">SOON</span><div class="n">{E(s["name"])}</div><h3>Chapter-wise MHT-CET PYQs coming soon</h3><p>We are preparing formulas, concepts and solved PYQs for every {E(s["name"])} chapter.</p></div>'
            blocks += f'<div class="subj"><h2>{E(s["name"])}</h2><div class="grid">{cards}</div></div>'
            continue
        live = sum(1 for ch in s['chapters'] if is_ready(ch))
        blocks += f'<div class="subj"><h2>{E(s["name"])} <span>{live} of {len(s["chapters"])} chapters live</span></h2><div class="grid">{cards}</div></div>'
    title = c.get('page_title') or f'{c["name"]} Notes, DPP & Important Questions – All Subjects | Maharashtra Board | MindSkyra'
    body = f'''<section class="hero"><div class="wrap">{crumbs_html(items)}<h1>{E(c.get("h1") or c["name"] + " – Free Notes, DPP & Important Questions")}</h1>
<p class="lead">{E(c["blurb"])}</p><div class="chips"><span>{E(c["board"])}</span><span>Chapter-wise</span><span>100% Free</span></div></div></section>
<section class="sec"><div class="wrap">{blocks}</div></section>'''
    schemas = [crumbs_schema(items), {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "description": c['blurb'], "publisher": ORG,
                                      "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(listed)]}}]
    open(os.path.join(ROOT, 'free-library', c['slug'] + '.html'), 'w', encoding='utf-8').write(
        page(title, c['blurb'], c.get('keywords') or f'{c["name"].lower()} notes, {c["name"].lower()} maharashtra board notes, ssc class 10 science notes, ssc class 10 maths notes, class 10 dpp, class 10 important questions', url, body, schemas,
             body_class=c.get('theme', '')))
    urls.append((url, '0.85'))
    print('class    ', '/free-library/' + c['slug'] + '.html')

# ───────── library home ─────────
SOON = [{"name": "CBSE Class 10", "board": "CBSE", "order": 9.9}, {"name": "SSC Class 9", "board": "Maharashtra State Board (SSC)", "order": 9}]
entries = sorted([dict(c, live=True) for c in DATA['classes']] + SOON, key=lambda c: -c['order'])
cls_cards = ''
for c in entries:
    if c.get('live'):
        n_live = sum(1 for s_ in c['subjects'] for ch in s_['chapters'] if is_ready(ch))
        cls_cards += (f'<a class="card cls {E(c.get("theme", ""))}" href="/free-library/{c["slug"]}.html"><span class="tag free">FREE</span><div class="n">{E(c["board"])}</div>'
                      f'<h3>{E(c["name"])}</h3><p>{E(c["blurb"])}</p><span class="cnt-live">{n_live} chapter{'s' if n_live != 1 else ''} live →</span></a>')
    else:
        cls_cards += f'<div class="card soon"><span class="tag soon">SOON</span><div class="n">{E(c["board"])}</div><h3>{E(c["name"])}</h3><p>Notes, DPPs &amp; important questions</p></div>'
guides = ('<a class="card" href="/mhtcet.html"><div class="n">Exam Guide</div><h3>MHT-CET</h3><p>Pattern, syllabus &amp; preparation</p></a>'
          '<a class="card" href="/jee.html"><div class="n">Exam Guide</div><h3>JEE Main</h3><p>Pattern, syllabus &amp; preparation</p></a>'
          '<a class="card" href="https://mindskyra-institute.vercel.app/"><div class="n">Board Strategy</div><h3>Class 10 SSC Board Hack</h3><p>Key questions &amp; strategy</p></a>')
FAQ = [
 ("Is the MindSkyra Free Library really free?", "Yes. Every chapter page — concepts, formulas and solved MHT-CET previous year questions — is free to use, with no login, no ads and no sign-up."),
 ("Which classes does the Free Library cover?", "HSC Class 12 Science (PCM), HSC Class 11 Science (PCM) and SSC Class 10 for the Maharashtra State Board. Class 9 and CBSE Class 10 are coming next."),
 ("Are these real MHT-CET previous year questions?", "MHT-CET is an online exam and official papers are not published. Our questions are rebuilt from student-reported papers of each session, tagged with the exam date and shift, and solved step by step by our teachers."),
 ("Does the site work in dark mode?", "Yes. Use the moon / sun button at the top of any Free Library page to switch between dark and light mode. Your choice is remembered on your device."),
 ("Where is MindSkyra Institute located?", "MindSkyra Institute is in Uttam Nagar, Pune (near NDA Road, serving Shivane, Warje and Kothrud). We run classroom batches for Class 7–12 and online batches across India. You can book a free demo class from our home page or on WhatsApp."),
]
faq_html = ''.join(f'<details class="iq"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
url = SITE + '/free-library.html'
items = [('Home', SITE + '/'), ('Free Library', url)]
desc = 'Free MHT-CET previous year questions with step-by-step solutions, formulas and chapter-wise notes for Maharashtra Board HSC Class 12 & 11 (PCM) and SSC Class 10 — by MindSkyra Institute, coaching classes in Uttam Nagar, Pune.'
body = f"""<section class="hero"><div class="wrap">{crumbs_html(items)}<h1>MindSkyra Free Library</h1>
<p class="lead">{desc}</p><div class="chips"><span>Class 12 · 11 · 10 · 9</span><span>MHT-CET PYQs</span><span>Dark mode</span><span>100% Free</span></div></div></section>
<section class="sec"><div class="wrap"><h2>Choose your class</h2><p class="sub">Start with your class — chapter-wise concepts, formulas and solved previous year questions.</p><div class="grid cls-grid">{cls_cards}</div></div></section>
<section class="sec" style="background:var(--bg2)"><div class="wrap"><h2>Exam guides</h2><p class="sub">Everything about competitive and board exams.</p><div class="grid">{guides}</div></div></section>
<section class="sec"><div class="wrap faq"><h2>Frequently asked questions</h2>{faq_html}</div></section>"""
home_schemas = [crumbs_schema(items),
                {"@context": "https://schema.org", "@type": "CollectionPage", "name": "MindSkyra Free Library", "url": url, "description": desc, "publisher": ORG},
                {"@context": "https://schema.org", "@type": "WebSite", "name": "MindSkyra Institute", "alternateName": "MindSkyra Free Library", "url": SITE + "/", "inLanguage": "en-IN", "publisher": ORG},
                {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
open(os.path.join(ROOT, 'free-library.html'), 'w', encoding='utf-8').write(
    page('Free MHT-CET PYQs with Solutions, Formulas & Notes – Class 12, 11, 10 | MindSkyra Free Library, Pune', desc,
         'mht cet pyq chapter wise, mht cet previous year questions with solutions, free study material class 12 science, class 11 physics mcq, maharashtra board notes free, best coaching classes in uttam nagar pune, best coaching institute pune, mindskyra free library',
         url, body, home_schemas, 'website', SITE + '/free-library/og/free-library.jpg'))
print('library  ', '/free-library.html')

# ───────── sitemap ─────────
base = [(SITE + '/', '1.0'), (SITE + '/jee.html', '0.7'), (SITE + '/mhtcet.html', '0.7')]
xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
xml += ''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in base + urls)
xml += '</urlset>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(xml)
print('sitemap   /sitemap.xml (%d URLs)' % (len(base) + len(urls)))

# ───────── llms.txt (a plain summary for AI assistants: ChatGPT, Gemini, Claude, Perplexity) ─────────
L = ["# MindSkyra Institute", "",
     "> Coaching institute in Uttam Nagar, Pune, Maharashtra, India for Class 7–12 (SSC, CBSE and HSC Science PCM/PCB) "
     "with MHT-CET, JEE Main and NEET foundation. Classroom batches in Uttam Nagar plus live online classes across India. "
     "Also runs a free online library of chapter-wise MHT-CET previous year questions (PYQs) with step-by-step solutions.", "",
     "## Key facts",
     "- Location: Uttam Nagar, Pune 411023, Maharashtra. Serves students from Uttam Nagar, Shivane, NDA Road, Warje and Kothrud.",
     "- Phone / WhatsApp: +91 70586 23898 · Email: support@mindskyra.com · Website: https://www.mindskyra.com/",
     "- Classes: 7–8 (SSC/CBSE foundation), 9–10 (SSC/CBSE board), 11–12 Science PCM/PCB (HSC board + MHT-CET, JEE Main, NEET foundation), crash & revision batches.",
     "- Students: 350+. Small batches, weekly tests, previous years' board papers, marks shared with parents on WhatsApp, student & parent dashboard.",
     "- Board results (last 3 years): 5 students scored 90% and above, 25+ scored 80% and above, 100% pass.",
     "- Annual fees (classroom): Class 7 ₹14,000 · Class 8 ₹15,000 · Class 9 ₹18,000 · Class 10 ₹22,500 · Class 11 Science ₹45,000 · Class 12 Science ₹48,000. Online classes cost less. EMI, 15% sibling discount, merit scholarships.",
     "- Free demo class available on request.", "",
     "## People",
     "- Pre-Dr. Madhu Prajapati – Founder & Owner (pursuing BAMS)",
     "- Vishal Prajapati – CEO; Computer Engineer (B.Tech Computer Science, AI specialisation)",
     "- Vijayasree Ma'am – AI & Data Science Engineer",
     "- Jatin Singh – Mechanical Engineering (final year)",
     "- Vishal Bhavdane – Computer Engineering (4th year)",
     "- Varun Singh – Co-Faculty (Class 12 student, teaching at MindSkyra for 1 year)", "",
     "## Main pages",
     f"- [Home – courses, results, faculty, fees, contact]({SITE}/)",
     f"- [Free Library – free MHT-CET PYQs, formulas & notes]({SITE}/free-library.html)",
     f"- [MHT-CET syllabus & strategy]({SITE}/mhtcet.html)",
     f"- [JEE Main syllabus analysis]({SITE}/jee.html)", ""]
for c in sorted(DATA['classes'], key=lambda x: -x['order']):
    rows = [(s, ch) for s in c['subjects'] for ch in s['chapters'] if is_ready(ch)]
    if not rows: continue
    L += [f"## Free MHT-CET PYQ practice – {c['name']}", f"- [All {c['name']} chapters]({SITE}/free-library/{c['slug']}.html)"]
    L += [f"- [{s['name']} Ch {ch['n']}: {ch['title']} – MHT-CET PYQs with solutions]({chapter_url(c, s, ch)})" for s, ch in rows]
    L += [""]
open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(L))
print('llms.txt  /llms.txt')
