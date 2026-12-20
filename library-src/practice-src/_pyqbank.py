"""Pull the verified, dated MHT-CET Maths PYQs from mhtcet-src/bank_src/mathematics_pyq.py into a chapter source.

add_bank(T, chapter, mapping)  – put every Std XII bank PYQ of `chapter` into the topic whose id is mapping[bank_topic]
order(T)                       – inside each topic: dated PYQs first (newest year first), then practice cards
The bank answers are already re-checked with SymPy (verify_maths_pyq.py), so nothing is retyped here.
"""
import os, re, sys

_B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mhtcet-src', 'bank_src')


def _items():
    if _B not in sys.path:
        sys.path.insert(0, _B)
    import _bank, mathematics_pyq  # noqa: F401  (importing fills _bank.ITEMS)
    return _bank.ITEMS


def add_bank(T, chapter, mapping, cl=12):
    """chapter may be one bank chapter name or a list of them; a bank topic mapped to None is skipped."""
    chapters = [chapter] if isinstance(chapter, str) else list(chapter)
    n = 0
    for it in _items():
        if it['c'] not in chapters or it['cl'] != cl or not it['src'].startswith('MHT-CET'):
            continue
        tid = mapping[it['t']]
        if tid is None:
            continue
        topic = next(t for t in T if t['id'] == tid)
        steps = list(it['sol']) + [r'<b>Answer:</b> ' + it['right']]
        topic['qs'].append((it['src'], it['q'], it['right'], it['opts'][1:], steps))
        n += 1
    return n


def _key(q):
    m = re.search(r'MHT-CET (\d{4})', q[0])
    return (0, -int(m.group(1))) if m else (1, 0)


def order(T):
    for t in T:
        t['qs'].sort(key=_key)   # stable: keeps the written order inside each group
