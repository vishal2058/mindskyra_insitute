#!/usr/bin/env python3
"""HSC Class 12 Maths Part 2 Ch 8 – Binomial Distribution (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part2.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

topic(T, "binomial-prob", "Bernoulli Trials & Binomial Probabilities",
r"""<ul><li><b>Bernoulli trials:</b> fixed number $n$ of independent trials, each with only success/failure and the same $p$ ($q=1-p$).</li>
<li>$X\sim B(n,p)$: $\ P(X=r)={}^nC_r\,p^rq^{n-r}$, $r=0,1,\dots,n$.</li>
<li>$P(X\ge1)=1-q^n$ (“at least one”).</li>
<li>Ratio trick: $\dfrac{P(X=r+1)}{P(X=r)}=\dfrac{n-r}{r+1}\cdot\dfrac pq$.</li></ul>""",
[["Binomial p.m.f.", r"P(X=r)={}^nC_r\,p^rq^{n-r}"], ["At least one", r"P(X\ge1)=1-q^n"], ["Ratio", r"\dfrac{P(r+1)}{P(r)}=\dfrac{n-r}{r+1}\cdot\dfrac pq"]],
[
 (P, r"A fair coin is tossed 6 times. The probability of exactly 4 heads is",
  r"$\dfrac{15}{64}$", [r"$\dfrac{5}{16}$", r"$\dfrac{1}{4}$", r"$\dfrac{3}{32}$"],
  [r"${}^6C_4\left(\dfrac12\right)^6=\dfrac{15}{64}$.",
   r"<b>Answer:</b> $\dfrac{15}{64}$."]),
 (P, r"A die is thrown 4 times. The probability of getting at least one six is",
  r"$1-\left(\dfrac56\right)^4$", [r"$\left(\dfrac16\right)^4$", r"$\dfrac46$", r"$\left(\dfrac56\right)^4$"],
  [r"$P(X\ge1)=1-P(X=0)=1-q^4$ with $q=\dfrac56$.",
   r"<b>Answer:</b> $1-\left(\dfrac56\right)^4$."]),
 (P, r"If 10% of bulbs are defective, the probability that a sample of 5 has no defective bulb is",
  r"$(0.9)^5$", [r"$(0.1)^5$", r"$1-(0.9)^5$", r"$5(0.1)(0.9)^4$"],
  [r"$p=0.1$, $q=0.9$, $P(X=0)=q^5$.",
   r"<b>Answer:</b> $(0.9)^5$."]),
], tip="‘At least one’ ⇒ 1 − P(none). It’s the fastest route every time.")

topic(T, "mean-variance", "Mean & Variance of a Binomial Distribution",
r"""<ul><li>Mean $=np$, Variance $=npq$, S.D. $=\sqrt{npq}$.</li>
<li>Variance is always less than the mean ($q<1$): $\dfrac{\text{Var}}{\text{Mean}}=q$.</li>
<li>Given mean and variance: $q=\dfrac{\text{Var}}{\text{Mean}}$, then $p=1-q$, $n=\dfrac{\text{Mean}}{p}$.</li></ul>""",
[["Mean", r"\mu=np"], ["Variance", r"\sigma^2=npq"], ["q from mean & variance", r"q=\dfrac{\sigma^2}{\mu}"]],
[
 (P, r"For a binomial distribution with mean 4 and variance 3, $n=$",
  "16", ["12", "8", "4"],
  [r"$q=\dfrac34$, $p=\dfrac14$, $n=\dfrac{4}{1/4}$.",
   "<b>Answer:</b> 16."]),
 (P, r"For $X\sim B\left(10,\dfrac25\right)$, the variance is",
  r"$\dfrac{12}{5}$", ["4", r"$\dfrac{6}{5}$", r"$\dfrac{8}{5}$"],
  [r"$npq=10\cdot\dfrac25\cdot\dfrac35=\dfrac{60}{25}$.",
   r"<b>Answer:</b> $\dfrac{12}{5}$."]),
 (P, r"A binomial distribution has mean 5 and variance 6. This is",
  "impossible", [r"$n=25,\ p=\dfrac15$", r"$n=30,\ p=\dfrac16$", r"$n=10,\ p=\dfrac12$"],
  [r"$q=\dfrac{6}{5}>1$, which cannot happen.",
   "<b>Answer:</b> impossible (variance must be less than the mean)."]),
], tip="q = variance ÷ mean. If that comes out ≥ 1, the data is impossible — a favourite CET trap.")

add_bank(T, 'Binomial Distribution', {'Mean and variance': 'mean-variance', 'Binomial probabilities': 'binomial-prob'})
order(T)
write(T, "hsc-12-maths-2-ch8-binomial-distribution", "Binomial Distribution")
