#!/usr/bin/env python3
"""
Two pages for parents and students who search for coaching:
  /coaching-classes-uttam-nagar-pune.html      local page (Uttam Nagar, Shivane, Warje, NDA Road, Kothrud)
  /best-coaching-institute-maharashtra.html    how to choose an institute, and what we offer online for Maharashtra
Every fact here (fees, results, batches) is also on the home page. Change both together.
Do not write "No. 1", ranks or results that we cannot prove: the CCPA coaching advertisement guidelines 2024 do not allow it.
Run:  python3 library-src/board-src/build_local.py
"""
import build_board as bb
from build_board import E, I, SITE, ORG, LOCAL, STATE, WA, TODAY, SUBJECTS
NAV = [('/', 'Home', 'Home', 'home'), (LOCAL, 'Classes in Pune', 'Pune', 'user'), (STATE, 'Maharashtra', 'Choose', 'star'), ('/free-library.html', 'Free Study Resources', 'Free study', 'free'), ('/12th/', 'Board Hacks', 'Class 12', 'papers')]
FEES = [('Class 7', 'SSC / CBSE', '₹14,000', '₹1,400'), ('Class 8', 'SSC / CBSE', '₹15,000', '₹1,500'), ('Class 9', 'SSC / CBSE', '₹18,000', '₹1,800'), ('Class 10', 'SSC / CBSE', '₹22,500', '₹2,250'), ('Class 11 Science', 'PCM / PCB', '₹45,000', '₹4,500'), ('Class 12 Science', 'PCM / PCB', '₹48,000', '₹4,800')]
def table(head, rows): return '<div class="tw g"><table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'
def ul(x): return '<ul class="pts" style="max-width:70ch">' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'
def sec(h, p, body): return f'<section class="sec"><h2>{h}</h2><p>{p}</p>{body}</section>'
def cta(msg):
    from urllib.parse import quote
    return f'<nav class="nx" aria-label="Contact"><a class="n g" href="https://wa.me/{WA}?text={quote(msg)}"><span class="ic">{I["wa"]}</span><span><small>Free demo class</small><b>Message us on WhatsApp</b></span>{I["arrow"]}</a><a class="g" href="tel:+{WA}"><small>Call</small><b>+91 70586 23898</b></a><a class="g" href="/#contact"><small>Or fill in the form</small><b>Book a free demo</b></a></nav>'
def faq(F): return '<section class="sec faq"><h2>Questions parents ask</h2><p></p>' + ''.join(f'<details class="g"><summary>{q}</summary><p>{a}</p></details>' for q, a in F) + '</section>'
def build(url, t, d, h1, small, lead, body, F, crumb, extra):
    items = [('Home', '/'), (crumb, url)]
    main = f'<main><div class="wrap">{bb.crumb_html(items).replace("Back to Home", "Home")}<div class="head"><h1>{h1}<small>{small}</small></h1><p>{lead}</p></div>{body}{faq(F)}</div></main>'
    sch = [bb.crumbs(items)] + extra + [{'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in F]}]
    bb.write(url, bb.page(t, d, SITE + url, main, sch, brand='Uttam Nagar, Pune', nav=NAV)); print(url)

RESULT = 'In the last 3 board years, 5 of our students scored 90% and above and more than 25 scored 80% and above.'
WEEK = [('Monday', 'New concept lecture'), ('Tuesday', 'Practice and worksheets'), ('Wednesday', 'New concept lecture'), ('Thursday', 'Doubt-solving session'), ('Friday', 'Revision and board questions'), ('Saturday / Sunday', 'Weekly test, with marks sent on WhatsApp')]
def main():
    local = sec('Classes we teach', 'Classroom batches in Uttam Nagar, with an online option.', table(['Class', 'Board or stream', 'Classroom, per year', 'Online'], FEES) + '<p class="note" style="margin-top:10px">EMI, a 15% sibling discount and merit scholarships are available. Study material, tests and board papers are included.</p>')
    local += sec('What a student gets', 'The same system for every batch.', ul(['<b>Small batches</b>, so teachers know the weak areas of each student.', '<b>Weekly tests</b> that are checked and discussed.', '<b>Board papers and prelims</b> in exam conditions.', '<b>Doubt-solving time</b> every week.', '<b>Marks and attendance</b> sent to parents on WhatsApp.', '<b>MHT-CET, JEE Main and NEET foundation</b> with Class 11 and 12 Science.']))
    local += sec('A usual week', 'Exact timings are different for each batch.', table(['Day', 'Plan'], WEEK))
    local += sec('Our board results', 'Real numbers, last 3 board years.', f'<p class="txt" style="margin-top:0">{RESULT} See <a href="/#results">results</a> and <a href="/#faculty">our faculty</a>.</p>')
    local += sec('Areas we serve', 'Our classroom is in Uttam Nagar, Pune 411023, near NDA Road.', '<ul class="facts">' + ''.join(f'<li><b>{a}</b></li>' for a in ('Uttam Nagar', 'Shivane', 'NDA Road', 'Warje', 'Kothrud')) + '<li>Online: all of Pune, Maharashtra and India</li></ul><p class="txt"><a href="https://www.google.com/maps/search/?api=1&amp;query=MindSkyra+Institute+Uttam+Nagar+Pune">Open directions and Google reviews</a></p>')
    local += cta('Hi MindSkyra, I want to book a free demo class in Uttam Nagar, Pune.')
    local += sec('Try our study material first', 'Free, no login.', '<p class="txt" style="margin-top:0"><a href="/12th/">Class 12 Board Hacks</a>, <a href="/10th/">Class 10 Board Hacks</a>, <a href="/free-library.html">MHT-CET PYQs for Class 11 and 12</a> and <a href="/tests/">free mock tests</a>.</p>')
    F = [('Which are the best coaching classes in Uttam Nagar, Pune?', 'The best class is the one that fits your child. Compare batch size, weekly tests, who teaches, board results and fees, and attend a demo class. MindSkyra Institute in Uttam Nagar offers small batches, weekly tests, WhatsApp updates to parents and a free demo class.'),
         ('Do you have Class 11 and 12 Science coaching near Warje and Shivane?', 'Yes. Our Uttam Nagar classroom is close to Shivane, Warje and NDA Road. We teach PCM and PCB for the HSC board, with MHT-CET, JEE Main and NEET foundation.'),
         ('What are the fees?', 'Classroom fees for one year are ₹14,000 for Class 7, ₹15,000 for Class 8, ₹18,000 for Class 9, ₹22,500 for Class 10, ₹45,000 for Class 11 Science and ₹48,000 for Class 12 Science. Online classes cost less.'),
         ('Do you teach both SSC and CBSE?', 'Yes. Classes 7 to 10 are taught for both SSC (Maharashtra State Board) and CBSE.'),
         ('Can we attend a demo class first?', 'Yes, it is free. WhatsApp or call +91 70586 23898.')]
    biz = {'@context': 'https://schema.org', '@type': ['EducationalOrganization', 'LocalBusiness'], '@id': SITE + '/#org', 'name': 'MindSkyra Institute', 'url': SITE + '/', 'logo': SITE + '/assets/logo.png', 'image': SITE + '/assets/og-cover.jpg', 'telephone': '+91-7058623898', 'email': 'support@mindskyra.com', 'priceRange': '₹₹', 'address': ORG['address'],
           'areaServed': [{'@type': 'Place', 'name': f'{a}, Pune'} for a in ('Uttam Nagar', 'Shivane', 'NDA Road', 'Warje', 'Kothrud')] + [{'@type': 'State', 'name': 'Maharashtra'}]}
    build(LOCAL, 'Best Coaching Classes in Uttam Nagar, Pune | Class 7 to 12', 'Coaching classes in Uttam Nagar, Pune for Class 7 to 12: SSC, CBSE, HSC Science, MHT-CET, JEE and NEET. Small batches, weekly tests, free demo class.',
          'Coaching classes in Uttam Nagar, Pune', 'Class 7 to 12, SSC, CBSE and HSC Science', 'Looking for the best coaching classes near Uttam Nagar, Shivane, Warje or NDA Road? Here is what we teach, what it costs and how a week looks, so that you can compare and decide.', local, F, 'Coaching classes in Uttam Nagar', [biz])

    how = [('Batch size', 'How many students are in one batch? Will the teacher know my child?'), ('Tests', 'How often are tests held, and who checks them?'), ('Teachers', 'Who will teach each subject? Can we attend one class?'), ('Results', 'How many students scored 80% or 90%, out of how many, and in which year?'), ('Board and entrance', 'Does the plan cover the HSC board and MHT-CET, JEE or NEET together?'), ('Fees', 'What is the full fee, what is included, and what is the refund rule?'), ('Updates', 'How will parents get marks and attendance?')]
    st = sec('7 things to check before you join', 'Ask these questions at any institute, ours too.', table(['Check', 'Ask this'], how))
    st += sec('What MindSkyra offers', 'Classroom in Uttam Nagar, Pune. Online for students anywhere in Maharashtra.', table(['Check', 'Our answer'], [('Batch size', 'Small batches with personal attention'), ('Tests', 'Weekly tests, chapter tests, board papers and prelims'), ('Teachers', 'Engineers, and engineering and medical students. <a href="/#faculty">Meet them</a>'), ('Results', RESULT), ('Board and entrance', 'HSC, SSC and CBSE, with MHT-CET, JEE Main and NEET foundation in Class 11 and 12'), ('Fees', 'Classroom ₹14,000 to ₹48,000 a year. Online ₹1,400 to ₹4,800. <a href="/#fees">Full fee list</a>'), ('Updates', 'Marks, attendance and notices on WhatsApp, and a student dashboard')]))
    st += cta('Hi MindSkyra, I want to know about online classes for Maharashtra Board.')
    st += sec('Test our teaching for free', 'Use our Maharashtra Board material before you decide. No login.', '<nav class="three" aria-label="Free material">' + ''.join(f'<a class="g" href="{u}"><img src="/assets/board/{i}.svg" alt="" width="66" height="66"><span><b>{n}</b><small>{x}</small></span>{I["right"]}</a>' for u, i, n, x in (('/12th/', 'cap', 'Class 12 Board Hacks', 'Expected and repeated questions, papers with solutions'), ('/mhtcet/', 'cet', 'MHT-CET mock tests', '5 full PCM papers with a report'), ('/free-library.html', 'papers', 'Class 11 and 12 PYQs', 'Every chapter, solved step by step'))) + '</nav>')
    F2 = [('Which is the best coaching institute in Maharashtra?', 'There is no official ranking of coaching institutes in Maharashtra. Compare batch size, tests, teachers, proven results and fees, and attend a demo class. MindSkyra Institute, Uttam Nagar, Pune teaches Class 7 to 12 in the classroom, and online for students across Maharashtra.'),
          ('Can I join MindSkyra from outside Pune?', 'Yes. Live online classes are open to students across Maharashtra and India.'),
          ('Is online coaching good for the HSC board exam?', 'It can work well if the student attends live, writes weekly tests on paper and gets doubts solved. If a student needs close supervision, classroom teaching is usually better.'),
          ('Do you prepare students for MHT-CET with the board?', 'Yes. Class 11 and 12 Science students prepare for the HSC board together with MHT-CET, JEE Main and NEET foundation.')]
    build(STATE, 'Best Coaching Institute in Maharashtra: How to Choose | HSC, SSC', 'How to choose the best coaching institute in Maharashtra for HSC, SSC, MHT-CET, JEE and NEET: 7 checks, plus fees and online classes at MindSkyra, Pune.',
          'How to choose the best coaching institute in Maharashtra', 'For HSC, SSC, CBSE, MHT-CET, JEE and NEET students', 'Every institute says it is the best. These 7 checks help parents and students see what is behind the words.', st, F2, 'Coaching institute in Maharashtra', [{'@context': 'https://schema.org', '@type': 'Article', 'headline': 'How to choose the best coaching institute in Maharashtra', 'url': SITE + STATE, 'inLanguage': 'en-IN', 'dateModified': TODAY, 'author': ORG, 'publisher': ORG, 'image': SITE + '/assets/og-cover.jpg'}])
if __name__ == '__main__': main()
