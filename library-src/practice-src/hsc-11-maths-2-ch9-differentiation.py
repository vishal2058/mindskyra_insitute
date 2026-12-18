#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 9 – Differentiation. Run this file to rebuild its JSON.
Not a named MHT-CET Std XI chapter (it is tested through Std XII Differentiation), so cards are CET-pattern practice."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "first-principle", "Derivative from First Principle",
r"""<h4>Meaning</h4>
<p>The derivative is the instant rate of change — the slope of the tangent:
$\ f'(x)=\displaystyle\lim_{h\to0}\dfrac{f(x+h)-f(x)}{h}$.</p>
<ul><li>At a point: $f'(a)=\displaystyle\lim_{h\to0}\dfrac{f(a+h)-f(a)}{h}$.</li>
<li>Many CET limits are really derivatives in disguise — spot the pattern $\dfrac{f(a+h)-f(a)}{h}$.</li></ul>""",
[["First principle", r"f'(x)=\lim_{h\to0}\dfrac{f(x+h)-f(x)}{h}"], ["At a point", r"f'(a)=\lim_{x\to a}\dfrac{f(x)-f(a)}{x-a}"]],
[
 (P, r"Using the first principle, the derivative of $f(x)=x^2$ is",
  r"$2x$", [r"$x^2$", r"$2$", r"$x$"],
  [r"$f(x+h)-f(x)=(x+h)^2-x^2=2xh+h^2$.",
   r"Divide by $h$: $2x+h$.",
   r"Let $h\to0$: $2x$.",
   r"<b>Answer:</b> $f'(x)=2x$."]),
 (P, r"$\displaystyle\lim_{h\to0}\dfrac{\sqrt{9+h}-3}{h}=$",
  r"$\dfrac16$", [r"$\dfrac13$", r"$6$", r"$0$"],
  [r"This is $f'(9)$ for $f(x)=\sqrt x$.",
   r"$f'(x)=\dfrac{1}{2\sqrt x}$.",
   r"$f'(9)=\dfrac{1}{2\times3}$.",
   r"<b>Answer:</b> $\dfrac16$."]),
 (P, r"If $f(x)=x^3$, then $\displaystyle\lim_{h\to0}\dfrac{f(2+h)-f(2)}{h}=$",
  r"$12$", [r"$8$", r"$6$", r"$4$"],
  [r"The limit is exactly $f'(2)$.",
   r"$f'(x)=3x^2$.",
   r"$f'(2)=3\times4$.",
   r"<b>Answer:</b> $12$."]),
], tip=r"See $\dfrac{f(a+h)-f(a)}{h}$ in a limit? It is $f'(a)$ — just differentiate.")

topic(T, "rules", "Rules of Differentiation",
r"""<ul><li><b>Sum / constant:</b> $(u\pm v)'=u'\pm v'$, $\ (ku)'=ku'$.</li>
<li><b>Product rule:</b> $(uv)'=uv'+vu'$.</li>
<li><b>Quotient rule:</b> $\left(\dfrac uv\right)'=\dfrac{vu'-uv'}{v^2}$ — “bottom × d(top) − top × d(bottom), over bottom squared”.</li>
<li><b>Chain rule:</b> $\dfrac{d}{dx}f\big(g(x)\big)=f'\big(g(x)\big)\cdot g'(x)$.</li></ul>""",
[["Product", r"(uv)'=uv'+vu'"], ["Quotient", r"\left(\dfrac uv\right)'=\dfrac{vu'-uv'}{v^2}"], ["Chain", r"\dfrac{d}{dx}f(g(x))=f'(g(x))\,g'(x)"]],
[
 (P, r"If $y=x^2\sin x$, then $\dfrac{dy}{dx}=$",
  r"$2x\sin x+x^2\cos x$", [r"$2x\cos x$", r"$2x\sin x-x^2\cos x$", r"$x^2\cos x$"],
  [r"Product rule with $u=x^2$, $v=\sin x$.",
   r"$u'=2x$ and $v'=\cos x$.",
   r"$uv'+vu'=x^2\cos x+2x\sin x$.",
   r"<b>Answer:</b> $2x\sin x+x^2\cos x$."]),
 (P, r"If $y=\dfrac{x+1}{x-1}$, then $\dfrac{dy}{dx}=$",
  r"$\dfrac{-2}{(x-1)^2}$", [r"$\dfrac{2}{(x-1)^2}$", r"$\dfrac{-2}{x-1}$", r"$1$"],
  [r"Quotient rule: $u=x+1$, $v=x-1$, $u'=v'=1$.",
   r"$\dfrac{vu'-uv'}{v^2}=\dfrac{(x-1)-(x+1)}{(x-1)^2}$.",
   r"Top $=-2$.",
   r"<b>Answer:</b> $\dfrac{-2}{(x-1)^2}$."]),
 (P, r"If $y=(3x^2+1)^5$, then $\dfrac{dy}{dx}=$",
  r"$30x(3x^2+1)^4$", [r"$5(3x^2+1)^4$", r"$6x(3x^2+1)^4$", r"$15x(3x^2+1)^4$"],
  [r"Chain rule: outer function $u^5$, inner $u=3x^2+1$.",
   r"$\dfrac{d}{du}u^5=5u^4$ and $\dfrac{du}{dx}=6x$.",
   r"Multiply: $5(3x^2+1)^4\times6x$.",
   r"<b>Answer:</b> $30x(3x^2+1)^4$."]),
 (P, r"If $f(x)=\sqrt{x}+\dfrac{1}{\sqrt x}$, then $f'(1)=$",
  r"$0$", [r"$1$", r"$\dfrac12$", r"$2$"],
  [r"Write $f(x)=x^{1/2}+x^{-1/2}$.",
   r"$f'(x)=\dfrac12x^{-1/2}-\dfrac12x^{-3/2}$.",
   r"At $x=1$: $\dfrac12-\dfrac12$.",
   r"<b>Answer:</b> $0$."]),
], tip=r"Quotient rule order matters: <b>bottom</b> × d(top) − <b>top</b> × d(bottom).")

topic(T, "standard", "Derivatives of Standard Functions",
r"""<p>$\dfrac{d}{dx}x^n=nx^{n-1}$, $\ \dfrac{d}{dx}e^x=e^x$, $\ \dfrac{d}{dx}a^x=a^x\log a$, $\ \dfrac{d}{dx}\log x=\dfrac1x$.</p>
<p>$\dfrac{d}{dx}\sin x=\cos x$, $\ \dfrac{d}{dx}\cos x=-\sin x$, $\ \dfrac{d}{dx}\tan x=\sec^2x$,<br>
$\dfrac{d}{dx}\sec x=\sec x\tan x$, $\ \dfrac{d}{dx}\operatorname{cosec}x=-\operatorname{cosec}x\cot x$, $\ \dfrac{d}{dx}\cot x=-\operatorname{cosec}^2x$.</p>""",
[["Power", r"\dfrac{d}{dx}x^n=nx^{n-1}"], ["Exponential", r"\dfrac{d}{dx}a^x=a^x\log a"], ["Log", r"\dfrac{d}{dx}\log x=\dfrac1x"], ["Trig", r"(\sin x)'=\cos x,\ \ (\tan x)'=\sec^2x"]],
[
 (P, r"If $y=e^x\log x$, then $\dfrac{dy}{dx}=$",
  r"$e^x\left(\log x+\dfrac1x\right)$", [r"$\dfrac{e^x}{x}$", r"$e^x\log x$", r"$e^x\left(\log x-\dfrac1x\right)$"],
  [r"Product rule: $u=e^x$, $v=\log x$.",
   r"$u'=e^x$, $v'=\dfrac1x$.",
   r"$e^x\cdot\dfrac1x+\log x\cdot e^x$.",
   r"<b>Answer:</b> $e^x\left(\log x+\dfrac1x\right)$."]),
 (P, r"If $y=\sin^2x$, then $\dfrac{dy}{dx}=$",
  r"$\sin2x$", [r"$2\sin x$", r"$\cos^2x$", r"$2\cos x$"],
  [r"Chain rule: $y=u^2$ with $u=\sin x$.",
   r"$\dfrac{dy}{dx}=2\sin x\cdot\cos x$.",
   r"$2\sin x\cos x=\sin2x$.",
   r"<b>Answer:</b> $\sin2x$."]),
 (P, r"The slope of the tangent to $y=x^3-3x+2$ at $x=2$ is",
  r"$9$", [r"$12$", r"$4$", r"$6$"],
  [r"Slope of the tangent $=\dfrac{dy}{dx}$.",
   r"$\dfrac{dy}{dx}=3x^2-3$.",
   r"At $x=2$: $12-3$.",
   r"<b>Answer:</b> $9$."]),
 (P, r"If $y=2^x+x^2$, then $\dfrac{dy}{dx}$ at $x=1$ is",
  r"$2\log2+2$", [r"$4$", r"$2+\log2$", r"$2\log2$"],
  [r"$\dfrac{d}{dx}2^x=2^x\log2$ and $\dfrac{d}{dx}x^2=2x$.",
   r"$\dfrac{dy}{dx}=2^x\log2+2x$.",
   r"At $x=1$: $2\log2+2$.",
   r"<b>Answer:</b> $2\log2+2$."]),
], tip=r"Signs to remember: every “co-” function ($\cos$, $\cot$, $\operatorname{cosec}$) has a <b>minus</b> sign in its derivative.")

write(T, "hsc-11-maths-2-ch9-differentiation", "Differentiation")
