#!/usr/bin/env python3
"""HSC Class 12 Maths Part 2 Ch 7 – Probability Distributions (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part2.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

topic(T, "pmf", "Random Variables & Probability Mass Function",
r"""<ul><li>A <b>random variable</b> $X$ assigns a number to every outcome. Discrete: countable values.</li>
<li><b>p.m.f.</b> $p_i=P(X=x_i)$ with $p_i\ge0$ and $\sum p_i=1$ — use this to find an unknown $k$.</li>
<li><b>c.d.f.</b> $F(x)=P(X\le x)$.</li></ul>""",
[["p.m.f. conditions", r"p_i\ge0,\quad\sum p_i=1"], ["c.d.f.", r"F(x)=P(X\le x)"]],
[
 (P, r"$X$ takes the values $0,1,2,3$ with probabilities $k,\ 2k,\ 3k,\ 4k$. Then $k=$",
  r"$\dfrac{1}{10}$", [r"$\dfrac{1}{4}$", r"$\dfrac{1}{6}$", r"$\dfrac{1}{8}$"],
  [r"$k+2k+3k+4k=1\Rightarrow10k=1$.",
   r"<b>Answer:</b> $\dfrac{1}{10}$."]),
 (P, r"$X$ takes the values $0,1,2,3$ with probabilities $0.1,\ 0.2,\ 0.3,\ 0.4$. Then $P(X\ge2)=$",
  r"$\dfrac{7}{10}$", [r"$\dfrac{3}{10}$", r"$\dfrac{4}{10}$", r"$\dfrac{9}{10}$"],
  [r"$P(X=2)+P(X=3)=\dfrac{3}{10}+\dfrac{4}{10}$.",
   r"<b>Answer:</b> $\dfrac{7}{10}$."]),
 (P, r"Two fair coins are tossed and $X$ = number of heads. Then $P(X=1)=$",
  r"$\dfrac12$", [r"$\dfrac14$", r"$\dfrac34$", r"$\dfrac13$"],
  [r"Outcomes HT, TH out of 4.",
   r"<b>Answer:</b> $\dfrac12$."]),
], tip="An unknown k in a p.m.f. table is always found from Σp = 1 (and check every p ≥ 0).")

topic(T, "mean-variance", "Expectation (Mean) & Variance",
r"""<ul><li>$E(X)=\mu=\sum x_ip_i$.</li>
<li>$\operatorname{Var}(X)=\sum x_i^2p_i-\mu^2=E(X^2)-[E(X)]^2$; $\ \sigma=\sqrt{\operatorname{Var}(X)}$.</li>
<li>$E(aX+b)=aE(X)+b$, $\ \operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$.</li></ul>""",
[["Mean", r"E(X)=\sum x_ip_i"], ["Variance", r"\operatorname{Var}(X)=\sum x_i^2p_i-\mu^2"], ["Linear change", r"\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)"]],
[
 (P, r"A fair die is thrown and $X$ is the number shown. $E(X)=$",
  r"$\dfrac72$", [r"$3$", r"$\dfrac{35}{12}$", r"$4$"],
  [r"$\dfrac{1+2+3+4+5+6}{6}=\dfrac{21}{6}$.",
   r"<b>Answer:</b> $\dfrac72$."]),
 (P, r"For the number $X$ on a fair die, $\operatorname{Var}(X)=$",
  r"$\dfrac{35}{12}$", [r"$\dfrac{91}{6}$", r"$\dfrac72$", r"$\dfrac{49}{4}$"],
  [r"$E(X^2)=\dfrac{1+4+9+16+25+36}{6}=\dfrac{91}{6}$.",
   r"$\operatorname{Var}=\dfrac{91}{6}-\dfrac{49}{4}=\dfrac{182-147}{12}$.",
   r"<b>Answer:</b> $\dfrac{35}{12}$."]),
 (P, r"If $\operatorname{Var}(X)=4$, then $\operatorname{Var}(3X+5)=$",
  "36", ["12", "17", "41"],
  [r"$\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)=9\times4$.",
   "<b>Answer:</b> 36."]),
], tip="Variance = E(X²) − [E(X)]². Adding a constant never changes the variance.")

topic(T, "continuous", "Continuous Random Variables (p.d.f.)",
r"""<ul><li>p.d.f. $f(x)\ge0$ with $\displaystyle\int_{-\infty}^{\infty}f(x)\,dx=1$.</li>
<li>$P(a<X<b)=\displaystyle\int_a^bf(x)\,dx$; $\ P(X=a)=0$.</li>
<li>c.d.f. $F(x)=\displaystyle\int_{-\infty}^{x}f(t)\,dt$ and $f(x)=F'(x)$.</li></ul>""",
[["Total probability", r"\int_{-\infty}^{\infty}f(x)dx=1"], ["Probability", r"P(a<X<b)=\int_a^bf(x)dx"], ["c.d.f.", r"F(x)=\int_{-\infty}^xf(t)dt"]],
[
 (P, r"If $f(x)=kx^2$ for $0<x<3$ (and $0$ otherwise) is a p.d.f., then $k=$",
  r"$\dfrac19$", [r"$\dfrac13$", r"$\dfrac{1}{27}$", r"$9$"],
  [r"$\int_0^3kx^2dx=9k=1$.",
   r"<b>Answer:</b> $\dfrac19$."]),
 (P, r"For the p.d.f. $f(x)=\dfrac{x^2}{9}$, $0<x<3$, $P(X<1)=$",
  r"$\dfrac{1}{27}$", [r"$\dfrac19$", r"$\dfrac13$", r"$\dfrac{2}{27}$"],
  [r"$\int_0^1\dfrac{x^2}{9}dx=\dfrac{1}{27}$.",
   r"<b>Answer:</b> $\dfrac{1}{27}$."]),
], tip="For a p.d.f., the area under f over its whole range is 1 — that finds k.")

add_bank(T, 'Probability Distributions', {'Probability mass function': 'pmf', 'Variance of a random variable': 'mean-variance', 'Expected value': 'mean-variance',
                                           'Mean and standard deviation': 'mean-variance', 'Mean and variance': 'mean-variance'})
order(T)
write(T, "hsc-12-maths-2-ch7-probability-distributions", "Probability Distributions")
