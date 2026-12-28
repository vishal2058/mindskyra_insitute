#!/usr/bin/env python3
"""
SEO for the pages that have no shared builder: home, guides, test hubs and test papers.
Sets the title, the description (also for WhatsApp / Facebook previews), the preview picture, the institute details for Google
and one line of links to our Pune and Maharashtra pages. Safe to run again: it replaces its own work.
Titles stay under 65 letters and descriptions under 160, because Google cuts longer ones.
Run LAST, after any other build script:   python3 library-src/seo.py
"""
import html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE = 'https://www.mindskyra.com'; E = html.escape
ORG = {'@context': 'https://schema.org', '@type': 'EducationalOrganization', '@id': SITE + '/#org', 'name': 'MindSkyra Institute', 'url': SITE + '/', 'logo': SITE + '/assets/logo.png', 'telephone': '+91-7058623898',
       'address': {'@type': 'PostalAddress', 'addressLocality': 'Uttam Nagar, Pune', 'addressRegion': 'Maharashtra', 'postalCode': '411023', 'addressCountry': 'IN'}}
P = {
 'index.html': ('Best Coaching Classes in Uttam Nagar, Pune | MindSkyra Institute', 'Coaching classes in Uttam Nagar, Pune for Class 7 to 12, HSC Science, MHT-CET, JEE and NEET. Online across Maharashtra. Free board questions and mock tests.', None),
 'jee.html': ('JEE Main 2026 Syllabus and Chapter Weightage | MindSkyra, Pune', 'JEE Main 2026 syllabus analysis with chapter weightage for Physics, Chemistry and Maths, by MindSkyra Institute, Uttam Nagar, Pune.', 'JEE Main guide'),
 'mhtcet.html': ('MHT-CET 2026 Syllabus, Weightage and Strategy | MindSkyra, Pune', 'MHT-CET 2026 syllabus with chapter-wise weightage and a study plan for Physics, Chemistry, Maths and Biology. By MindSkyra Institute, Uttam Nagar, Pune.', 'MHT-CET guide'),
 'tests/index.html': ('Free Mock Tests: MHT-CET, JEE Main and NEET, No Login', 'Free MHT-CET, JEE Main and NEET mock tests with real PYQs, score and solutions. No login, no phone number. By MindSkyra Institute, Pune.', None),
 'mhtcet/index.html': ('Free MHT-CET Mock Test 2027 (PCM): 5 Full Papers, No Login', '5 free MHT-CET PCM mock tests: 3 papers of real PYQs from 2020 to 2026 and 2 expected papers for 2027. 150 questions, 200 marks, chapter-wise report.', None),
 'mhtcet/pyq-mock-test-1.html': ('MHT-CET PYQ Mock Test 1 (PCM), 2020–2026 with Solutions', 'Free MHT-CET PCM mock test 1 of real previous year questions, 2020 to 2026. 150 questions, 200 marks, 180 minutes, solutions and chapter report. No login.', None),
 'mhtcet/pyq-mock-test-2.html': ('MHT-CET PYQ Mock Test 2 (PCM), 2020–2026 with Solutions', 'Second free MHT-CET PCM paper made only of previous year questions, 2020 to 2026, with date and shift. 200 marks, solutions and topic report. No login.', None),
 'mhtcet/pyq-mock-test-3.html': ('MHT-CET PYQ Mock Test 3 (PCM), 2020–2026 with Solutions', 'Third free MHT-CET PCM test of past questions, 2020 to 2026: 50 Physics, 50 Chemistry, 50 Maths. 200 marks with solutions and a report. No login.', None),
 'mhtcet/expected-2027-mock-test-1.html': ('MHT-CET 2027 Expected Mock Test 1 (PCM) with Solutions', 'Free MHT-CET 2027 expected paper 1 for PCM: 150 questions on the most repeated topics, 200 marks, 180 minutes, solutions and chapter report. No login.', None),
 'mhtcet/expected-2027-mock-test-2.html': ('MHT-CET 2027 Expected Mock Test 2 (PCM) with Solutions', 'Second free MHT-CET 2027 expected paper for PCM students: 150 questions, 200 marks, no negative marking, full solutions and topic report. No login.', None),
 'jee-main/index.html': ('Free JEE Main Mock Test 2027 and PYQ Tests with Solutions', 'Free JEE Main mock tests for 2027: 300-mark papers, real PYQs from 2021 to 2026, most expected questions, instant score and solutions. No login.', None),
 'jee-main/mock-test-1.html': ('JEE Main 2027 Mock Test 1: Free, 300 Marks, with Solutions', 'Free JEE Main 2027 full mock test: 75 questions, 300 marks, 3 hours, +4/−1 marking. Instant score, chapter analysis and step-by-step solutions.', None),
 'jee-main/pyq-mock-test-2.html': ('JEE Main PYQ Mock Test 2: 2021–2026 Questions, Solutions', 'Free JEE Main PYQ test: 75 previous year questions from 2021 to 2026 with exam date and shift. 300 marks, instant score, year-wise analysis, solutions.', None),
 'jee-main/most-expected-questions-2027.html': ('JEE Main 2027 Most Expected Questions with Solutions', 'JEE Main 2027 most expected questions in Physics, Chemistry and Maths: real PYQs from 2021 to 2026 and new practice, each solved. Free, no login.', None),
 'neet/index.html': ('Free NEET Mock Test 2027: 720 Marks, PYQs with Solutions', 'Free NEET PYQ mock test online: 180 real questions from 2020 to 2026, 720 marks, timer, +4/−1 marking, instant score, analysis and full solutions.', None),
 'neet/pyq-mock-test-1.html': ('NEET PYQ Mock Test 1: 720 Marks, 2020–2026, with Solutions', 'Free NEET mock test of 180 previous year questions, 2020 to 2026. 720 marks, 3 hours, instant score, chapter-wise and year-wise analysis, solutions.', None),
 'neet/most-expected-questions-2027.html': ('NEET 2027 Most Expected Questions with Solutions', 'NEET 2027 most expected questions in Physics, Chemistry, Botany and Zoology, from real PYQs of 2020 to 2026, with solutions. Free, no login.', None),
 '10th/index.html': ('Class 10 SSC Notes PDF, All Subjects | 10th Board Hack', 'Free SSC Class 10 notes PDF for Maharashtra Board: Maths, Science, English, Marathi, Hindi and Social Science. No login. By MindSkyra, Uttam Nagar, Pune.', None),
}
A, B = '<!-- seo.py -->', '<!-- /seo.py -->'
LINE = f'{A}<p class="msk-local noprint" style="margin:14px auto;padding:0 16px;max-width:900px;text-align:center;font-size:14px;line-height:1.9"><a href="/" style="text-decoration:underline">Home</a> · MindSkyra Institute, Uttam Nagar, Pune: <a href="/coaching-classes-uttam-nagar-pune.html" style="text-decoration:underline">coaching classes for Class 7 to 12</a> · <a href="/best-coaching-institute-maharashtra.html" style="text-decoration:underline">online for Maharashtra</a> · <a href="/12th/" style="text-decoration:underline">Class 12 Board Hacks</a></p>{B}'
def one(f, t, d, crumb):
    p = os.path.join(ROOT, f); s = open(p, encoding='utf-8').read(); assert len(t) <= 65 and 100 <= len(d) <= 160, (f, len(t), len(d))
    s = re.sub(re.escape(A) + '.*?' + re.escape(B), '', s, flags=re.S)
    i = s.index('</head>'); h, b = s[:i], s[i:]
    h, n = re.subn(r'<title>.*?</title>', lambda m: f'<title>{E(t)}</title>', h, count=1, flags=re.S); assert n
    for k, v in (('name="description"', d), ('property="og:title"', t), ('property="og:description"', d), ('name="twitter:title"', t), ('name="twitter:description"', d)):
        h = re.sub(r'(<meta %s content=")[^"]*(")' % re.escape(k), lambda m: m[1] + E(v) + m[2], h, count=1)
    if f != 'index.html':
        x = ''
        if 'og:image"' not in h: x += f'<meta property="og:image" content="{SITE}/assets/og-cover.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
        ld = [ORG]
        if crumb and 'BreadcrumbList' not in s: ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': crumb, 'item': f'{SITE}/{f}'}]})
        x += ''.join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in ld)
        h += A + x + B
        if '</footer>' in b: j = b.rindex('</footer>'); b = b[:j] + LINE + b[j:]
        elif crumb: j = b.rindex('</body>'); b = b[:j] + LINE + b[j:]
    open(p, 'w', encoding='utf-8').write(h + b)
for f, v in P.items(): one(f, *v)
print(len(P), 'pages')
