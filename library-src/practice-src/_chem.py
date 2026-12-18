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
    cs = codes.split()
    real = sorted({c for c in cs if c != 'P'}, reverse=True)
    for c in real:
        assert len(c) == 7 and c[:6].isdigit() and c[6] in 'ME' and c[2:4] in MON, c
    out = [f'MHT-CET 20{c[:2]} · {c[4:6]} {MON[c[2:4]]} ({c[6]})' for c in real]
    if not out:
        out = ['Practice (CET pattern)']
    return ' | '.join(out)


def q(codes, question, right, wrong, steps):
    if isinstance(steps, str):
        steps = [steps]
    return (S(codes), question, right, list(wrong), steps)
