#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 4 – Methods of Induction and Binomial Theorem. Run this file to rebuild its JSON.
Not a named MHT-CET Std XI chapter; year-tagged cards are real MHT-CET questions, the rest are CET-pattern practice."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "induction", "Principle of Mathematical Induction",
r"""<h4>Two steps prove a statement $P(n)$ for every natural number $n$</h4>
<ol><li><b>Base step:</b> show $P(1)$ is true.</li>
<li><b>Inductive step:</b> assume $P(k)$ is true and use it to show $P(k+1)$ is true.</li></ol>
<p>Like dominoes: the first one falls, and each one knocks over the next — so all fall.</p>
<p>In MCQs you can often just test $n=1,2,3$ to find which option works.</p>""",
[["Base step", r"P(1)\ \text{true}"], ["Inductive step", r"P(k)\Rightarrow P(k+1)"]],
[
 (P, r"For every natural number $n$, $\ 7^n-1$ is divisible by",
  r"$6$", [r"$7$", r"$8$", r"$5$"],
  [r"Test $n=1$: $7-1=6$. Test $n=2$: $49-1=48=6\times8$.",
   r"Induction: if $7^k-1=6m$, then $7^{k+1}-1=7\cdot7^k-1=7(6m+1)-1=42m+6$.",
   r"$42m+6=6(7m+1)$ — divisible by 6.",
   r"<b>Answer:</b> $6$."]),
 (P, r"$1+3+5+\cdots+(2n-1)=$",
  r"$n^2$", [r"$n(n+1)$", r"$2n^2-1$", r"$\dfrac{n(n+1)}{2}$"],
  [r"Test $n=1$: left $=1$. Test $n=2$: $1+3=4$. Test $n=3$: $1+3+5=9$.",
   r"These are $1,4,9$ — perfect squares.",
   r"Inductive step: $k^2+(2k+1)=(k+1)^2$ ✔.",
   r"<b>Answer:</b> $n^2$."]),
 (P, r"For all $n\in\mathbb N$, $\ 2^{3n}-1$ is divisible by",
  r"$7$", [r"$9$", r"$5$", r"$6$"],
  [r"$2^{3n}=8^n$, so the expression is $8^n-1$.",
   r"$8^n-1^n$ is divisible by $8-1$ (as $a^n-b^n$ is divisible by $a-b$).",
   r"Check $n=1$: $8-1=7$ ✔.",
   r"<b>Answer:</b> $7$."]),
], tip=r"MCQ shortcut: put $n=1$ and $n=2$ into each option — usually only one survives.")

topic(T, "expansion", "Binomial Expansion and General Term",
r"""<h4>Binomial theorem (positive integer $n$)</h4>
<p>$(a+b)^n=\sum_{r=0}^{n}{}^nC_r\,a^{n-r}b^r$ — it has $n+1$ terms.</p>
<p><b>General term:</b> $T_{r+1}={}^nC_r\,a^{n-r}b^r$ (note: the $(r+1)$-th term has $b^r$).</p>
<ul><li><b>Middle term:</b> $n$ even → $T_{\frac n2+1}$; $n$ odd → two middle terms $T_{\frac{n+1}{2}}$ and $T_{\frac{n+3}{2}}$.</li>
<li><b>Term independent of $x$:</b> make the power of $x$ in $T_{r+1}$ equal to 0 and solve for $r$.</li></ul>""",
[["Binomial theorem", r"(a+b)^n=\sum_{r=0}^{n}{}^nC_r\,a^{n-r}b^r"], ["General term", r"T_{r+1}={}^nC_r\,a^{n-r}b^r"], ["Middle term (n even)", r"T_{\frac n2+1}"]],
[
 (P, r"The coefficient of $x^3$ in $(1+2x)^6$ is",
  r"$160$", [r"$20$", r"$120$", r"$240$"],
  [r"$T_{r+1}={}^6C_r(2x)^r$. For $x^3$ we need $r=3$.",
   r"$T_4={}^6C_3\cdot2^3x^3$.",
   r"$=20\times8\,x^3=160x^3$.",
   r"<b>Answer:</b> $160$."]),
 (P, r"The term independent of $x$ in $\left(x^2+\dfrac1x\right)^9$ is",
  r"$84$", [r"$36$", r"$126$", r"$9$"],
  [r"$T_{r+1}={}^9C_r(x^2)^{9-r}\left(\dfrac1x\right)^r={}^9C_r\,x^{18-3r}$.",
   r"Independent of $x$: $18-3r=0\Rightarrow r=6$.",
   r"$T_7={}^9C_6={}^9C_3=84$.",
   r"<b>Answer:</b> $84$."]),
 (P, r"The middle term in the expansion of $\left(x-\dfrac1x\right)^{10}$ is",
  r"$-252$", [r"$252$", r"$-210$", r"$210$"],
  [r"$n=10$ is even, so the middle term is $T_{6}$ (here $r=5$).",
   r"$T_6={}^{10}C_5\,x^{5}\left(-\dfrac1x\right)^5$.",
   r"$=252\times(-1)^5=-252$.",
   r"<b>Answer:</b> $-252$."]),
 (P, r"The number of terms in the expansion of $(2x-3y)^{12}$ is",
  r"$13$", [r"$12$", r"$24$", r"$14$"],
  [r"$(a+b)^n$ has $n+1$ terms.",
   r"Here $n=12$.",
   r"$12+1=13$.",
   r"<b>Answer:</b> $13$."]),
], tip=r"Always write $T_{r+1}$ with the powers of $x$ collected as one exponent — then set it to what you need.")

topic(T, "coefficients", "Binomial Coefficients",
r"""<ul><li>Sum of all coefficients: put $x=1$ → $\ {}^nC_0+{}^nC_1+\cdots+{}^nC_n=2^n$.</li>
<li>${}^nC_0+{}^nC_2+\cdots={}^nC_1+{}^nC_3+\cdots=2^{n-1}$.</li>
<li>${}^nC_r+{}^nC_{r-1}={}^{n+1}C_r$ (Pascal).</li>
<li>Integrate $(1+x)^n$ from 0 to 1: ${}^nC_0+\dfrac{{}^nC_1}{2}+\dfrac{{}^nC_2}{3}+\cdots+\dfrac{{}^nC_n}{n+1}=\dfrac{2^{n+1}-1}{n+1}$.</li></ul>""",
[["Sum of coefficients", r"\sum_{r=0}^n{}^nC_r=2^n"], ["Even = odd", r"\sum{}^nC_{\text{even}}=\sum{}^nC_{\text{odd}}=2^{n-1}"], ["Weighted sum", r"\sum_{r=0}^{n}\dfrac{{}^nC_r}{r+1}=\dfrac{2^{n+1}-1}{n+1}"]],
[
 ("MHT-CET 2021 · 23 Sep (E)", r"If ${}^{11}C_4+{}^{11}C_5={}^{12}C_x$, then $x=$",
  r"$5$ or $7$", [r"$4$ or $8$", r"$5$ only", r"$6$"],
  [r"Pascal's rule: ${}^{11}C_5+{}^{11}C_4={}^{12}C_5$.",
   r"So ${}^{12}C_x={}^{12}C_5$.",
   r"Either $x=5$ or $x=12-5=7$.",
   r"<b>Answer:</b> $x=5$ or $7$."]),
 ("MHT-CET 2025 · 25 Apr (M)", r"${}^nC_0+\dfrac12\,{}^nC_1+\dfrac13\,{}^nC_2+\cdots+\dfrac{1}{n+1}\,{}^nC_n=$",
  r"$\dfrac{2^{n+1}-1}{n+1}$", [r"$\dfrac{2^n}{n+1}$", r"$\dfrac{2^{n+1}}{n+1}$", r"$\dfrac{2^n-1}{n}$"],
  [r"$\dfrac{1}{r+1}{}^nC_r=\dfrac{1}{n+1}{}^{n+1}C_{r+1}$.",
   r"Sum $=\dfrac{1}{n+1}\left({}^{n+1}C_1+{}^{n+1}C_2+\cdots+{}^{n+1}C_{n+1}\right)$.",
   r"The bracket is $2^{n+1}-{}^{n+1}C_0=2^{n+1}-1$.",
   r"<b>Answer:</b> $\dfrac{2^{n+1}-1}{n+1}$."]),
 (P, r"The sum of the coefficients in the expansion of $(3x-2)^{7}$ is",
  r"$1$", [r"$0$", r"$128$", r"$-1$"],
  [r"Sum of coefficients = value of the expression at $x=1$.",
   r"$(3\cdot1-2)^7=1^7$.",
   r"$=1$.",
   r"<b>Answer:</b> $1$."]),
], tip=r"Sum of coefficients? Just put $x=1$ (and $y=1$) in the expression.")

write(T, "hsc-11-maths-2-ch4-methods-of-induction-and-binomial-theorem", "Methods of Induction and Binomial Theorem")
