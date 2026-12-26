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

    def bank(self, chapter, mapping):
        """re-use the checked MHT-CET bank questions; mapping: bank topic -> (topic id, concept or @key)"""
        for it in _BANK:
            if it['c'] != chapter or it['cl'] != 12: continue
            tid, c = mapping.get(it['t'], mapping.get('*'))
            if tid is None: continue
            o = list(it['o']); right = o.pop(it['a'])
            self.topic(tid)['qs'].append((it['src'] or 'Practice (CET pattern)', it['q'], right, o,
                                          {'concept': txt(self._c(c)), 'formula': '', 'steps': list(it['sol']), 'trap': ''}))

    def write(self):
        rng, total, seen = random.Random(self.name), 0, {}
        for t in self.T:
            def key(q):
                m = re.match(r'MHT-CET (\d{4})', q[0]); return -int(m.group(1)) if m else 0
            t['qs'].sort(key=key)
            out = []
            for tag, q, right, wrong, sol in t['qs']:
                first = seen.get(q)         # same stem again: same answer -> one card listing both sessions; other options -> keep both
                if first and (tag.startswith('Practice') or strip(first['o'][first['a']]) == strip(right)):
                    if not tag.startswith('Practice') and tag not in first['tag']: first['tag'] += ' | ' + tag
                    continue
                opts = [right] + list(wrong); assert len(set(opts)) == 4, q
                order = list(range(4)); rng.shuffle(order); sh = [opts[i] for i in order]
                out.append({'tag': tag, 'q': q, 'o': sh, 'a': sh.index(right), 'exp': sol}); seen[q] = out[-1]
            t['qs'] = out; total += len(out)
            assert out and t['formulas'] and t['notes'], t['id']
        path = os.path.join(HERE, '..', 'practice', self.name + '.json')
        dated = sum(not q['tag'].startswith('Practice') for t in self.T for q in t['qs'])
        json.dump({'chapter': self.title, 'math': True, 'total': total, 'pyqs': dated, 'topics': self.T}, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'{self.title}: {total} questions ({dated} dated PYQs), {len(self.T)} topics')
