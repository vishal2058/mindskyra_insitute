#!/usr/bin/env python3
"""
One real-data section on every Class 11 and 12 chapter page: chapter number, question types, questions per exam year, topics, and the matching board / MHT-CET page.
All numbers are counted from the page itself, so nothing here is typed by hand. Called by seo_local.py. Safe to run again.
"""
import collections, glob, html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B = '<!-- chapter -->', '<!-- /chapter -->'; E = html.escape
CSS = ('<style>.cf{max-width:1120px;margin:36px auto 0;padding:0 20px;font-size:16px;line-height:1.6;text-align:left;color:inherit}.cf h2{margin:0 0 6px;padding:0;border:0;background:none;font-size:23px;line-height:1.3;color:inherit}.cf h3{margin:18px 0 4px;font-size:17px;color:inherit}.cf p{margin:0 0 6px;max-width:72ch;color:inherit}'
       '.cf table{border-collapse:collapse;margin:4px 0;font-size:15.5px}.cf td,.cf th{padding:7px 22px 7px 0;text-align:left;border-bottom:1px solid rgba(130,135,180,.35);color:inherit;background:none}.cf ul{margin:0;padding:0;list-style:none;columns:2;column-gap:36px}.cf li{break-inside:avoid;padding:3px 0}.cf a{color:inherit;font-weight:700;text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:5px 0}@media(max-width:640px){.cf ul{columns:1}}@media print{.cf{display:none}}</style>')
SUB = {'physics': 'Physics', 'chemistry': 'Chemistry', 'maths': 'Maths'}
clean = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<svg.*?</svg>|<[^>]+>', '', x, flags=re.S))).strip()
pl = lambda n, w='question': f'{n} {w}{"" if n == 1 else "s"}'
def strip(s): return re.sub(re.escape(A) + '.*?' + re.escape(B), '', s, flags=re.S)
def read(u): return strip(open(ROOT + u, encoding='utf-8').read())
def years(c, head):
    return f'<table><thead><tr><th>{head}</th><th>Questions</th></tr></thead><tbody>' + ''.join(f'<tr><td>{y}</td><td>{n}</td></tr>' for y, n in sorted(c.items(), reverse=True)) + '</tbody></table>' if c else ''
def topics(s):   # MHT-CET page: id, title, number of questions, in order
    return [(i, E(html.unescape(t)), int(n)) for i, t, n in re.findall(r'<section class="topic" id="([^"]+)" data-title="([^"]+)">.*?<span class="cnt">(\d+) question', s, flags=re.S)]
def put(u, sec):
    s = read(u); i = s.rfind('<!-- local -->'); i = i if i > 0 else s.rfind('<footer'); assert i > 0, u
    n = s[:i] + A + CSS + '<section class="cf noprint">' + sec + '</section>' + B + s[i:]
    if n != open(ROOT + u, encoding='utf-8').read(): open(ROOT + u, 'w', encoding='utf-8').write(n)
def board(u, sub, cet, no):
    s = read(u); t = clean(re.search(r'<h1[^>]*>(.*?)<small', s, re.S)[1]); N = SUB[sub]
    secs = [(clean(h), body.count('<details')) for h, body in re.findall(r'<section class="sec qsec"[^>]*>.*?<h2[^>]*>(.*?)</h2>(.*?)</section>', s, flags=re.S)]
    yr = collections.Counter()
    for d in re.findall(r'<div class="tags">(.*?)</div>', s, flags=re.S):
        for y in set(re.findall(r'\b(?:Jan|Feb|Mar|Jun|Jul|Aug|Sep|Oct) (20\d\d)', d)): yr[y] += 1
    tp = topics(read(cet)); total = sum(n for _, n in secs); pdf = re.search(r'href="(/12th/pdf/[^"]+)"', s)
    x = f'<h2>{E(t)}: Class 12 {N} chapter {no}, HSC previous year questions</h2><p>This page has {pl(total)} with answers for the Maharashtra Board: ' + ', '.join(f'{n} in “{E(h)}”' for h, n in secs if n) + '.</p>'
    if yr: x += f'<h3>{E(t)} questions in past board papers</h3>' + years(yr, 'HSC board year') + '<p>A question asked in two different years is counted in both.</p>'
    if tp: x += f'<h3>Topics in {E(t)}</h3><ul>' + ''.join(f'<li>{a}</li>' for _, a, _ in tp) + '</ul>'
    x += '<h3>Study this chapter further</h3><ul>' + f'<li><a href="{cet}">{E(t)} MHT-CET PYQs, MCQs and formulas</a></li>' + (f'<li><a href="{pdf[1]}">{E(t)} question bank PDF</a></li>' if pdf else '') + f'<li><a href="/12th/{sub}/#board-mocks">Class 12 {N} board mock papers with solutions</a></li><li><a href="/12th/{sub}/most-expected-questions-2027.html">Most expected {N} questions for HSC 2027</a></li></ul>'
    put(u, x); return total
def cet(u, cls, sub, no, brd):
    s = read(u); t = clean(re.search(r'<h1[^>]*>(.*?) – ', s, re.S)[1]); N = SUB[sub]; tp = topics(s); assert tp, u
    yr = collections.Counter(re.findall(r'class="src">MHT-CET (20\d\d)', s)); q = sum(n for *_, n in tp)
    x = f'<h2>{E(t)} MCQs by topic: Class {cls} {N} chapter {no}</h2><p>{pl(q)} with solutions for MHT-CET and the Maharashtra Board Class {cls} syllabus.</p><ul>' + ''.join(f'<li><a href="#{i}">{a}</a> ({n})</li>' for i, a, n in tp) + '</ul>'
    if yr: x += f'<h3>{E(t)} questions by MHT-CET year</h3>' + years(yr, 'MHT-CET year') + (f'<p>Counts only the {sum(yr.values())} questions marked with an exam date.</p>' if sum(yr.values()) < q else '')
    x += '<h3>Study this chapter further</h3><ul>' + (f'<li><a href="{brd}">{E(t)} important questions for the HSC board exam</a></li>' if brd else '') + f'<li><a href="/{cls}th/{sub}/">All Class {cls} {N} chapters</a></li><li><a href="/mhtcet/">Free MHT-CET mock tests (PCM)</a></li><li><a href="/mhtcet.html">MHT-CET syllabus and chapter weightage</a></li></ul>'
    put(u, x); return q
def main():
    lib = {c['slug']: c for c in json.load(open(ROOT + '/library-src/library.json', encoding='utf-8'))['classes']}; nb = nc = 0
    for cls in ('12', '11'):
        for s in lib[f'hsc-class-{cls}-pcm']['subjects']:
            sub = s['slug'].split('-')[0]
            for k, c in enumerate(s['chapters']):
                u = f'/free-library/hsc-class-{cls}-pcm/{s["slug"]}-{c["slug"]}.html'
                if not os.path.exists(ROOT + u): continue
                src = read(u); m = re.search(r'· Chapter (\d+)', src); no = m[1] if m else k + 1
                if sub == 'maths': no = f'{no} (Part {s["slug"][-1]})'
                b = f'/12th/{sub}/{c["slug"]}.html'; b = b if cls == '12' and os.path.exists(ROOT + b) else ''
                cet(u, cls, sub, no, b); nc += 1
                if b: board(b, sub, u, no); nb += 1
    print('chapter sections:', nb, 'board pages,', nc, 'MHT-CET pages')
if __name__ == '__main__': main()
