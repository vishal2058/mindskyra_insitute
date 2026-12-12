"""Helper for MindSkyra MHT-CET question banks.
Q(chapter, class, topic, question, correct, [3 wrong], [solution steps], src='')
write(name) shuffles options with a fixed seed and writes ../bank/<name>.json
"""
import json, os, random
from collections import Counter

ITEMS = []

def Q(c, cl, t, q, right, wrong, sol, src=''):
    opts = [right] + list(wrong)
    assert len(opts) == 4 and len(set(opts)) == 4, q
    ITEMS.append(dict(c=c, cl=cl, t=t, q=q, right=right, opts=opts, sol=sol, src=src))

def write(name):
    rng = random.Random('mindskyra-' + name)
    out = []
    pos = [i % 4 for i in range(len(ITEMS))]; rng.shuffle(pos)          # balanced A/B/C/D answer key
    for it, p in zip(ITEMS, pos):
        w = it['opts'][1:]; rng.shuffle(w); o = w[:p] + [it['right']] + w[p:]
        out.append({'src': it['src'], 'c': it['c'], 'cl': it['cl'], 't': it['t'], 'q': it['q'], 'o': o, 'a': o.index(it['right']), 'sol': it['sol']})
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bank', name + '.json')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{name}: {len(out)} questions; per chapter {dict(Counter((x["cl"], x["c"]) for x in out))}')
    print('answer positions', dict(sorted(Counter(x['a'] for x in out).items())))
