#!/usr/bin/env python3
"""
Local SEO for every public page. Run LAST (build_study.py calls it):   python3 library-src/seo_local.py
1. The same institute details (address, map, phone, hours) in the Google data of each page.
2. One visible section about our classes, matched to the page: Class 10 page -> Class 10 coaching, and so on.
The address and hours are copied from our Google Business Profile. If the profile changes, change BIZ here and run again.
Never add ratings to the Google data (Google does not allow an institute to mark up its own reviews) and never write "No. 1" (CCPA rules).
"""
import glob, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE = 'https://www.mindskyra.com'
PLACE = 'ChIJJes7ZJCVwjsR-UpqZsxR97U'
STREET = '2nd Floor, Shabri Developers, NDA Road, near Sanjeevani Hospital'
ADDRESS = STREET + ', Uttam Nagar, Shivane, Pune 411023'
MAP = f'https://www.google.com/maps/place/?q=place_id:{PLACE}'
DIR = f'https://www.google.com/maps/dir/?api=1&amp;destination=MindSkyra+Institute+Uttam+Nagar+Pune&amp;destination_place_id={PLACE}'
BIZ = {'@type': ['EducationalOrganization', 'LocalBusiness'], 'telephone': '+91-7058623898', 'image': SITE + '/assets/og-cover.jpg', 'priceRange': '₹₹', 'hasMap': MAP,
       'address': {'@type': 'PostalAddress', 'streetAddress': STREET + ', Uttam Nagar, Shivane', 'addressLocality': 'Pune', 'addressRegion': 'Maharashtra', 'postalCode': '411023', 'addressCountry': 'IN'},
       'geo': {'@type': 'GeoCoordinates', 'latitude': 18.46173, 'longitude': 73.77329},
       'openingHoursSpecification': {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], 'opens': '08:00', 'closes': '20:30'}}
BASE = {'@id': SITE + '/#org', 'name': 'MindSkyra Institute', 'url': SITE + '/', 'logo': SITE + '/assets/logo.png'}
L10, L12, LENT, L79, LALL = ('/class-10-coaching-uttam-nagar-pune.html', '/class-11-12-science-coaching-uttam-nagar-pune.html', '/mht-cet-jee-neet-coaching-uttam-nagar-pune.html', '/class-7-8-9-coaching-uttam-nagar-pune.html', '/coaching-classes-uttam-nagar-pune.html')
LINKS = [(L79, 'Class 7 to 9'), (L10, 'Class 10'), (L12, 'Class 11 and 12 Science'), (LENT, 'MHT-CET, JEE and NEET'), (LALL, 'All classes and fees')]
SKIP = {'admin.html', 'app.html', 'teacher.html', 'login.html', 'offline.html', 'review.html', 'google6e37e34f2feacc72.html'}
A, B = '<!-- local -->', '<!-- /local -->'
CSS = ('<style>.lo{max-width:1120px;margin:44px auto 24px;padding:0 20px;font-size:16px;line-height:1.6;text-align:left;color:inherit}.lo h2{margin:0 0 6px;padding:0;border:0;background:none;font-size:23px;line-height:1.3;color:inherit;text-align:left}.lo p{margin:0 0 8px;max-width:72ch;color:inherit}'
       '.lo a{display:inline-flex;align-items:center;min-height:44px;margin:0 18px 0 0;padding:0;color:inherit;font-weight:700;text-decoration:underline;text-underline-offset:3px}body:has(#exam:not(.hide)) .lo{display:none}@media print{.lo{display:none}}</style>')   # colours come from the page, so day, night and dark pages all stay readable
def kind(f):
    if f.startswith(('10th/', 'free-library/ssc-class-10')): return L10, 'Class 10 coaching in Uttam Nagar, Pune', 'MindSkyra Institute teaches SSC and CBSE Class 10 in small batches, with weekly tests, board papers and prelims.'
    if f.startswith(('mhtcet', 'jee', 'neet/', 'tests/')): return LENT, 'MHT-CET, JEE and NEET coaching in Uttam Nagar, Pune', 'MindSkyra Institute prepares Class 11 and 12 Science students for the HSC board together with MHT-CET, JEE Main and NEET foundation.'
    if f.startswith(('11th/', '12th/', 'free-library/hsc')): return L12, 'Class 11 and 12 Science coaching in Uttam Nagar, Pune', 'MindSkyra Institute teaches PCM and PCB for the HSC board, with MHT-CET, JEE Main and NEET foundation and weekly tests.'
    return LALL, 'Coaching classes in Uttam Nagar, Pune', 'MindSkyra Institute teaches Class 7 to 12: SSC, CBSE and HSC Science, with MHT-CET, JEE and NEET preparation.'
def block(f):
    u, h, x = kind(f); dk = ''
    here = '/' + f
    links = ''.join(f'<a href="{l}">{n}</a>' for l, n in LINKS if l != here)
    return (f'{A}{CSS}<section class="lo noprint" aria-label="Our classes in Pune"><h2>{h}</h2><p>{x} Students come from Uttam Nagar, Shivane, Warje, Kothrud and NDA Road. Online classes are open to all of Maharashtra.</p>'
            f'<p><b>Address:</b> {ADDRESS}. Open every day, 8:00 am to 8:30 pm.</p>'
            f'<div><a href="https://wa.me/917058623898?text=Hi%20MindSkyra%2C%20I%20want%20a%20free%20demo%20class.">Book a free demo on WhatsApp</a><a href="tel:+917058623898">Call +91 70586 23898</a><a href="{DIR}" target="_blank" rel="noopener">Get directions</a></div><div>{links}</div></section>{B}')
def fix(o):
    """Give each full copy of the institute the same details. Returns True if one was found."""
    hit = False
    if isinstance(o, dict):
        if o.get('@id') == SITE + '/#org' and 'name' in o: o.update(BIZ); hit = True
        for k, v in o.items():
            if isinstance(v, (dict, list)): hit = fix(v) or hit
    elif isinstance(o, list):
        for v in o: hit = fix(v) or hit
    return hit
def one(f):
    p = os.path.join(ROOT, f); s = old = open(p, encoding='utf-8').read(); found = []
    def ld(m):
        d = json.loads(m[2]); h = fix(d)
        if not h: return m[0]
        found.append(1); return m[1] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + m[3]
    s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, s, flags=re.S)
    if not found: s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', **BASE, **BIZ}, ensure_ascii=False) + '</script>\n</head>', 1)
    s = re.sub(re.escape(A) + '.*?' + re.escape(B), '', s, flags=re.S)
    s = re.sub(r'<!-- seo\.py --><p class="msk-local.*?<!-- /seo\.py -->', '', s, flags=re.S)   # the older one-line version
    if f != 'index.html':   # the home page has its own Visit Us section
        i = s.rfind('<footer'); i = i if i > 0 else s.rindex('</body>')
        if f.startswith(('jee-main/', 'neet/')) and '<footer' not in s: i = s.index('<script', s.index('<body'))
        s = s[:i] + block(f) + s[i:]
    if s != old: open(p, 'w', encoding='utf-8').write(s)
    return s != old
def main():
    F = [os.path.relpath(p, ROOT) for p in glob.glob(ROOT + '/**/*.html', recursive=True)]
    F = [f for f in F if not f.startswith('library-src') and f not in SKIP]
    print('local details on', len(F), 'pages,', sum(one(f) for f in F), 'changed')
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import seo_chapters; seo_chapters.main()
if __name__ == '__main__': main()
