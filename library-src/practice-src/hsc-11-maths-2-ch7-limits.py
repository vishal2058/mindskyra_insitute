#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 7 – Limits (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "algebraic", "Algebraic Limits",
r"""<h4>First try direct substitution</h4>
<p>If you get a number, that is the limit. If you get $\dfrac00$, simplify first:</p>
<ul><li><b>Factorize</b> and cancel the common factor.</li>
<li><b>Rationalize</b> (multiply by the conjugate) when there are square roots.</li>
<li>Standard result: $\displaystyle\lim_{x\to a}\dfrac{x^n-a^n}{x-a}=na^{n-1}$.</li>
<li>If $\displaystyle\lim_{x\to a}\dfrac{p(x)}{x-a}$ is finite, then $p(a)=0$ and the limit equals $p'(a)$.</li></ul>""",
[["Standard limit", r"\lim_{x\to a}\dfrac{x^n-a^n}{x-a}=na^{n-1}"], ["0/0 with a polynomial", r"\lim_{x\to a}\dfrac{p(x)}{x-a}=p'(a)\ \text{when }p(a)=0"]],
[
 ("MHT-CET 2023 · 13 May (M)", r"If $f(x)=3x^{10}-7x^8+5x^6-21x^3+3x^2-7$, then $\displaystyle\lim_{\alpha\to0}\dfrac{f(1-\alpha)-f(1)}{\alpha^3+3\alpha}=$",
  r"$\dfrac{53}{3}$", [r"$-\dfrac{53}{3}$", r"$\dfrac{55}{3}$", r"$-\dfrac{55}{3}$"],
  [r"Write it as $\dfrac{f(1-\alpha)-f(1)}{-\alpha}\cdot\dfrac{-1}{\alpha^2+3}$.",
   r"The first fraction tends to $f'(1)$; the second tends to $-\dfrac13$.",
   r"$f'(x)=30x^9-56x^7+30x^5-63x^2+6x$, so $f'(1)=30-56+30-63+6=-53$.",
   r"<b>Answer:</b> $-53\times\left(-\dfrac13\right)=\dfrac{53}{3}$."]),
 ("MHT-CET 2022 · 6 Aug (E)", r"If $\displaystyle\lim_{x\to1}\dfrac{x^2-ax+b}{x-1}=5$, then $(a,b)=$",
  r"$(-3,-4)$", [r"$(3,4)$", r"$(-3,4)$", r"$(3,-4)$"],
  [r"The bottom is 0 at $x=1$, so the top must be 0 too: $1-a+b=0$.",
   r"Then the limit equals the derivative of the top at $x=1$: $2(1)-a=5\Rightarrow a=-3$.",
   r"$b=a-1=-4$.",
   r"<b>Answer:</b> $a=-3$, $b=-4$."]),
 ("MHT-CET 2023 · 10 May (E)", r"$\displaystyle\lim_{x\to a}\dfrac{\sqrt{a+2x}-\sqrt{3x}}{\sqrt{3a+x}-2\sqrt x}=$",
  r"$\dfrac{2}{3\sqrt3}$", [r"$\dfrac{3\sqrt3}{2}$", r"$\dfrac{2}{\sqrt3}$", r"$\dfrac{1}{3}$"],
  [r"Rationalize top and bottom: top $=\dfrac{a-x}{\sqrt{a+2x}+\sqrt{3x}}$, bottom $=\dfrac{3(a-x)}{\sqrt{3a+x}+2\sqrt x}$.",
   r"Cancel $(a-x)$: $\dfrac{\sqrt{3a+x}+2\sqrt x}{3(\sqrt{a+2x}+\sqrt{3x})}$.",
   r"Put $x=a$: $\dfrac{2\sqrt a+2\sqrt a}{3(\sqrt{3a}+\sqrt{3a})}=\dfrac{4\sqrt a}{6\sqrt3\sqrt a}$.",
   r"<b>Answer:</b> $\dfrac{2}{3\sqrt3}$."]),
 (P, r"$\displaystyle\lim_{x\to2}\dfrac{x^5-32}{x-2}=$",
  r"$80$", [r"$16$", r"$32$", r"$40$"],
  [r"This is $\dfrac{x^n-a^n}{x-a}$ with $n=5$, $a=2$.",
   r"Limit $=na^{n-1}=5\times2^4$.",
   r"$=5\times16$.",
   r"<b>Answer:</b> $80$."]),
 (P, r"$\displaystyle\lim_{x\to3}\dfrac{x^2-9}{x^2-5x+6}=$",
  r"$6$", [r"$3$", r"$\dfrac{6}{5}$", r"$0$"],
  [r"Direct substitution gives $\dfrac00$, so factorize.",
   r"$\dfrac{(x-3)(x+3)}{(x-3)(x-2)}=\dfrac{x+3}{x-2}$ for $x\ne3$.",
   r"Put $x=3$: $\dfrac{6}{1}$.",
   r"<b>Answer:</b> $6$."]),
], tip=r"$\dfrac00$ with roots → rationalize. $\dfrac00$ with polynomials → factorize, or use $p'(a)$.")

topic(T, "infinity", "Limits at Infinity",
r"""<ul><li>For a ratio of polynomials, divide top and bottom by the highest power of $x$. Equal degrees → ratio of leading coefficients; top smaller → $0$.</li>
<li>For $\infty-\infty$ forms with roots, rationalize first.</li>
<li>$\displaystyle\lim_{x\to\infty}\left(1+\dfrac ax\right)^{bx}=e^{ab}$.</li></ul>""",
[["Equal degrees", r"\lim_{x\to\infty}\dfrac{a_0x^n+\cdots}{b_0x^n+\cdots}=\dfrac{a_0}{b_0}"], ["Exponential limit", r"\lim_{x\to\infty}\left(1+\dfrac ax\right)^{bx}=e^{ab}"]],
[
 ("MHT-CET 2022 · 6 Aug (M)", r"$\displaystyle\lim_{n\to\infty}n\left(\sqrt{n^2+9}-n\right)=$",
  r"$\dfrac92$", [r"$9$", r"$0$", r"$\infty$"],
  [r"Rationalize: $\sqrt{n^2+9}-n=\dfrac{9}{\sqrt{n^2+9}+n}$.",
   r"So the expression is $\dfrac{9n}{\sqrt{n^2+9}+n}$; divide top and bottom by $n$: $\dfrac{9}{\sqrt{1+9/n^2}+1}$.",
   r"As $n\to\infty$: $\dfrac{9}{1+1}$.",
   r"<b>Answer:</b> $\dfrac92$."]),
 (P, r"$\displaystyle\lim_{x\to\infty}\dfrac{3x^2+5x-1}{6x^2-x+4}=$",
  r"$\dfrac12$", [r"$\dfrac{1}{4}$", r"$-\dfrac14$", r"$\infty$"],
  [r"Same degree (2) on top and bottom.",
   r"Divide by $x^2$: $\dfrac{3+5/x-1/x^2}{6-1/x+4/x^2}$.",
   r"As $x\to\infty$ the small terms vanish: $\dfrac36$.",
   r"<b>Answer:</b> $\dfrac12$."]),
 (P, r"$\displaystyle\lim_{x\to\infty}\left(1+\dfrac2x\right)^{3x}=$",
  r"$e^6$", [r"$e^{2/3}$", r"$e^{3/2}$", r"$1$"],
  [r"Use $\displaystyle\lim_{x\to\infty}\left(1+\dfrac ax\right)^{bx}=e^{ab}$.",
   r"Here $a=2$, $b=3$.",
   r"$e^{2\times3}$.",
   r"<b>Answer:</b> $e^6$."]),
], tip=r"At infinity, only the highest powers matter — divide everything by them.")

topic(T, "trig", "Trigonometric Limits",
r"""<h4>Key results ($x$ in radians)</h4>
<p>$\displaystyle\lim_{x\to0}\dfrac{\sin x}{x}=1,\quad\lim_{x\to0}\dfrac{\tan x}{x}=1,\quad\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\dfrac12$.</p>
<h4>Quick replacements near $x=0$</h4>
<p>$\sin ax\approx ax$, $\ \tan ax\approx ax$, $\ 1-\cos ax\approx\dfrac{a^2x^2}{2}$ (use them only in products/quotients).</p>
<p>If $x\to a\ne0$, put $x=a+h$ and let $h\to0$.</p>""",
[["sin x / x", r"\lim_{x\to0}\dfrac{\sin x}{x}=1"], ["tan x / x", r"\lim_{x\to0}\dfrac{\tan x}{x}=1"], ["1 − cos x", r"\lim_{x\to0}\dfrac{1-\cos x}{x^2}=\dfrac12"]],
[
 ("MHT-CET 2024 · 4 May (M)", r"$\displaystyle\lim_{x\to0}\dfrac{(1-\cos2x)(3+\cos x)}{x\tan4x}=$",
  r"$2$", [r"$4$", r"$1$", r"$\dfrac12$"],
  [r"$1-\cos2x\approx\dfrac{(2x)^2}{2}=2x^2$.",
   r"$3+\cos x\to3+1=4$, and $x\tan4x\approx x\cdot4x=4x^2$.",
   r"Limit $=\dfrac{2x^2\times4}{4x^2}$.",
   r"<b>Answer:</b> $2$."]),
 ("MHT-CET 2026 · 13 May (E)", r"$\displaystyle\lim_{x\to0}\dfrac{1-\cos(1-\cos x)}{x^4}=$",
  r"$\dfrac18$", [r"$\dfrac14$", r"$\dfrac12$", r"$1$"],
  [r"Let $u=1-\cos x\approx\dfrac{x^2}{2}$; then $1-\cos u\approx\dfrac{u^2}{2}$.",
   r"$\dfrac{u^2}{2}\approx\dfrac12\left(\dfrac{x^2}{2}\right)^2=\dfrac{x^4}{8}$.",
   r"Divide by $x^4$.",
   r"<b>Answer:</b> $\dfrac18$."]),
 ("MHT-CET 2023 · 13 May (E)", r"$\displaystyle\lim_{x\to0}\dfrac{\sqrt{1+x\sin x}-\sqrt{\cos x}}{\tan^2\frac x2}=$",
  r"$3$", [r"$1$", r"$2$", r"$-1$"],
  [r"Rationalize: numerator $=\dfrac{1+x\sin x-\cos x}{\sqrt{1+x\sin x}+\sqrt{\cos x}}$; the new denominator tends to $2$.",
   r"$x\sin x\approx x^2$ and $1-\cos x\approx\dfrac{x^2}{2}$, so the top $\approx\dfrac{3x^2}{2}$.",
   r"$\tan^2\dfrac x2\approx\dfrac{x^2}{4}$. Limit $=\dfrac12\cdot\dfrac{3x^2/2}{x^2/4}=\dfrac12\cdot6$.",
   r"<b>Answer:</b> $3$."]),
 ("MHT-CET 2022 · 5 Aug (M)", r"$\displaystyle\lim_{x\to0}\dfrac{\sin^2x}{\sqrt2-\sqrt{1+\cos x}}=$",
  r"$4\sqrt2$", [r"$2\sqrt2$", r"$\sqrt2$", r"$\dfrac{1}{4\sqrt2}$"],
  [r"Rationalize the bottom: $\sqrt2-\sqrt{1+\cos x}=\dfrac{2-(1+\cos x)}{\sqrt2+\sqrt{1+\cos x}}=\dfrac{1-\cos x}{\sqrt2+\sqrt{1+\cos x}}$.",
   r"Near 0: $1-\cos x\approx\dfrac{x^2}{2}$ and $\sqrt2+\sqrt{1+\cos x}\to2\sqrt2$, so bottom $\approx\dfrac{x^2}{4\sqrt2}$.",
   r"$\sin^2x\approx x^2$.",
   r"<b>Answer:</b> $\dfrac{x^2}{x^2/(4\sqrt2)}=4\sqrt2$."]),
 ("MHT-CET 2023 · 12 May (E)", r"$\displaystyle\lim_{x\to0}\dfrac{x\cot4x}{\sin^2x\cot^22x}=$",
  r"$1$", [r"$2$", r"$\dfrac12$", r"$4$"],
  [r"Write cot as $\dfrac{1}{\tan}$: expression $=\dfrac{x\tan^22x}{\sin^2x\tan4x}$.",
   r"Near 0: $\tan^22x\approx4x^2$, $\sin^2x\approx x^2$, $\tan4x\approx4x$.",
   r"$\dfrac{x\cdot4x^2}{x^2\cdot4x}$.",
   r"<b>Answer:</b> $1$."]),
 ("MHT-CET 2023 · 9 May (M)", r"$\displaystyle\lim_{x\to\frac{\pi}{2}}\dfrac{\cot x-\cos x}{(\pi-2x)^3}=$",
  r"$\dfrac1{16}$", [r"$\dfrac18$", r"$\dfrac14$", r"$\dfrac1{24}$"],
  [r"Put $x=\dfrac\pi2-h$: $\cot x=\tan h$, $\cos x=\sin h$, and $\pi-2x=2h$.",
   r"Expression $=\dfrac{\tan h-\sin h}{8h^3}=\dfrac{\tan h(1-\cos h)}{8h^3}$.",
   r"Near 0: $\tan h\approx h$, $1-\cos h\approx\dfrac{h^2}{2}$ ⇒ $\dfrac{h\cdot h^2/2}{8h^3}$.",
   r"<b>Answer:</b> $\dfrac1{16}$."]),
], tip=r"Near 0, swap $\sin ax\to ax$, $\tan ax\to ax$, $1-\cos ax\to\dfrac{a^2x^2}{2}$ — but only inside products and quotients.")

topic(T, "exp-log", "Exponential and Logarithmic Limits",
r"""<p>$\displaystyle\lim_{x\to0}\dfrac{e^x-1}{x}=1,\quad\lim_{x\to0}\dfrac{a^x-1}{x}=\log a,\quad\lim_{x\to0}\dfrac{\log(1+x)}{x}=1,\quad\lim_{x\to0}(1+x)^{1/x}=e$.</p>
<ul><li>Near 0: $e^{ax}-1\approx ax$, $\ a^x-1\approx x\log a$, $\ \log(1+ax)\approx ax$.</li>
<li>Expressions like $a^x b^x-a^x-b^x+1$ factor as $(a^x-1)(b^x-1)$.</li>
<li>For second-order cancellations use $\log(1+x)\approx x-\dfrac{x^2}{2}$ and $e^x\approx1+x+\dfrac{x^2}{2}$.</li></ul>""",
[["e^x − 1", r"\lim_{x\to0}\dfrac{e^x-1}{x}=1"], ["a^x − 1", r"\lim_{x\to0}\dfrac{a^x-1}{x}=\log a"], ["log(1+x)", r"\lim_{x\to0}\dfrac{\log(1+x)}{x}=1"], ["1^∞ form", r"\lim_{x\to0}(1+x)^{1/x}=e"]],
[
 ("MHT-CET 2025 · 26 Apr (E)", r"$\displaystyle\lim_{x\to0}\dfrac{e^{x^2}-\cos3x}{\sin x\,\log(1+2x)}=$",
  r"$\dfrac{11}{4}$", [r"$\dfrac32$", r"$-\dfrac32$", r"$\dfrac{11}{2}$"],
  [r"Split the top: $(e^{x^2}-1)+(1-\cos3x)\approx x^2+\dfrac{9x^2}{2}=\dfrac{11x^2}{2}$.",
   r"Bottom: $\sin x\approx x$ and $\log(1+2x)\approx2x$, so bottom $\approx2x^2$.",
   r"$\dfrac{11x^2/2}{2x^2}$.",
   r"<b>Answer:</b> $\dfrac{11}{4}$."]),
 ("MHT-CET 2026 · 15 May (M)", r"$\displaystyle\lim_{h\to0}\dfrac{\log_e(1+2h)-2\log_e(1+h)}{h^2}=$",
  r"$-1$", [r"$1$", r"$2$", r"$0$"],
  [r"Use $\log(1+u)\approx u-\dfrac{u^2}{2}$ (first-order terms will cancel).",
   r"$\log(1+2h)\approx2h-2h^2$ and $2\log(1+h)\approx2h-h^2$.",
   r"Difference $\approx-h^2$; divide by $h^2$.",
   r"<b>Answer:</b> $-1$."]),
 ("MHT-CET 2022 · 5 Aug (E)", r"$\displaystyle\lim_{x\to0}\dfrac{27^x-9^x-3^x+1}{\sqrt5-\sqrt{4+\cos x}}=$",
  r"$8\sqrt5(\log3)^2$", [r"$4\sqrt5(\log3)^2$", r"$8\sqrt5\log3$", r"$2\sqrt5(\log3)^2$"],
  [r"Top: $9^x\cdot3^x-9^x-3^x+1=(9^x-1)(3^x-1)\approx x\log9\cdot x\log3=2x^2(\log3)^2$.",
   r"Bottom: rationalize — $\dfrac{5-(4+\cos x)}{\sqrt5+\sqrt{4+\cos x}}=\dfrac{1-\cos x}{\sqrt5+\sqrt{4+\cos x}}\approx\dfrac{x^2/2}{2\sqrt5}=\dfrac{x^2}{4\sqrt5}$.",
   r"Ratio: $2(\log3)^2\times4\sqrt5$.",
   r"<b>Answer:</b> $8\sqrt5(\log3)^2$."]),
 (P, r"$\displaystyle\lim_{x\to0}\dfrac{5^x-3^x}{x}=$",
  r"$\log\dfrac53$", [r"$\log15$", r"$\dfrac53$", r"$2$"],
  [r"Write as $\dfrac{5^x-1}{x}-\dfrac{3^x-1}{x}$.",
   r"Each tends to $\log5$ and $\log3$.",
   r"$\log5-\log3=\log\dfrac53$.",
   r"<b>Answer:</b> $\log\dfrac53$."]),
], tip=r"See $a^xb^x-a^x-b^x+1$? Factor it as $(a^x-1)(b^x-1)$ — each factor is about $x\log a$, $x\log b$.")

write(T, "hsc-11-maths-2-ch7-limits", "Limits")
