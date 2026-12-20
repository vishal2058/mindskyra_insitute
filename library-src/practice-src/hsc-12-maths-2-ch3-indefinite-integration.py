#!/usr/bin/env python3
"""HSC Class 12 Maths Part 2 Ch 3 – Indefinite Integration (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part2.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

topic(T, "standard", "Standard Integrals & Trigonometric Integrands",
r"""<ul><li>$\int x^n\,dx=\dfrac{x^{n+1}}{n+1}+c\ (n\ne-1)$, $\ \int\dfrac1x\,dx=\log|x|+c$, $\ \int e^x\,dx=e^x+c$, $\ \int a^x\,dx=\dfrac{a^x}{\log a}+c$.</li>
<li>$\int\sec^2x=\tan x$, $\int\operatorname{cosec}^2x=-\cot x$, $\int\tan x=\log|\sec x|$, $\int\sec x=\log|\sec x+\tan x|$, $\int\operatorname{cosec}x=\log|\operatorname{cosec}x-\cot x|$.</li>
<li>Use identities first: $\sin^2x=\dfrac{1-\cos2x}{2}$, $\cos^2x=\dfrac{1+\cos2x}{2}$, $\ 2\sin A\cos B=\sin(A+B)+\sin(A-B)$.</li>
<li>$\dfrac{1}{1\pm\cos x}$ or $\dfrac{1}{1\pm\sin x}$: multiply by the conjugate.</li></ul>""",
[["Power rule", r"\int x^n\,dx=\dfrac{x^{n+1}}{n+1}+c"], ["tan x", r"\int\tan x\,dx=\log|\sec x|+c"], ["sec x", r"\int\sec x\,dx=\log|\sec x+\tan x|+c"], ["sin²x", r"\int\sin^2x\,dx=\dfrac x2-\dfrac{\sin2x}{4}+c"]],
[
 (P, r"$\displaystyle\int\dfrac{\sin^2x}{1+\cos x}\,dx=$",
  r"$x-\sin x+c$", [r"$x+\sin x+c$", r"$\sin x-x+c$", r"$-\cos x+c$"],
  [r"$\sin^2x=(1-\cos x)(1+\cos x)$, so the integrand is $1-\cos x$.",
   r"<b>Answer:</b> $x-\sin x+c$."]),
 (P, r"$\displaystyle\int\dfrac{dx}{\sin^2x\cos^2x}=$",
  r"$\tan x-\cot x+c$", [r"$\tan x+\cot x+c$", r"$\cot x-\tan x+c$", r"$-\tan x-\cot x+c$"],
  [r"$1=\sin^2x+\cos^2x$, so $\dfrac{1}{\sin^2x\cos^2x}=\sec^2x+\operatorname{cosec}^2x$.",
   r"$\int=\tan x-\cot x+c$.",
   r"<b>Answer:</b> $\tan x-\cot x+c$."]),
 (P, r"$\displaystyle\int\dfrac{dx}{1+\sin x}=$",
  r"$\tan x-\sec x+c$", [r"$\tan x+\sec x+c$", r"$\sec x-\tan x+c$", r"$\log(1+\sin x)+c$"],
  [r"Multiply by $1-\sin x$: $\dfrac{1-\sin x}{\cos^2x}=\sec^2x-\sec x\tan x$.",
   r"<b>Answer:</b> $\tan x-\sec x+c$."]),
], tip="Before integrating trig functions, simplify with an identity — the CET answer is usually a two-term expression.")

topic(T, "substitution", "Integration by Substitution",
r"""<ul><li>If the integrand looks like $f(g(x))\,g'(x)$, put $t=g(x)$.</li>
<li>$\displaystyle\int\dfrac{f'(x)}{f(x)}dx=\log|f(x)|+c$; $\ \displaystyle\int\dfrac{f'(x)}{\sqrt{f(x)}}dx=2\sqrt{f(x)}+c$; $\ \displaystyle\int[f(x)]^nf'(x)\,dx=\dfrac{[f(x)]^{n+1}}{n+1}+c$.</li>
<li>$\displaystyle\int\dfrac{a\sin x+b\cos x}{c\sin x+d\cos x}dx$: write numerator $=A(\text{denominator})+B(\text{its derivative})$.</li></ul>""",
[["f′/f", r"\int\dfrac{f'(x)}{f(x)}dx=\log|f(x)|+c"], ["f′/√f", r"\int\dfrac{f'(x)}{\sqrt{f(x)}}dx=2\sqrt{f(x)}+c"], ["Power of f", r"\int[f(x)]^nf'(x)dx=\dfrac{[f(x)]^{n+1}}{n+1}+c"]],
[
 (P, r"$\displaystyle\int\dfrac{2x+3}{x^2+3x+5}\,dx=$",
  r"$\log|x^2+3x+5|+c$", [r"$\dfrac{1}{x^2+3x+5}+c$", r"$2\log|x^2+3x+5|+c$", r"$\tan^{-1}(2x+3)+c$"],
  [r"The numerator is the derivative of the denominator.",
   r"<b>Answer:</b> $\log|x^2+3x+5|+c$."]),
 (P, r"$\displaystyle\int\dfrac{(\log x)^2}{x}\,dx=$",
  r"$\dfrac{(\log x)^3}{3}+c$", [r"$\dfrac{(\log x)^2}{2}+c$", r"$2\log x+c$", r"$(\log x)^3+c$"],
  [r"Put $t=\log x$, $dt=\dfrac{dx}{x}$: $\int t^2\,dt=\dfrac{t^3}{3}$.",
   r"<b>Answer:</b> $\dfrac{(\log x)^3}{3}+c$."]),
 (P, r"$\displaystyle\int\dfrac{e^{\tan^{-1}x}}{1+x^2}\,dx=$",
  r"$e^{\tan^{-1}x}+c$", [r"$\tan^{-1}(e^x)+c$", r"$\dfrac{e^{\tan^{-1}x}}{1+x^2}+c$", r"$e^x\tan^{-1}x+c$"],
  [r"Put $t=\tan^{-1}x$, $dt=\dfrac{dx}{1+x^2}$: $\int e^t\,dt$.",
   r"<b>Answer:</b> $e^{\tan^{-1}x}+c$."]),
 (P, r"$\displaystyle\int\dfrac{\sin x}{\sin x+\cos x}\,dx=$",
  r"$\dfrac x2-\dfrac12\log|\sin x+\cos x|+c$", [r"$\dfrac x2+\dfrac12\log|\sin x+\cos x|+c$", r"$x-\log|\sin x+\cos x|+c$", r"$\log|\sin x+\cos x|+c$"],
  [r"$\sin x=\dfrac12(\sin x+\cos x)-\dfrac12(\cos x-\sin x)$, and $\cos x-\sin x$ is the derivative of the denominator.",
   r"$\int=\dfrac x2-\dfrac12\log|\sin x+\cos x|+c$.",
   r"<b>Answer:</b> $\dfrac x2-\dfrac12\log|\sin x+\cos x|+c$."]),
], tip="Spot the derivative of something sitting next to it — that something is your t.")

topic(T, "special-forms", "Special Standard Integrals",
r"""<ul><li>$\displaystyle\int\dfrac{dx}{x^2+a^2}=\dfrac1a\tan^{-1}\dfrac xa$, $\ \displaystyle\int\dfrac{dx}{x^2-a^2}=\dfrac{1}{2a}\log\left|\dfrac{x-a}{x+a}\right|$, $\ \displaystyle\int\dfrac{dx}{a^2-x^2}=\dfrac{1}{2a}\log\left|\dfrac{a+x}{a-x}\right|$.</li>
<li>$\displaystyle\int\dfrac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\dfrac xa$, $\ \displaystyle\int\dfrac{dx}{\sqrt{x^2\pm a^2}}=\log\left|x+\sqrt{x^2\pm a^2}\right|$.</li>
<li>$\displaystyle\int\sqrt{a^2-x^2}\,dx=\dfrac x2\sqrt{a^2-x^2}+\dfrac{a^2}{2}\sin^{-1}\dfrac xa$.</li>
<li>Quadratic in the denominator: complete the square first.</li></ul>""",
[["1/(x²+a²)", r"\dfrac1a\tan^{-1}\dfrac xa"], ["1/(x²−a²)", r"\dfrac{1}{2a}\log\left|\dfrac{x-a}{x+a}\right|"], ["1/√(a²−x²)", r"\sin^{-1}\dfrac xa"], ["1/√(x²±a²)", r"\log\left|x+\sqrt{x^2\pm a^2}\right|"], ["√(a²−x²)", r"\dfrac x2\sqrt{a^2-x^2}+\dfrac{a^2}{2}\sin^{-1}\dfrac xa"]],
[
 (P, r"$\displaystyle\int\dfrac{dx}{x^2+4x+13}=$",
  r"$\dfrac13\tan^{-1}\left(\dfrac{x+2}{3}\right)+c$", [r"$\tan^{-1}\left(\dfrac{x+2}{3}\right)+c$", r"$\dfrac13\tan^{-1}\left(\dfrac{x-2}{3}\right)+c$", r"$\dfrac12\tan^{-1}\left(\dfrac{x+2}{2}\right)+c$"],
  [r"$x^2+4x+13=(x+2)^2+3^2$.",
   r"<b>Answer:</b> $\dfrac13\tan^{-1}\left(\dfrac{x+2}{3}\right)+c$."]),
 (P, r"$\displaystyle\int\dfrac{dx}{\sqrt{9-4x^2}}=$",
  r"$\dfrac12\sin^{-1}\left(\dfrac{2x}{3}\right)+c$", [r"$\sin^{-1}\left(\dfrac{2x}{3}\right)+c$", r"$\dfrac13\sin^{-1}\left(\dfrac{2x}{3}\right)+c$", r"$\dfrac12\sin^{-1}\left(\dfrac{3x}{2}\right)+c$"],
  [r"Put $u=2x$: $\dfrac12\displaystyle\int\dfrac{du}{\sqrt{9-u^2}}=\dfrac12\sin^{-1}\dfrac u3$.",
   r"<b>Answer:</b> $\dfrac12\sin^{-1}\left(\dfrac{2x}{3}\right)+c$."]),
 (P, r"$\displaystyle\int\dfrac{dx}{x^2-9}=$",
  r"$\dfrac16\log\left|\dfrac{x-3}{x+3}\right|+c$", [r"$\dfrac13\log\left|\dfrac{x-3}{x+3}\right|+c$", r"$\dfrac16\log\left|\dfrac{x+3}{x-3}\right|+c$", r"$\dfrac13\tan^{-1}\dfrac x3+c$"],
  [r"Formula with $a=3$: $\dfrac{1}{2a}=\dfrac16$.",
   r"<b>Answer:</b> $\dfrac16\log\left|\dfrac{x-3}{x+3}\right|+c$."]),
], tip="Complete the square, match the form, read off a. Keep the 1/a or 1/2a factor!")

topic(T, "by-parts", "Integration by Parts & eˣ[f(x) + f′(x)]",
r"""<ul><li>$\displaystyle\int uv\,dx=u\int v\,dx-\int\left(u'\int v\,dx\right)dx$. Choose $u$ by <b>LIATE</b>: Log, Inverse trig, Algebraic, Trig, Exponential.</li>
<li>$\displaystyle\int e^x[f(x)+f'(x)]\,dx=e^xf(x)+c$ — spot $f$ and $f'$ together.</li>
<li>$\displaystyle\int\log x\,dx=x\log x-x+c$; $\ \displaystyle\int e^{ax}\sin bx\,dx=\dfrac{e^{ax}}{a^2+b^2}(a\sin bx-b\cos bx)+c$.</li></ul>""",
[["By parts", r"\int uv\,dx=u\int v\,dx-\int\left(u'\int v\,dx\right)dx"], ["eˣ rule", r"\int e^x[f(x)+f'(x)]dx=e^xf(x)+c"], ["log x", r"\int\log x\,dx=x\log x-x+c"]],
[
 (P, r"$\displaystyle\int xe^x\,dx=$",
  r"$e^x(x-1)+c$", [r"$e^x(x+1)+c$", r"$xe^x+c$", r"$\dfrac{x^2e^x}{2}+c$"],
  [r"$u=x$, $v=e^x$: $xe^x-\int e^x\,dx$.",
   r"<b>Answer:</b> $e^x(x-1)+c$."]),
 (P, r"$\displaystyle\int e^x\left(\dfrac1x-\dfrac{1}{x^2}\right)dx=$",
  r"$\dfrac{e^x}{x}+c$", [r"$-\dfrac{e^x}{x^2}+c$", r"$e^x\log x+c$", r"$\dfrac{e^x}{x^2}+c$"],
  [r"$f(x)=\dfrac1x$ has $f'(x)=-\dfrac1{x^2}$.",
   r"<b>Answer:</b> $\dfrac{e^x}{x}+c$."]),
 (P, r"$\displaystyle\int\tan^{-1}x\,dx=$",
  r"$x\tan^{-1}x-\dfrac12\log(1+x^2)+c$", [r"$x\tan^{-1}x+\dfrac12\log(1+x^2)+c$", r"$\dfrac{1}{1+x^2}+c$", r"$x\tan^{-1}x-\log(1+x^2)+c$"],
  [r"$u=\tan^{-1}x$, $v=1$: $x\tan^{-1}x-\displaystyle\int\dfrac{x}{1+x^2}dx$.",
   r"<b>Answer:</b> $x\tan^{-1}x-\dfrac12\log(1+x^2)+c$."]),
], tip="See eˣ times a bracket? Check whether the bracket is f + f′ before doing parts.")

topic(T, "partial-fractions", "Integration by Partial Fractions",
r"""<ul><li>$\dfrac{px+q}{(x-a)(x-b)}=\dfrac{A}{x-a}+\dfrac{B}{x-b}$ — find $A,B$ by putting $x=a$, $x=b$ (cover-up).</li>
<li>Repeated factor: $\dfrac{A}{x-a}+\dfrac{B}{(x-a)^2}$. Quadratic factor: $\dfrac{Bx+C}{x^2+k}$.</li>
<li>If the degree of the numerator ≥ degree of the denominator, divide first.</li></ul>""",
[["Linear factors", r"\dfrac{px+q}{(x-a)(x-b)}=\dfrac{A}{x-a}+\dfrac{B}{x-b}"], ["Repeated factor", r"\dfrac{A}{x-a}+\dfrac{B}{(x-a)^2}"]],
[
 (P, r"$\displaystyle\int\dfrac{dx}{(x-1)(x-2)}=$",
  r"$\log\left|\dfrac{x-2}{x-1}\right|+c$", [r"$\log\left|\dfrac{x-1}{x-2}\right|+c$", r"$\log|(x-1)(x-2)|+c$", r"$\dfrac12\log\left|\dfrac{x-2}{x-1}\right|+c$"],
  [r"$\dfrac{1}{(x-1)(x-2)}=\dfrac{-1}{x-1}+\dfrac{1}{x-2}$.",
   r"<b>Answer:</b> $\log\left|\dfrac{x-2}{x-1}\right|+c$."]),
 (P, r"$\displaystyle\int\dfrac{x\,dx}{(x+1)(x+2)}=$",
  r"$2\log|x+2|-\log|x+1|+c$", [r"$\log|x+2|-2\log|x+1|+c$", r"$2\log|x+1|-\log|x+2|+c$", r"$\log|(x+1)(x+2)|+c$"],
  [r"$\dfrac{x}{(x+1)(x+2)}=\dfrac{-1}{x+1}+\dfrac{2}{x+2}$ (cover-up at $x=-1$ and $x=-2$).",
   r"<b>Answer:</b> $2\log|x+2|-\log|x+1|+c$."]),
], tip="Cover-up rule: for A over (x − a), cover (x − a) and put x = a in the rest.")

add_bank(T, 'Indefinite Integration', {'Integration of trigonometric functions': 'standard', 'Integration by substitution': 'substitution', 'Integration by parts': 'by-parts',
                                        'Integral of the form e^x[f(x)+f′(x)]': 'by-parts', 'Integration by partial fractions': 'partial-fractions'})
order(T)
write(T, "hsc-12-maths-2-ch3-indefinite-integration", "Indefinite Integration")
