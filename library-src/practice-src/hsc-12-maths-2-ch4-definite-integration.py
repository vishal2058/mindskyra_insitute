#!/usr/bin/env python3
"""HSC Class 12 Maths Part 2 Ch 4 – Definite Integration (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part2.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

topic(T, "fundamental", "Fundamental Theorem & Evaluation",
r"""<ul><li>If $F'(x)=f(x)$, then $\displaystyle\int_a^bf(x)\,dx=F(b)-F(a)$ (no $+c$).</li>
<li>With substitution, <b>change the limits</b> too.</li>
<li>Definite integral as a limit of a sum: $\displaystyle\int_a^bf(x)dx=\lim_{n\to\infty}h\sum_{r=1}^{n}f(a+rh)$, $h=\dfrac{b-a}{n}$.</li>
<li>$\dfrac{d}{dx}\displaystyle\int_{a}^{g(x)}f(t)\,dt=f(g(x))\,g'(x)$ (Leibniz rule).</li></ul>""",
[["Fundamental theorem", r"\int_a^bf(x)dx=F(b)-F(a)"], ["Limit of a sum", r"\lim_{n\to\infty}h\sum_{r=1}^{n}f(a+rh),\ h=\dfrac{b-a}{n}"], ["Leibniz rule", r"\dfrac{d}{dx}\int_a^{g(x)}f(t)dt=f(g(x))g'(x)"]],
[
 (P, r"$\displaystyle\int_0^{\pi/4}\sec^2x\,dx=$",
  "1", ["0", r"$\sqrt2$", r"$\dfrac{\pi}{4}$"],
  [r"$[\tan x]_0^{\pi/4}=1-0$.",
   "<b>Answer:</b> 1."]),
 (P, r"$\displaystyle\int_0^{1}\dfrac{dx}{1+x^2}=$",
  r"$\dfrac{\pi}{4}$", [r"$\dfrac{\pi}{2}$", r"$\log2$", r"$1$"],
  [r"$[\tan^{-1}x]_0^1=\dfrac\pi4$.",
   r"<b>Answer:</b> $\dfrac{\pi}{4}$."]),
 (P, r"$\displaystyle\int_1^{e}\dfrac{\log x}{x}\,dx=$",
  r"$\dfrac12$", ["1", r"$e$", r"$\dfrac{e}{2}$"],
  [r"Put $t=\log x$: limits become $0$ to $1$, $\int_0^1t\,dt=\dfrac12$.",
   r"<b>Answer:</b> $\dfrac12$."]),
 (P, r"If $F(x)=\displaystyle\int_0^{x^2}\sqrt{1+t}\,dt$, then $F'(1)=$",
  r"$2\sqrt2$", [r"$\sqrt2$", r"$2$", r"$\dfrac{\sqrt2}{2}$"],
  [r"Leibniz: $F'(x)=\sqrt{1+x^2}\cdot2x$.",
   r"At $x=1$: $2\sqrt2$.",
   r"<b>Answer:</b> $2\sqrt2$."]),
 (P, r"$\displaystyle\lim_{n\to\infty}\dfrac1n\left[\dfrac{1}{1+\frac1n}+\dfrac{1}{1+\frac2n}+\cdots+\dfrac{1}{1+\frac nn}\right]=$",
  r"$\log2$", ["1", r"$\dfrac12$", r"$\log3$"],
  [r"This is $\displaystyle\int_0^1\dfrac{dx}{1+x}$ written as a limit of a sum.",
   r"$=[\log(1+x)]_0^1=\log2$.",
   r"<b>Answer:</b> $\log2$."]),
], tip="Changed the variable? Change the limits too — then you never need to go back to x.")

topic(T, "properties", "Properties of Definite Integrals",
r"""<ul><li>$\displaystyle\int_a^bf(x)dx=\int_a^bf(a+b-x)dx$ (the ‘King’s rule’); in particular $\displaystyle\int_0^af(x)dx=\int_0^af(a-x)dx$.</li>
<li>$\displaystyle\int_{-a}^{a}f(x)dx=2\int_0^af(x)dx$ if $f$ is even, $=0$ if $f$ is odd.</li>
<li>$\displaystyle\int_0^{2a}f(x)dx=2\int_0^af(x)dx$ if $f(2a-x)=f(x)$, and $0$ if $f(2a-x)=-f(x)$.</li>
<li>Classic: $\displaystyle\int_0^{\pi/2}\dfrac{\sin^nx}{\sin^nx+\cos^nx}dx=\dfrac\pi4$; $\displaystyle\int_0^{\pi/2}\log\sin x\,dx=-\dfrac\pi2\log2$.</li>
<li>For King’s rule questions: $I=\dfrac{b-a}{2}$ when $f(x)+f(a+b-x)=1$.</li></ul>""",
[["King's rule", r"\int_a^bf(x)dx=\int_a^bf(a+b-x)dx"], ["Even / odd", r"\int_{-a}^{a}f=2\int_0^af\ \text{(even)},\quad 0\ \text{(odd)}"], ["Classic", r"\int_0^{\pi/2}\dfrac{\sin^nx}{\sin^nx+\cos^nx}dx=\dfrac{\pi}{4}"], ["log sin", r"\int_0^{\pi/2}\log\sin x\,dx=-\dfrac{\pi}{2}\log2"]],
[
 (P, r"$\displaystyle\int_{-1}^{1}x^3\cos x\,dx=$",
  "0", ["1", "2", r"$2\sin1$"],
  [r"$x^3\cos x$ is odd ($x^3$ odd × $\cos x$ even).",
   "<b>Answer:</b> 0."]),
 (P, r"$\displaystyle\int_2^{5}\dfrac{\sqrt x}{\sqrt x+\sqrt{7-x}}\,dx=$",
  r"$\dfrac32$", ["3", r"$\dfrac72$", r"$\dfrac52$"],
  [r"King’s rule with $a+b=7$: adding $I$ to its reflected form gives $2I=\int_2^5 1\,dx=3$.",
   r"<b>Answer:</b> $\dfrac32$."]),
 (P, r"$\displaystyle\int_0^{\pi}\dfrac{x\sin x}{1+\cos^2x}\,dx=$",
  r"$\dfrac{\pi^2}{4}$", [r"$\dfrac{\pi^2}{2}$", r"$\dfrac{\pi}{4}$", r"$\pi^2$"],
  [r"King’s rule: $I=\int_0^\pi\dfrac{(\pi-x)\sin x}{1+\cos^2x}dx$, so $2I=\pi\int_0^\pi\dfrac{\sin x}{1+\cos^2x}dx$.",
   r"Put $t=\cos x$: $\int_{-1}^{1}\dfrac{dt}{1+t^2}=\dfrac\pi2$. So $2I=\dfrac{\pi^2}{2}$.",
   r"<b>Answer:</b> $\dfrac{\pi^2}{4}$."]),
 (P, r"$\displaystyle\int_{-\pi/2}^{\pi/2}\cos x\,dx=$",
  "2", ["0", "1", r"$\pi$"],
  [r"$\cos x$ is even: $2\int_0^{\pi/2}\cos x\,dx=2[\sin x]_0^{\pi/2}$.",
   "<b>Answer:</b> 2."]),
], tip="Limits symmetric about 0? Check odd/even first. Expression with x and (a+b−x) mirror images? Use King’s rule and add.")

topic(T, "modulus-gif", "Integrals with Modulus & Greatest Integer Function",
r"""<ul><li>$|f(x)|$: find where $f(x)=0$, split the interval there and remove the modulus with the right sign on each part.</li>
<li>$[x]$ is constant on each $[n,n+1)$: split at the integers.</li>
<li>$\displaystyle\int_0^n[x]\,dx=\dfrac{n(n-1)}{2}$ for a natural number $n$.</li></ul>""",
[["Split at zeros", r"\int_a^b|f|=\int_a^c f-\int_c^b f\ \ (f\text{ changes sign at } c)"], ["GIF", r"\int_0^n[x]\,dx=\dfrac{n(n-1)}{2}"]],
[
 (P, r"$\displaystyle\int_{-2}^{2}|x|\,dx=$",
  "4", ["0", "2", "8"],
  [r"$|x|$ is even: $2\int_0^2x\,dx=2\cdot2$.",
   "<b>Answer:</b> 4."]),
 (P, r"$\displaystyle\int_0^{3}[x]\,dx$, where $[x]$ is the greatest integer function, is",
  "3", ["6", "2", r"$\dfrac92$"],
  [r"$\int_0^1 0+\int_1^2 1+\int_2^3 2=0+1+2$.",
   "<b>Answer:</b> 3."]),
 (P, r"$\displaystyle\int_0^{2}|x-1|\,dx=$",
  "1", ["0", "2", r"$\dfrac12$"],
  [r"Split at $x=1$: $\int_0^1(1-x)dx+\int_1^2(x-1)dx=\dfrac12+\dfrac12$.",
   "<b>Answer:</b> 1."]),
], tip="Modulus or [x]? Split the interval first — never integrate across a sign change or a jump.")

add_bank(T, 'Definite Integration', {'Integrals with modulus': 'modulus-gif', 'Properties of definite integrals': 'properties', 'Integration by parts': 'fundamental',
                                      'Greatest integer function': 'modulus-gif'})
order(T)
write(T, "hsc-12-maths-2-ch4-definite-integration", "Definite Integration")
