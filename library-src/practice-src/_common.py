"""Shared helpers for chapter source scripts.

topic(T, id, title, notes, formulas, qs, tip)  – add a topic
write(T, name, chapter)                        – shuffle options (fixed seed) and write practice/<name>.json
Question tuple: (source_tag, question, correct, [3 wrong], [explanation steps]); math in $...$ (LaTeX).
"""
import json, os, random
from collections import Counter

def topic(T, id_, title, notes, formulas, qs, tip=None):
    T.append({"id": id_, "title": title, "notes": notes, "formulas": formulas, "tip": tip, "qs": qs})

def write(T, name, chapter):
    rng = random.Random(name)   # per-chapter seed, so answer patterns differ between chapters
    total = 0
    for t in T:
        out = []
        for tag, q, right, wrong, steps in t["qs"]:
            opts = [right] + list(wrong)
            assert len(opts) == 4 and len(set(opts)) == 4, q
            order = list(range(4)); rng.shuffle(order)
            sh = [opts[i] for i in order]
            out.append({"tag": tag, "q": q, "o": sh, "a": sh.index(right), "exp": steps})
        t["qs"] = out; total += len(out)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'practice', name + '.json')
    json.dump({"chapter": chapter, "math": True, "total": total, "topics": T}, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{chapter}: {total} questions, {len(T)} topics; answer positions {dict(sorted(Counter(q['a'] for t in T for q in t['qs']).items()))}")
