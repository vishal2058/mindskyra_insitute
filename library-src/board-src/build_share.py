#!/usr/bin/env python3
"""
Board Hacks – chapter PDFs and share pictures
  /12th/pdf/*.pdf              one PDF per chapter + the most expected questions of each subject
  /12th/share/<page>.jpg       1200×630 preview (WhatsApp, Google, Facebook)
  /12th/share/<page>-story.jpg 1080×1920 Instagram story
Run:  python3 library-src/board-src/build_share.py  then  python3 library-src/board-src/build_board.py  (puts the PDF sizes on the pages)
      needs: pip install playwright, and Google Chrome.   Options: pdf | img  to build only one kind; --only word,word  to build only files with a word in their name
"""
import os, sys
import build_board as bb
from build_board import E, ROOT, KIND, EXP, REP, years, pdf_name
from build_mocks import CSS as BASE
PDF = os.path.join(ROOT, '12th', 'pdf'); IMG = os.path.join(ROOT, '12th', 'share')
FONT = f"@font-face{{font-family:'Plus Jakarta Sans';src:url(file://{ROOT}/assets/fonts/plus-jakarta-sans.woff2);font-weight:200 800}}"
CSS = FONT + BASE + '''
body.pp{--c:#0b57e3;--line:#c3d4f3;--bg2:#eef4ff;--muted:#46527f;color:#101c4d}
.hd{border-color:#0b57e3}.hd b,h1,.sec{font-family:'Plus Jakarta Sans';letter-spacing:-.02em}h1{text-align:left;font-size:22pt;margin:6mm 0 1mm;color:#0a1464}.st{text-align:left;color:#0b57e3;margin-bottom:4mm}
.sec{text-align:left;font-size:14pt;margin:7mm 0 3mm;padding:2mm 4mm;border-radius:3mm;background:#e4efff;color:#0a1464}
.qq{display:block;margin:0 0 5.5mm;break-inside:auto}.qh{display:grid;grid-template-columns:10mm minmax(0,1fr);break-inside:avoid;break-after:avoid}.qh i{font-style:normal;font-weight:800;color:#0b57e3}.qh b{font-weight:700;color:#0a1464}.qh small{display:block;font-size:9pt;font-weight:600;color:var(--muted);margin-top:.6mm}.qh em{font-style:normal;color:#8a5200}
.an{border-left:.7mm solid #9cc3ff;margin:2mm 0 0 10mm;padding-left:4mm}.an p{margin:0 0 1.3mm}
.steps,.pts,.in{margin:0!important;padding-left:5.5mm!important}.steps>li::marker{font-weight:800;color:#0b57e3}.in{list-style:circle}.an li{margin:0 0 1mm!important}
.key{font-weight:600;color:#075f35}.key b{color:#075f35}.tw{margin-bottom:2mm}.an .katex-display{margin:1mm 0 1.6mm}.an .katex-display>.katex{white-space:normal}
'''
def q_html(q, S, no, chapter=''):
    n = len(q['y']); m = f'{q["m"]} mark{"s" if q["m"] > 1 else ""}' + (f' | {years(q["y"], S["exam"])}' if n else ' | Extra practice') + (f' | <em>Asked {n} times</em>' if n > 1 else ' | <em>Expected 2027</em>' if q.get('x') else '') + (f' | {E(chapter)}' if chapter else '')
    return f'<div class="qq"><div class="qh"><i>{no}.</i><div><b>{q["qh"]}</b><small>{m}</small></div></div><div class="an">{q["ah"]}</div></div>'
def doc(S, title, sub, groups):
    b = f'<div class="hd"><img src="file://{ROOT}/assets/logo-mark.png"><div><b>MindSkyra<sup>®</sup></b><span>Institute, Uttam Nagar, Pune</span></div><div>+91 70586 23898<br>www.mindskyra.com</div></div><h1>{E(title)}</h1><p class="st">{sub}</p>'
    for name, items in groups: b += f'<div class="sec">{name}</div>' + ''.join(items)
    b += f'<p class="nt">Year tags are for the Maharashtra Board HSC papers of {S["papers"]}. Questions are reworded for clarity. “Expected” is based on repeated questions. It is a guide for revision, not a guarantee. Free study material from www.mindskyra.com/12th/ © 2026 MindSkyra Institute.</p>'
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{E(title)} | MindSkyra</title><link rel="stylesheet" href="file://{ROOT}/free-library/katex/katex.min.css"><style>{CSS}</style></head><body class="pp bq"><div class="wm"><img src="file://{ROOT}/assets/logo-mark.png"><b>MindSkyra®</b></div>{b}</body></html>'
def groups(qs, S, ch=False):
    out = []; no = 0
    for k, (_, kn, _) in bb.kinds(S).items():
        g = []
        for x in qs:
            q, c = x if ch else (x, None)
            if q['k'] == k: no += 1; g.append(q_html(q, S, no if ch else q['no'], c['t'] if ch else ''))
        if g: out.append((kn, g))
    return out
def card(title, sub, icon, story, line):
    w, h = (1080, 1920) if story else (1200, 630); fs = (112 if len(title) < 24 else 92 if len(title) < 40 else 78) if story else (86 if len(title) < 24 else 70 if len(title) < 40 else 60)
    ic = icon.replace('<svg ', '<svg width="100%" height="100%" ', 1) if icon.startswith('<svg') else f'<img src="file://{ROOT}/assets/board/{icon}.svg" style="width:100%">'
    box = 'background:linear-gradient(135deg,#0a48dc,#1674ff 55%%,#35a4ff);color:#fff;box-shadow:inset 0 3px 0 rgba(255,255,255,.5),0 30px 50px -18px rgba(10,80,230,.6);padding:%s;border-radius:%s' % (('52px', '64px') if story else ('38px', '48px')) if icon.startswith('<svg') else ''
    size = (260 if story else 190)
    return f"""<html><head><meta charset="utf-8"><style>{FONT}*{{box-sizing:border-box;margin:0}}body{{width:{w}px;height:{h}px;overflow:hidden;font-family:'Plus Jakarta Sans';color:#0a1464;background:radial-gradient(900px 700px at 100% 0,#6fb0ff,transparent 70%),radial-gradient(800px 600px at 0 40%,#fff,transparent 70%),radial-gradient(900px 800px at 100% 100%,#5f9dff,transparent 70%),#cfe2ff;padding:{'150px 70px 190px' if story else '44px'};display:flex}}
.c{{flex:1;display:flex;flex-direction:column;border-radius:{64 if story else 44}px;padding:{'76px 68px' if story else '44px 52px'};background:linear-gradient(155deg,rgba(255,255,255,.93),rgba(255,255,255,.55) 60%,rgba(222,236,255,.75));border:3px solid #fff;box-shadow:inset 0 -14px 30px -12px rgba(94,155,255,.5),0 30px 60px -24px rgba(20,80,210,.5)}}
.l{{display:flex;align-items:center;gap:18px;font-weight:800;font-size:{46 if story else 34}px}}.l img{{width:{100 if story else 70}px}}.i{{width:{size}px;height:{size}px;{box}}}h1{{font-size:{fs}px;line-height:1.1;letter-spacing:-.03em;font-weight:800;text-wrap:balance}}p{{font-size:{46 if story else 31}px;font-weight:700;color:#0a3fb8;line-height:1.35;margin-top:{30 if story else 16}px}}
.b{{margin-top:auto;display:flex;align-items:center;justify-content:space-between;font-weight:700;font-size:{42 if story else 28}px}}.u{{background:linear-gradient(135deg,#0a48dc,#2a95ff);color:#fff;padding:{'26px 44px' if story else '14px 28px'};border-radius:99px}}</style></head><body><div class="c">
<div class="l"><img src="file://{ROOT}/assets/logo-mark.png">MindSkyra Institute</div>
{f'<div class="i" style="margin:130px 0 70px">{ic}</div><h1>{E(title)}</h1><p>{sub}</p><p style="color:#25306b;font-weight:500">{line}</p>' if story else f'<div style="display:grid;grid-template-columns:1fr {size}px;gap:36px;align-items:center;margin:auto 0"><div><h1>{E(title)}</h1><p>{sub}</p></div><div class="i">{ic}</div></div>'}
<div class="b" style="{'margin-top:auto' if story else 'margin-top:0'}"><span class="u">mindskyra.com/12th</span><span>Free, no login</span></div></div></body></html>"""
def main():
    from playwright.sync_api import sync_playwright
    data = bb.load(); only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else ['']; do = [a for a in sys.argv[1:] if a in ('pdf', 'img')] or ['pdf', 'img']; tot = 0
    os.makedirs(PDF, exist_ok=True); os.makedirs(IMG, exist_ok=True); docs, cards = [], [('class-12', 'Class 12 Board Hacks', 'Physics, Chemistry and Maths important questions with answers, HSC 2027', 'cap', f'{sum(S["N"] for S in data.values()):,} questions with point-wise answers, chapter by chapter')]
    for sid, S in data.items():
        nm = S['name']
        for c in S['chs']:
            docs.append((pdf_name(sid, c['slug']), f'{c["t"]}: Class 12 {nm}', doc(S, c['t'], f'Class 12 {nm}, chapter {c["i"]+1}. Important questions with answers for HSC 2027', ([('Most expected in 2027', ['<ol style="margin:0 0 2mm;padding-left:10mm">' + ''.join(f'<li style="margin-bottom:1mm">{q["qh"]} <small style="color:#46527f">(Q. {q["no"]})</small></li>' for q in c['rep']) + '</ol>'])] + groups(c['qs'], S)))))
            cards.append((f'{sid}-{c["slug"]}', c['t'], f'Class 12 {nm} important questions with answers, HSC 2027', c['g'], f'{len(c["qs"])} questions with point-wise answers. Free PDF.'))
        docs.append((pdf_name(sid, EXP), f'Most expected {nm} questions 2027', doc(S, f'Most expected {nm} questions 2027', f'Class 12 HSC, Maharashtra Board. {len(S["best"])} questions from all chapters, with answers', groups(S['best'], S, True))))
        again = []; no = 0
        for n in sorted({len(q['y']) for q, _ in S['again']}, reverse=True):
            g = []
            for q, c in S['again']:
                if len(q['y']) == n: no += 1; g.append(q_html(q, S, no, c['t']))
            again.append((f'Asked {n} times', g))
        docs.append((pdf_name(sid, REP), f'Repeated {nm} questions 2022 to 2026', doc(S, f'Repeated {nm} questions', f'Class 12 HSC, Maharashtra Board, 2022 to 2026. {no} questions with answers', again)))
        cards += [(sid, f'Class 12 {nm}', f'All {len(S["chs"])} chapters. Important questions with answers, HSC 2027', sid, f'{S["N"]} questions with point-wise answers. Free PDFs.'), (f'{sid}-{EXP}', f'Most expected {nm} questions 2027', 'Class 12 HSC board, with answers', 'expected', 'Repeated and high-mark board questions from every chapter. Free PDF.'), (f'{sid}-{REP}', f'Repeated {nm} questions', 'Class 12 HSC board 2022 to 2026, with answers', 'repeated', f'{len(S["again"])} questions the board asked again. Free PDF.')]
    docs = [d for d in docs if any(w in d[0] for w in only)]; cards = [c for c in cards if any(w in c[0] for w in only)]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome'), args=['--no-sandbox']); g = b.new_page(); tmp = '/tmp/msk-share.html'
        def show(h): open(tmp, 'w', encoding='utf-8').write(h); g.goto('file://' + tmp); g.evaluate('document.fonts.ready.then(()=>1)')
        if 'pdf' in do:
            for name, t, h in docs:
                show(h); f = os.path.join(PDF, name)
                g.pdf(path=f, format='A4', print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template='<span></span>', tagged=True, outline=False,
                      footer_template=f'<div style="font:7.5pt sans-serif;width:100%;padding:0 14mm;display:flex;justify-content:space-between;color:#555"><span>MindSkyra® Institute | www.mindskyra.com</span><span>{E(t)}</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>')
                tot += os.path.getsize(f)
            print(len(docs), 'PDFs', round(tot/1e6, 1), 'MB')
        if 'img' in do:
            for name, t, s, ic, line in cards:
                for st in (0, 1):
                    g.set_viewport_size({'width': 1080, 'height': 1920} if st else {'width': 1200, 'height': 630}); show(card(t, s, ic, st, line))
                    g.screenshot(path=os.path.join(IMG, name + ('-story' if st else '') + '.jpg'), type='jpeg', quality=82)
            print(2*len(cards), 'pictures')
        b.close()
if __name__ == '__main__': main()
