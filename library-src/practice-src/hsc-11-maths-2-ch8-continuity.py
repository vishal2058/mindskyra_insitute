#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 8 – Continuity (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "definition", "Continuity at a Point",
r"""<h4>Three checks at $x=a$</h4>
<ol><li>$f(a)$ is defined.</li><li>Left limit = right limit, i.e. $\displaystyle\lim_{x\to a}f(x)$ exists.</li><li>That limit equals $f(a)$.</li></ol>
<p>In one line: $\ \displaystyle\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)$.</p>
<ul><li>Polynomials, $\sin x$, $\cos x$, $e^x$ are continuous everywhere; $\log x$ for $x>0$.</li>
<li>$[x]$ is discontinuous at every integer; $|x|$ is continuous everywhere.</li></ul>""",
[["Continuity at a", r"\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)"], ["Greatest integer", r"[x]\ \text{breaks at every integer}"]],
[
 ("MHT-CET 2024 · 11 May (M)", r"If $f(x)=\begin{cases}\dfrac a2(x-|x|), & x<0\\ 0, & x=0\\ bx^2\sin\dfrac1x, & x>0\end{cases}$ is continuous at $x=0$, then",
  r"$a$ and $b$ can be any real numbers", [r"$a=0$, $b$ any real number", r"$a$ any real number, $b=0$", r"$a=0$ and $b=0$"],
  [r"For $x<0$: $|x|=-x$, so $x-|x|=2x$ and $f(x)=ax\to0$ as $x\to0^-$.",
   r"For $x>0$: $\left|bx^2\sin\dfrac1x\right|\le|b|x^2\to0$, so $f(x)\to0$ as $x\to0^+$.",
   r"Both one-sided limits equal $f(0)=0$ whatever $a$ and $b$ are.",
   r"<b>Answer:</b> $a$ and $b$ can be any real numbers."]),
 ("MHT-CET 2021 · 20 Sep (M)", r"If $f(x)=[x]$ for $x\in(-1,2)$, where $[\cdot]$ is the greatest integer function, then $f$ is discontinuous at",
  r"$x=0$ and $x=1$", [r"$x=0$ only", r"$x=1$ only", r"$x=-1,\ 0,\ 1,\ 2$"],
  [r"$[x]$ jumps at every integer.",
   r"Inside the open interval $(-1,2)$ the integers are $0$ and $1$ ($-1$ and $2$ are not included).",
   r"For example at $x=1$: left limit $0$, right limit $1$.",
   r"<b>Answer:</b> $x=0$ and $x=1$."]),
 (P, r"The function $f(x)=\dfrac{x^2-4}{x-2}$ is",
  r"discontinuous at $x=2$ only", [r"continuous everywhere", r"discontinuous at $x=\pm2$", r"discontinuous at $x=-2$ only"],
  [r"$f(2)$ is not defined (denominator 0).",
   r"Everywhere else $f(x)=x+2$, a polynomial — continuous.",
   r"So the only break is at $x=2$ (a removable one: the limit there is 4).",
   r"<b>Answer:</b> discontinuous at $x=2$ only."]),
], tip=r"Check three things — $f(a)$ exists, LHL = RHL, and both equal $f(a)$.")

topic(T, "find-value", "Finding f(a) for Continuity (Removable Discontinuity)",
r"""<p>When $f(x)$ is given by a formula for $x\ne a$ and you must choose $f(a)$, the answer is simply $\displaystyle f(a)=\lim_{x\to a}f(x)$.</p>
<ul><li>Use all the limit tools: $\dfrac{\sin x}{x}$, $\dfrac{1-\cos x}{x^2}=\dfrac12$, $\dfrac{a^x-1}{x}=\log a$.</li>
<li>$1^\infty$ form: $\lim f^{\,g}=e^{\lim g(f-1)}$.</li></ul>""",
[["Value to make continuous", r"f(a)=\lim_{x\to a}f(x)"], ["1^∞ form", r"\lim f^{\,g}=e^{\lim\,g\,(f-1)}"]],
[
 ("MHT-CET 2024 · 10 May (E)", r"If $f(x)=\left(\dfrac{1+\tan x}{1+\sin x}\right)^{\operatorname{cosec}x}$ is continuous at $x=0$, then $f(0)=$",
  r"$1$", [r"$0$", r"$e$", r"$\dfrac1e$"],
  [r"It is a $1^\infty$ form: $f(0)=e^L$ with $L=\displaystyle\lim_{x\to0}\dfrac{1}{\sin x}\left(\dfrac{1+\tan x}{1+\sin x}-1\right)$.",
   r"$L=\displaystyle\lim\dfrac{\tan x-\sin x}{\sin x(1+\sin x)}=\lim\dfrac{\sec x-1}{1+\sin x}$.",
   r"$\sec0-1=0$, so $L=0$.",
   r"<b>Answer:</b> $f(0)=e^0=1$."]),
 ("MHT-CET 2022 · 7 Aug (E)", r"If $f(x)=\dfrac{e^{x^2}-\cos x}{x^2}$ for $x\ne0$ is continuous at $x=0$, then $f(0)=$",
  r"$\dfrac32$", [r"$\dfrac12$", r"$1$", r"$2$"],
  [r"Split: $\dfrac{e^{x^2}-1}{x^2}+\dfrac{1-\cos x}{x^2}$.",
   r"First part $\to1$ (as $\dfrac{e^u-1}{u}\to1$ with $u=x^2$).",
   r"Second part $\to\dfrac12$.",
   r"<b>Answer:</b> $f(0)=1+\dfrac12=\dfrac32$."]),
 ("MHT-CET 2020 · 19 Oct (E)", r"If $f(x)=\dfrac{1-\sin x+\cos x}{1+\sin x+\cos x}$, $x\ne\pi$, is continuous at $x=\pi$, then $f(\pi)=$",
  r"$-1$", [r"$1$", r"$0$", r"$\dfrac12$"],
  [r"Use half angles: $1+\cos x=2\cos^2\dfrac x2$ and $\sin x=2\sin\dfrac x2\cos\dfrac x2$.",
   r"$f(x)=\dfrac{2\cos\frac x2\left(\cos\frac x2-\sin\frac x2\right)}{2\cos\frac x2\left(\cos\frac x2+\sin\frac x2\right)}=\dfrac{1-\tan\frac x2}{1+\tan\frac x2}$.",
   r"As $x\to\pi$, $\tan\dfrac x2\to\infty$, so the ratio $\to\dfrac{-\tan}{\tan}=-1$.",
   r"<b>Answer:</b> $f(\pi)=-1$."]),
 ("MHT-CET 2025 · 26 Apr (M)", r"If $f(x)=\begin{cases}\dfrac{\cos ax-\cos bx}{\cos cx-\cos bx}, & x\ne0\\ -1, & x=0\end{cases}$ is continuous at $x=0$, then $a^2,\ b^2,\ c^2$ are in",
  r"arithmetic progression", [r"geometric progression", r"harmonic progression", r"none of these"],
  [r"Near 0: $\cos px-\cos qx=(1-\cos qx)-(1-\cos px)\approx\dfrac{(q^2-p^2)x^2}{2}$.",
   r"So $\displaystyle\lim_{x\to0}f(x)=\dfrac{b^2-a^2}{b^2-c^2}$.",
   r"Continuity: $\dfrac{b^2-a^2}{b^2-c^2}=-1\Rightarrow b^2-a^2=c^2-b^2\Rightarrow2b^2=a^2+c^2$.",
   r"<b>Answer:</b> $a^2,b^2,c^2$ are in A.P."]),
 (P, r"For what value of $k$ is $f(x)=\begin{cases}\dfrac{1-\cos4x}{x^2}, & x\ne0\\ k, & x=0\end{cases}$ continuous at $x=0$?",
  r"$8$", [r"$4$", r"$16$", r"$2$"],
  [r"We need $k=\displaystyle\lim_{x\to0}\dfrac{1-\cos4x}{x^2}$.",
   r"$1-\cos4x\approx\dfrac{(4x)^2}{2}=8x^2$.",
   r"$\dfrac{8x^2}{x^2}=8$.",
   r"<b>Answer:</b> $k=8$."]),
 (P, r"If $f(x)=\dfrac{8^x-4^x-2^x+1}{x^2}$ for $x\ne0$ is continuous at $x=0$, then $f(0)=$",
  r"$2(\log2)^2$", [r"$(\log2)^2$", r"$3(\log2)^2$", r"$\log2$"],
  [r"$8^x=4^x\cdot2^x$, so the top is $4^x2^x-4^x-2^x+1=(4^x-1)(2^x-1)$.",
   r"Near 0: $4^x-1\approx x\log4=2x\log2$ and $2^x-1\approx x\log2$.",
   r"Product $\approx2x^2(\log2)^2$; divide by $x^2$.",
   r"<b>Answer:</b> $2(\log2)^2$."]),
], tip=r"“Find $f(a)$ so that $f$ is continuous” is just “find the limit at $a$”.")

topic(T, "piecewise", "Piecewise Functions with Unknown Constants",
r"""<p>At each joining point, set <b>left-hand limit = right-hand limit</b> (= value there). Each joint gives one equation — two joints give two equations for two unknowns.</p>""",
[["At a joint x = c", r"\lim_{x\to c^-}f=\lim_{x\to c^+}f=f(c)"]],
[
 (P, r"If $f(x)=\begin{cases}ax+1, & x\le2\\ 3x-1, & x>2\end{cases}$ is continuous at $x=2$, then $a=$",
  r"$2$", [r"$3$", r"$1$", r"$\dfrac52$"],
  [r"Left-hand value at 2: $2a+1$.",
   r"Right-hand limit at 2: $3(2)-1=5$.",
   r"$2a+1=5$.",
   r"<b>Answer:</b> $a=2$."]),
 (P, r"If $f(x)=\begin{cases}x^2+a, & x<1\\ 3, & x=1\\ bx+1, & x>1\end{cases}$ is continuous at $x=1$, then $a+b=$",
  r"$4$", [r"$3$", r"$5$", r"$2$"],
  [r"Left limit: $1+a=3\Rightarrow a=2$.",
   r"Right limit: $b+1=3\Rightarrow b=2$.",
   r"Both must equal $f(1)=3$ — done.",
   r"<b>Answer:</b> $a+b=4$."]),
 (P, r"If $f(x)=\begin{cases}\dfrac{\sin3x}{x}, & x\ne0\\ k, & x=0\end{cases}$ is continuous at $0$, then $k=$",
  r"$3$", [r"$1$", r"$\dfrac13$", r"$0$"],
  [r"$k=\displaystyle\lim_{x\to0}\dfrac{\sin3x}{x}$.",
   r"Write $\dfrac{\sin3x}{3x}\times3$.",
   r"$\dfrac{\sin3x}{3x}\to1$.",
   r"<b>Answer:</b> $k=3$."]),
], tip=r"One unknown per joint: write LHL = RHL at every point where the formula changes.")

write(T, "hsc-11-maths-2-ch8-continuity", "Continuity")
