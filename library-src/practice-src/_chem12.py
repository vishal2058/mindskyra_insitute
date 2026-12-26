"""Helpers for the HSC Class 12 Chemistry chapter sources (fully worked solutions).

Every solution is stored as {"concept", "formula", "steps", "trap"}; build.py prints it as
Concept -> Formula -> Step 1, 2, 3 ... -> Answer -> Common mistake.

Text format used by Chapter.dsl():
  # id | Topic title        start a topic
  N ...                     concept notes (HTML; following unmarked lines belong to it)
  F name :: latex           formula card
  M ...                     one line of the "How to solve" recipe
  T ...                     CET tip
  K key :: text             concept that several questions share (use it with  c @key)
  Q codes | question        codes as in _chem.S()  ("260519E 240510M", or P for practice)
  = right answer            - wrong || wrong || wrong
  c concept   f formula   > step   ! common mistake
Outside $...$, {H2SO4} is short for a chemical formula or equation (\\ce{...}).
Numericals go through Chapter.num(): the answer and the steps come from the same computed value.
"""
import json, math, os, random, re
from collections import Counter
from _chem import S

HERE = os.path.dirname(os.path.abspath(__file__))
_BANK = json.load(open(os.path.join(HERE, '..', 'mhtcet-src', 'bank', 'chemistry.json'), encoding='utf-8'))
_SPLIT = re.compile(r'(\$[^$]+\$)')


def txt(t):
    """plain-text fields are escaped by build.py, so keep real < and > here (notes stay HTML)"""
    return ce(t).replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')


def ce(t):
    out = _ce(t)
    bad = [p for p in _SPLIT.split(out) if not p.startswith('$') and re.search(r'[{}\\$]', p)]
    assert not bad, 'unmatched brace, backslash or $ in: ' + t
    return out


def _ce(t):
    return ''.join(p if p.startswith('$') and len(p) > 1 else re.sub(r'\{([^{}]+)\}', lambda m: r'$\ce{' + m.group(1) + '}$', p)
                   for p in _SPLIT.split(t))


def n(x, sig=3):
    """number -> LaTeX with `sig` significant figures"""
    if x == 0: return '0'
    e = math.floor(math.log10(abs(x)))
    if -3 <= e < 5:
        d = max(sig - 1 - e, 0)
        s = f'{x:.{d}f}'
        return s.rstrip('0').rstrip('.') if '.' in s else s
    m, p = f'{x:.{sig - 1}e}'.split('e')
    m = m.rstrip('0').rstrip('.') if '.' in m else m
    return (rf'{m}\times10^{{{int(p)}}}' if m != '1' else rf'10^{{{int(p)}}}')


def strip(t):
    return re.sub(r'<[^>]+>|\$|\\ce|\\text|[{}^_\s⁻⁺⁴−-]', '', t).lower()


def unfold(sol):
    """a one-line calculation $x=formula=values=result$ becomes one step for each part"""
    if len(sol['steps']) != 1: return sol
    m = re.fullmatch(r'(?:([^$]*)\s)?\$([^$]+)\$(\s?[^$=]*)', sol['steps'][0])
    if not m or 'ce{' in m[2]: return sol
    parts = m[2].split('=')
    if len(parts) < 3 or any(x.count('{') != x.count('}') or not x.strip() for x in parts): return sol
    lead, unit, x = (m[1] or '').strip(), m[3], parts[0]
    st = []
    for i, part in enumerate(parts[1:]):
        last = i == len(parts) - 2
        say = 'Work it out:' if last else 'Write the formula:' if re.search(r'[A-Za-z]', re.sub(r'\\[a-zA-Z]+', '', part)) else 'Put in the values:'
        st.append(f'{lead + " " if lead and not i else ""}{say} ${x}={part}${unit if last else ""}')
    return {**sol, 'steps': st}


# The same paper question is already on the page with its original options: do not list it twice.
TWICE = [('2021 · 22 Sep (M)', 'tert-Butyl bromide is heated with'), ('2026 · 13 May (E)', 'tert-Butyl alcohol in the carbinol'), ('2026 · 15 May (M)', 'Phenol is heated with zinc'),
         ('2025 · 05 May (E)', 'Which is a dicarboxylic acid?'), ('2024 · 02 May (E)', 'Which is a tricarboxylic acid?'), ('2026 · 20 Apr (E)', 'Hinsberg’s reagent is'),
         ('2026 · 19 May (E)', 'Which of the following is an elastomer?'), ('2025 · 27 Apr (E)', 'Which of the following is a thermosetting polymer?'), ('2026 · 13 May (E)', 'Which of the following is a biodegradable polymer?', 'ylon 2'),
         ('2024 · 10 May (E)', 'A weak monobasic acid is'), ('2024 · 02 May (M)', 'Which salt solution turns red'), ('2023 · 11 May (E)', 'Which salt hydrolyses to give'),
         ('2023 · 14 May (E)', 'Which of the following is a path function?'), ('2025 · 05 May (E)', 'Which of the following is an inner transition element?'),
         ('2026 · 13 May (M)', 'Which of the following is a hexadentate ligand?', '^4-'), ('2026 · 13 May (E)', 'Which complex exhibits geometrical isomerism?', 'Pt(NH3)2Cl2')]


class Chapter:
    def __init__(self, name, title):
        self.name, self.title, self.T, self.K = name, title, [], {}

    def topic(self, tid):
        return next(t for t in self.T if t['id'] == tid)

    def _c(self, c):
        return self.K[c[1:]] if c.startswith('@') else c

    def add(self, tid, codes, q, right, wrong, c, f, steps, trap=None):
        assert len(wrong) == 3 and len({right, *wrong}) == 4, (q, right, wrong)
        assert steps, q
        sol = {'concept': txt(self._c(c)), 'formula': txt(f) if f else '', 'steps': [txt(s) for s in steps], 'trap': txt(trap) if trap else ''}
        self.topic(tid)['qs'].append((codes if codes.startswith('MHT') else S(codes), txt(q), txt(right), [txt(w) for w in wrong], sol))

    def num(self, tid, codes, q, val, unit, cands, c, f, steps, trap=None, sig=3):
        """numerical question: cands = values reached by typical mistakes (extra ones are made up if they coincide)"""
        w = lambda v: f'${n(v, sig)}' + (rf'\ {unit}' if unit else '') + '$'
        right, wrong = w(val), []
        for v in list(cands) + [val * k for k in (2, .5, 1.5, .75, 1.25, 3)]:
            if w(v) != right and w(v) not in wrong: wrong.append(w(v))
            if len(wrong) == 3: break
        self.add(tid, codes, q, right, wrong, c, f, steps, trap)

    def dsl(self, text):
        q = None
        def flush():
            nonlocal q
            if q: self.add(self.T[-1]['id'], q['Q'][0], q['Q'][1], q['='], q['-'], q['c'], q.get('f'), q['>'], q.get('!'))
            q = None
        last = None
        for raw in text.strip('\n').split('\n'):
            line = raw.strip()
            if not line: continue
            k, _, v = line.partition(' '); v = v.strip()
            if k == '#':
                flush(); i, t = [x.strip() for x in v.split('|')]
                self.T.append({'id': i, 'title': t, 'notes': '', 'formulas': [], 'method': [], 'tip': None, 'qs': []})
            elif k == 'N': self.T[-1]['notes'] += ce(v)
            elif k == 'F': a, b = v.split(' :: '); self.T[-1]['formulas'].append([a, b])
            elif k == 'M': self.T[-1]['method'].append(txt(v))
            elif k == 'T': self.T[-1]['tip'] = txt(v)
            elif k == 'K': a, b = v.split(' :: ', 1); self.K[a] = b
            elif k == 'Q': flush(); a, b = v.split(' | ', 1); q = {'Q': (a.strip(), b), '>': []}
            elif k == '-': q['-'] = [x.strip() for x in v.split('||')]
            elif k == '>': q['>'].append(v)
            elif k in ('=', 'c', 'f', '!'): q[k] = v
            elif last == 'N': self.T[-1]['notes'] += ' ' + ce(line); continue
            else: raise SystemExit(f'{self.name}: cannot read line: {line}')
            last = k
        flush()

    def pick(self, tid, q, D, target, c, codes='', extra=0):
        """“Which of these is X?” from a fact table D = {category: {item: reason}}.
        codes: one card per dated session; extra: number of additional practice cards. Every option is explained."""
        rng = random.Random(self.name + q + target)
        rights = list(D[target]); others = [(i, w) for k, d in D.items() if k != target for i, w in d.items() if i not in D[target]]
        rng.shuffle(rights)
        for j, code in enumerate([x for x in codes.split()] + ['P'] * extra):
            right = rights[j % len(rights)]
            wr = rng.sample(others, 3)
            self.add(tid, code, q, right, [w[0] for w in wr], c, None, [f'{i}: {w}.' for i, w in wr] + [f'{right}: {D[target][right]}. This is the answer.'])

    def ask(self, tid, q, D, c, codes=None, f=None, only=None, avoid={}):
        """one card per item of D = {item: (answer, 'reason > reason')}; @ in q is the item; codes = {item: sessions}; avoid = {item: answers that are also partly true for it}."""
        rng = random.Random(self.name + q); answers = list(dict.fromkeys(a for a, _ in D.values()))
        for item, (a, why) in D.items():
            if only and item not in only: continue
            wr = rng.sample([x for x in answers if x != a and x not in avoid.get(item, ())], 3); st = [w.strip() for w in why.split(' > ')]
            if len(st) == 1:                   # a short solution also says where the other options belong
                st.append('Why not the others: ' + '; '.join(f'{w} goes with {next(i for i, v in D.items() if v[0] == w).strip()}' for w in wr) + '.')
            self.add(tid, (codes or {}).get(item, 'P'), q.replace('@', item), a, wr, c, f, st)

    def bank(self, chapter, mapping):
        """re-use the checked MHT-CET bank questions; mapping: bank topic -> (topic id, concept or @key)"""
        for it in _BANK:
            if it['c'] != chapter or it['cl'] != 12: continue
            tid, c = mapping.get(it['t'], mapping.get('*'))
            if tid is None: continue
            o = list(it['o']); right = o.pop(it['a']); steps, trap = list(it['sol']), ''
            if 'to obtain LCD screen' in it['q']:       # board textbook, table of polymers: LCD screens -> Perspex
                o[o.index('Perspex')] = right; right = 'Perspex'
                steps = ['Perspex (acrylic glass) is made from methyl methacrylate. The textbook lists its uses as lenses, paint, LCD screens and shatter-resistant glass.', 'Polycarbonate: helmets and electrical and telecom hardware. Buna-N: oil seals. Polyacrylamide: gel used in electrophoresis.']
                trap = 'Some websites print polycarbonate as the answer. The board textbook gives Perspex for LCD screens.'
            if 'formation of aldol' in it['q']:
                trap = 'The textbook calls the whole reaction aldol condensation. In its first step two molecules only add together; water is lost later, on heating.'
            self.topic(tid)['qs'].append((it['src'] or 'Practice (CET pattern)', it['q'], right, o,
                                          {'concept': txt(self._c(c)), 'formula': '', 'steps': steps, 'trap': txt(trap)}))

    def write(self):
        rng, total = random.Random(self.name), 0
        for t in self.T:
            cards, seen = [], {}
            for tag, q, right, wrong, sol in t['qs']:
                tags = tag.split(' | ')
                tags = [g for g in tags if not any(d[0] in g and q.startswith(d[1]) and (len(d) < 3 or d[2] in right) for d in TWICE)]
                for g in tags:                 # a question asked in several sessions gets a card for each session
                    key = (q, strip(right), tuple(sorted(strip(w) for w in wrong)) if g.startswith('Practice') else g)
                    if key in seen: continue
                    if g.startswith('Practice') and any(k[:2] == key[:2] for k in seen): continue
                    seen[key] = 1
                    cards.append((g, q, right, wrong, sol))
            # the same question with new options is still a repeat, unless its stem is a general one
            same = {}; same_q = lambda q, r: (q, strip(r)) if re.search(r'statement|true|false|correct|order|following\?$', q, re.I) else q
            for g, q, right, wrong, sol in cards:
                if not g.startswith('Practice'): same.setdefault(same_q(q, right), []).append(g)
            def key(x):
                m = re.match(r'MHT-CET (\d{4})', x[0]); return -int(m.group(1)) if m else 0
            cards.sort(key=key)
            out = []
            for g, q, right, wrong, sol in cards:
                opts = [right] + list(wrong); assert len(set(opts)) == 4, q
                order = list(range(4)); rng.shuffle(order); sh = [opts[i] for i in order]
                rep = [x for x in same.get(same_q(q, right), []) if x != g]
                out.append({'tag': ' | '.join([g] + rep), 'q': q, 'o': sh, 'a': sh.index(right), 'exp': unfold(sol)})
            t['qs'] = out; total += len(out)
            assert out and t['formulas'] and t['notes'], t['id']
        path = os.path.join(HERE, '..', 'practice', self.name + '.json')
        dated = sum(not q['tag'].startswith('Practice') for t in self.T for q in t['qs'])
        json.dump({'chapter': self.title, 'math': True, 'total': total, 'pyqs': dated, 'topics': self.T}, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{self.title}: {total} questions ({dated} dated PYQs), {len(self.T)} topics')
