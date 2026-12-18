"""Helpers for the HSC Class 11 Chemistry chapter sources.

q(codes, question, correct, [3 wrong], [steps])  -> question tuple for _common.topic()
codes: space-separated MHT-CET sessions, e.g. "260519E 240510M"  (yy mm dd + M/E shift), or "P" for a practice question.
When one question was asked in several shifts, every session is listed: the newest is shown on the card,
the rest appear under "Also asked in". Tags are joined with " | " (build.py splits them).
"""
from _common import topic, write  # noqa: F401  (re-exported for chapter files)

MON = {'01': 'Jan', '02': 'Feb', '03': 'Mar', '04': 'Apr', '05': 'May', '06': 'Jun',
       '07': 'Jul', '08': 'Aug', '09': 'Sep', '10': 'Oct', '11': 'Nov', '12': 'Dec'}


def S(codes):
    """yymmddM/E for a dated shift; Y2011 for an older paper whose date is not known; P for practice."""
    cs = codes.split()
    dated = {c for c in cs if c != 'P' and not c.startswith('Y')}
    undated = {c for c in cs if c.startswith('Y')}
    for c in dated:
        assert len(c) == 7 and c[:6].isdigit() and c[6] in 'ME' and c[2:4] in MON, c
    for c in undated:
        assert len(c) == 5 and c[1:].isdigit(), c
    keyed = [(c[:6], f'MHT-CET 20{c[:2]} · {c[4:6]} {MON[c[2:4]]} ({c[6]})') for c in dated]
    keyed += [(c[3:5] + '0000', f'MHT-CET {c[1:]}') for c in undated]
    out = [t for _, t in sorted(keyed, reverse=True)]
    if not out:
        out = ['Practice (CET pattern)']
    return ' | '.join(out)


def q(codes, question, right, wrong, steps):
    if isinstance(steps, str):
        steps = [steps]
    return (S(codes), question, right, list(wrong), steps)
