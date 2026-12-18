#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 3 – Trigonometry II (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "compound", "Compound Angles",
r"""<h4>Sum and difference formulas</h4>
<p>$\sin(A\pm B)=\sin A\cos B\pm\cos A\sin B$<br>$\cos(A\pm B)=\cos A\cos B\mp\sin A\sin B$<br>$\tan(A\pm B)=\dfrac{\tan A\pm\tan B}{1\mp\tan A\tan B}$</p>
<h4>Shortcuts CET loves</h4>
<ul><li>$\tan\left(\dfrac{\pi}{4}+\theta\right)=\dfrac{1+\tan\theta}{1-\tan\theta}$ and $\tan\left(\dfrac{\pi}{4}-\theta\right)=\dfrac{1-\tan\theta}{1+\tan\theta}$.</li>
<li>If $A+B=\dfrac{\pi}{4}$, then $(1+\tan A)(1+\tan B)=2$.</li>
<li>$a\sin x+b\cos x$ lies between $-\sqrt{a^2+b^2}$ and $+\sqrt{a^2+b^2}$.</li>
<li>$\sin(A+B)\sin(A-B)=\sin^2A-\sin^2B$ and $\cos(A+B)\cos(A-B)=\cos^2A-\sin^2B$.</li></ul>""",
[["sin of sum", r"\sin(A\pm B)=\sin A\cos B\pm\cos A\sin B"], ["cos of sum", r"\cos(A\pm B)=\cos A\cos B\mp\sin A\sin B"],
 ["tan of sum", r"\tan(A\pm B)=\dfrac{\tan A\pm\tan B}{1\mp\tan A\tan B}"], ["Max / min", r"-\sqrt{a^2+b^2}\le a\sin x+b\cos x\le\sqrt{a^2+b^2}"]],
[
 ("MHT-CET 2026 · 13 Apr (M)", r"$\tan105^\circ=$",
  r"$-(2+\sqrt3)$", [r"$2+\sqrt3$", r"$2-\sqrt3$", r"$\sqrt3-2$"],
  [r"Write $105^\circ=60^\circ+45^\circ$ and use $\tan(A+B)=\dfrac{\tan A+\tan B}{1-\tan A\tan B}$.",
   r"$\tan105^\circ=\dfrac{\sqrt3+1}{1-\sqrt3}$.",
   r"Multiply top and bottom by $(1+\sqrt3)$: $\dfrac{(\sqrt3+1)^2}{1-3}=\dfrac{4+2\sqrt3}{-2}=-(2+\sqrt3)$.",
   r"<b>Answer:</b> $-(2+\sqrt3)$ (negative, as $105^\circ$ is in Q-II)."]),
 ("MHT-CET 2026 · 20 Apr (E)", r"If $x+y=\dfrac{\pi}{4}$, then $(1+\tan x)(1+\tan y)=$",
  r"$2$", [r"$1$", r"$0$", r"$\sqrt2$"],
  [r"$\tan(x+y)=\tan\dfrac{\pi}{4}=1$, so $\dfrac{\tan x+\tan y}{1-\tan x\tan y}=1$.",
   r"Cross-multiply: $\tan x+\tan y=1-\tan x\tan y$, i.e. $\tan x+\tan y+\tan x\tan y=1$.",
   r"Expand: $(1+\tan x)(1+\tan y)=1+(\tan x+\tan y+\tan x\tan y)=1+1$.",
   r"<b>Answer:</b> $2$."]),
 ("MHT-CET 2026 · 17 Apr (E)", r"If $\tan A$ and $\tan B$ are the roots of the equation $5x^2-4x+1=0$, then the value of $A+B$ is",
  r"$\dfrac{\pi}{4}$", [r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{6}$", r"$\dfrac{\pi}{2}$"],
  [r"For $ax^2+bx+c=0$: sum of roots $=-\dfrac ba$, product $=\dfrac ca$.",
   r"So $\tan A+\tan B=\dfrac45$ and $\tan A\tan B=\dfrac15$.",
   r"$\tan(A+B)=\dfrac{4/5}{1-1/5}=\dfrac{4/5}{4/5}=1$.",
   r"<b>Answer:</b> $A+B=\dfrac{\pi}{4}$."]),
 ("MHT-CET 2020 · 12 Oct (E)", r"If $\tan A=\dfrac56$ and $\tan B=\dfrac1{11}$, then $A+B=$",
  r"$\dfrac{\pi}{4}$", [r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{6}$", r"$\dfrac{\pi}{2}$"],
  [r"$\tan(A+B)=\dfrac{\frac56+\frac1{11}}{1-\frac56\cdot\frac1{11}}$.",
   r"Numerator $=\dfrac{55+6}{66}=\dfrac{61}{66}$; denominator $=1-\dfrac5{66}=\dfrac{61}{66}$.",
   r"So $\tan(A+B)=1$.",
   r"<b>Answer:</b> $A+B=\dfrac{\pi}{4}$."]),
 ("MHT-CET 2024 · 15 May (E)", r"If $A+B=225^\circ$, then $\dfrac{\cot A}{1+\cot A}\cdot\dfrac{\cot B}{1+\cot B}=$",
  r"$\dfrac12$", [r"$2$", r"$1$", r"$-\dfrac12$"],
  [r"$\cot(A+B)=\cot225^\circ=1$, so $\dfrac{\cot A\cot B-1}{\cot A+\cot B}=1$.",
   r"That gives $\cot A\cot B-\cot A-\cot B=1$, so $\cot A+\cot B=\cot A\cot B-1$.",
   r"$(1+\cot A)(1+\cot B)=1+(\cot A+\cot B)+\cot A\cot B=2\cot A\cot B$.",
   r"<b>Answer:</b> the expression $=\dfrac{\cot A\cot B}{2\cot A\cot B}=\dfrac12$."]),
 ("MHT-CET 2023 · 12 May (M)", r"If $\tan\theta=\dfrac{\sin\alpha-\cos\alpha}{\sin\alpha+\cos\alpha}$, $0\le\alpha\le\dfrac{\pi}{2}$, then $\cos2\theta=$",
  r"$\sin2\alpha$", [r"$\cos2\alpha$", r"$\sin\alpha$", r"$\cos\alpha$"],
  [r"Divide the top and bottom by $\cos\alpha$: $\tan\theta=\dfrac{\tan\alpha-1}{1+\tan\alpha}$.",
   r"This is $\tan\left(\alpha-\dfrac{\pi}{4}\right)$, so $\theta=\alpha-\dfrac{\pi}{4}$.",
   r"$\cos2\theta=\cos\left(2\alpha-\dfrac{\pi}{2}\right)=\sin2\alpha$.",
   r"<b>Answer:</b> $\sin2\alpha$."]),
 ("MHT-CET 2024 · 4 May (M)", r"The value of $\sqrt3\operatorname{cosec}20^\circ-\sec20^\circ$ is",
  r"$4$", [r"$2$", r"$1$", r"$2\sqrt3$"],
  [r"Write as one fraction: $\dfrac{\sqrt3}{\sin20^\circ}-\dfrac1{\cos20^\circ}=\dfrac{\sqrt3\cos20^\circ-\sin20^\circ}{\sin20^\circ\cos20^\circ}$.",
   r"Numerator $=2\left(\dfrac{\sqrt3}{2}\cos20^\circ-\dfrac12\sin20^\circ\right)=2\sin(60^\circ-20^\circ)=2\sin40^\circ$.",
   r"Denominator $=\dfrac12\sin40^\circ$.",
   r"<b>Answer:</b> $\dfrac{2\sin40^\circ}{\frac12\sin40^\circ}=4$."]),
 ("MHT-CET 2025 · 5 May (E)", r"If $\sin(\alpha+\beta)=1$ and $\sin(\alpha-\beta)=\dfrac12$, where $\alpha,\beta\in\left[0,\dfrac{\pi}{2}\right]$, then $\tan(\alpha+2\beta)\tan(2\alpha+\beta)=$",
  r"$1$", [r"$-1$", r"$0$", r"$\sqrt3$"],
  [r"$\sin(\alpha+\beta)=1\Rightarrow\alpha+\beta=90^\circ$; $\ \sin(\alpha-\beta)=\dfrac12\Rightarrow\alpha-\beta=30^\circ$.",
   r"Solve: $\alpha=60^\circ$, $\beta=30^\circ$.",
   r"$\tan(\alpha+2\beta)=\tan120^\circ=-\sqrt3$ and $\tan(2\alpha+\beta)=\tan150^\circ=-\dfrac1{\sqrt3}$.",
   r"<b>Answer:</b> product $=(-\sqrt3)\left(-\dfrac1{\sqrt3}\right)=1$."]),
 ("MHT-CET 2025 · 25 Apr (M)", r"The maximum value of the function $a\sin x+b\cos x$ is",
  r"$\sqrt{a^2+b^2}$", [r"$a+b$", r"$a^2+b^2$", r"$\sqrt{a^2-b^2}$"],
  [r"Put $a=r\cos\alpha$, $b=r\sin\alpha$, where $r=\sqrt{a^2+b^2}$.",
   r"Then $a\sin x+b\cos x=r(\sin x\cos\alpha+\cos x\sin\alpha)=r\sin(x+\alpha)$.",
   r"$\sin(x+\alpha)$ is at most 1.",
   r"<b>Answer:</b> maximum $=\sqrt{a^2+b^2}$."]),
], tip=r"Seeing $\tan A+\tan B$ and $\tan A\tan B$ together? Use $\tan(A+B)$ — and for roots of a quadratic use sum $=-\dfrac ba$, product $=\dfrac ca$.")

topic(T, "multiple", "Multiple and Sub-multiple Angles",
r"""<h4>Double angle</h4>
<p>$\sin2A=2\sin A\cos A=\dfrac{2\tan A}{1+\tan^2A}$<br>$\cos2A=\cos^2A-\sin^2A=2\cos^2A-1=1-2\sin^2A=\dfrac{1-\tan^2A}{1+\tan^2A}$<br>$\tan2A=\dfrac{2\tan A}{1-\tan^2A}$</p>
<h4>Triple angle</h4>
<p>$\sin3A=3\sin A-4\sin^3A,\quad\cos3A=4\cos^3A-3\cos A,\quad\tan3A=\dfrac{3\tan A-\tan^3A}{1-3\tan^2A}$</p>
<h4>Half angle &amp; useful values</h4>
<ul><li>$1+\cos A=2\cos^2\dfrac A2$, $\ 1-\cos A=2\sin^2\dfrac A2$.</li>
<li>$\tan\dfrac{\pi}{8}=\sqrt2-1$, $\ \sin18^\circ=\dfrac{\sqrt5-1}{4}$, $\ \cos36^\circ=\dfrac{\sqrt5+1}{4}$.</li>
<li>$\sin^4A+\cos^4A=1-\dfrac12\sin^22A$.</li>
<li>$\cos(60^\circ-A)\cos A\cos(60^\circ+A)=\dfrac14\cos3A$ and $\tan(60^\circ-A)\tan A\tan(60^\circ+A)=\tan3A$.</li></ul>""",
[["sin 2A", r"\sin2A=2\sin A\cos A"], ["cos 2A", r"\cos2A=2\cos^2A-1=1-2\sin^2A"], ["tan 2A", r"\tan2A=\dfrac{2\tan A}{1-\tan^2A}"],
 ["cos 3A", r"\cos3A=4\cos^3A-3\cos A"], ["Half angle", r"1+\cos A=2\cos^2\dfrac A2,\quad1-\cos A=2\sin^2\dfrac A2"], ["Product rule", r"\cos(60^\circ-A)\cos A\cos(60^\circ+A)=\dfrac14\cos3A"]],
[
 ("MHT-CET 2026 · 12 May (E)", r"If $\sin^4\theta+\cos^4\theta=\dfrac58$, $0<\theta<\dfrac{\pi}{2}$, then $\sin2\theta=$",
  r"$\dfrac{\sqrt3}{2}$", [r"$\dfrac12$", r"$\dfrac{1}{\sqrt2}$", r"$\dfrac34$"],
  [r"$\sin^4\theta+\cos^4\theta=(\sin^2\theta+\cos^2\theta)^2-2\sin^2\theta\cos^2\theta=1-\dfrac12\sin^22\theta$.",
   r"So $1-\dfrac12\sin^22\theta=\dfrac58\Rightarrow\sin^22\theta=\dfrac34$.",
   r"$2\theta$ is between $0$ and $\pi$, so $\sin2\theta>0$.",
   r"<b>Answer:</b> $\sin2\theta=\dfrac{\sqrt3}{2}$."]),
 ("MHT-CET 2023 · 11 May (M)", r"The value of $\tan\left(\dfrac{\pi}{8}\right)$ is",
  r"$\sqrt2-1$", [r"$\sqrt2+1$", r"$\dfrac{1}{\sqrt2}$", r"$2-\sqrt3$"],
  [r"Let $t=\tan\dfrac{\pi}{8}$. Then $\tan\dfrac{\pi}{4}=\dfrac{2t}{1-t^2}=1$.",
   r"So $t^2+2t-1=0\Rightarrow t=\dfrac{-2\pm\sqrt8}{2}=-1\pm\sqrt2$.",
   r"$\dfrac{\pi}{8}$ is in Q-I, so $t>0$.",
   r"<b>Answer:</b> $\sqrt2-1$."]),
 ("MHT-CET 2021 · 20 Sep (M)", r"The value of $\sin18^\circ$ is",
  r"$\dfrac{\sqrt5-1}{4}$", [r"$\dfrac{\sqrt5+1}{4}$", r"$\dfrac{\sqrt{10+2\sqrt5}}{4}$", r"$\dfrac{\sqrt5-1}{2}$"],
  [r"Let $\theta=18^\circ$, so $5\theta=90^\circ$ and $2\theta=90^\circ-3\theta$. Hence $\sin2\theta=\cos3\theta$.",
   r"$2\sin\theta\cos\theta=4\cos^3\theta-3\cos\theta$; divide by $\cos\theta$: $2\sin\theta=1-4\sin^2\theta$.",
   r"$4s^2+2s-1=0\Rightarrow s=\dfrac{-2+\sqrt{20}}{8}$ (positive root).",
   r"<b>Answer:</b> $\sin18^\circ=\dfrac{\sqrt5-1}{4}$."]),
 ("MHT-CET 2020 · 13 Oct (M)", r"If $\tan\theta=\dfrac13$, then $\cos2\theta=$",
  r"$\dfrac45$", [r"$\dfrac35$", r"$\dfrac{8}{9}$", r"$\dfrac{3}{4}$"],
  [r"Use $\cos2\theta=\dfrac{1-\tan^2\theta}{1+\tan^2\theta}$.",
   r"$\tan^2\theta=\dfrac19$, so $\cos2\theta=\dfrac{1-\frac19}{1+\frac19}$.",
   r"$=\dfrac{8/9}{10/9}=\dfrac{8}{10}$.",
   r"<b>Answer:</b> $\dfrac45$."]),
 ("MHT-CET 2024 · 10 May (M)", r"The value of $\left(1+\cos\dfrac{\pi}{8}\right)\left(1+\cos\dfrac{3\pi}{8}\right)\left(1+\cos\dfrac{5\pi}{8}\right)\left(1+\cos\dfrac{7\pi}{8}\right)$ is",
  r"$\dfrac18$", [r"$\dfrac14$", r"$\dfrac12$", r"$\dfrac1{16}$"],
  [r"$\cos\dfrac{7\pi}{8}=-\cos\dfrac{\pi}{8}$ and $\cos\dfrac{5\pi}{8}=-\cos\dfrac{3\pi}{8}$.",
   r"Pair them: $\left(1-\cos^2\dfrac{\pi}{8}\right)\left(1-\cos^2\dfrac{3\pi}{8}\right)=\sin^2\dfrac{\pi}{8}\sin^2\dfrac{3\pi}{8}$.",
   r"$\sin\dfrac{3\pi}{8}=\cos\dfrac{\pi}{8}$, so this is $\left(\sin\dfrac{\pi}{8}\cos\dfrac{\pi}{8}\right)^2=\left(\dfrac12\sin\dfrac{\pi}{4}\right)^2=\dfrac14\cdot\dfrac12$.",
   r"<b>Answer:</b> $\dfrac18$."]),
 ("MHT-CET 2025 · 25 Apr (E)", r"$\cos^4\dfrac{\pi}{8}+\cos^4\dfrac{3\pi}{8}+\cos^4\dfrac{5\pi}{8}+\cos^4\dfrac{7\pi}{8}=$",
  r"$\dfrac32$", [r"$\dfrac12$", r"$1$", r"$2$"],
  [r"$\cos\dfrac{7\pi}{8}=-\cos\dfrac{\pi}{8}$, $\cos\dfrac{5\pi}{8}=-\cos\dfrac{3\pi}{8}$, and 4th powers remove the minus signs.",
   r"Also $\cos\dfrac{3\pi}{8}=\sin\dfrac{\pi}{8}$, so the sum $=2\left(\cos^4\dfrac{\pi}{8}+\sin^4\dfrac{\pi}{8}\right)$.",
   r"$\cos^4x+\sin^4x=1-\dfrac12\sin^22x=1-\dfrac12\cdot\dfrac12=\dfrac34$ with $2x=\dfrac{\pi}{4}$.",
   r"<b>Answer:</b> $2\times\dfrac34=\dfrac32$."]),
 ("MHT-CET 2026 · 16 Apr (E)", r"The value of $\cos(60^\circ-A)\cdot\cos A\cdot\cos(60^\circ+A)$ is",
  r"$\dfrac14\cos3A$", [r"$\dfrac14\sin3A$", r"$\cos3A$", r"$\dfrac12\cos3A$"],
  [r"$\cos(60^\circ-A)\cos(60^\circ+A)=\cos^260^\circ-\sin^2A=\dfrac14-\sin^2A$.",
   r"Multiply by $\cos A$: $\cos A\left(\dfrac14-1+\cos^2A\right)=\cos^3A-\dfrac34\cos A$.",
   r"$=\dfrac14(4\cos^3A-3\cos A)=\dfrac14\cos3A$.",
   r"<b>Answer:</b> $\dfrac14\cos3A$."]),
 ("MHT-CET 2025 · 21 Apr (E)", r"The value of $\tan20^\circ\tan80^\circ\cot50^\circ$ is",
  r"$\sqrt3$", [r"$\dfrac1{\sqrt3}$", r"$1$", r"$-\sqrt3$"],
  [r"$\cot50^\circ=\tan40^\circ$, so the expression is $\tan20^\circ\tan40^\circ\tan80^\circ$.",
   r"Use $\tan(60^\circ-A)\tan A\tan(60^\circ+A)=\tan3A$ with $A=20^\circ$.",
   r"It equals $\tan60^\circ$.",
   r"<b>Answer:</b> $\sqrt3$."]),
 ("MHT-CET 2020 · 15 Oct (E)", r"For $0<\theta<\dfrac{\pi}{4}$, $\sqrt{2+\sqrt{2+2\cos4\theta}}=$",
  r"$2\cos\theta$", [r"$2\sin\theta$", r"$2\cos2\theta$", r"$\cos\theta$"],
  [r"Inner part: $2+2\cos4\theta=2(1+\cos4\theta)=4\cos^22\theta$, so its root is $2\cos2\theta$.",
   r"Now $2+2\cos2\theta=4\cos^2\theta$.",
   r"Its root is $2\cos\theta$ ($\cos\theta>0$ here).",
   r"<b>Answer:</b> $2\cos\theta$."]),
], tip=r"Learn the families: $1\pm\cos A$ → half angles; $\sin^4+\cos^4=1-\dfrac12\sin^22A$; product of $\cos(60^\circ\pm A)\cos A$ → $\dfrac14\cos3A$.")

topic(T, "factorization", "Factorization Formulae",
r"""<h4>Sum → product</h4>
<p>$\sin C+\sin D=2\sin\dfrac{C+D}{2}\cos\dfrac{C-D}{2}$, $\quad\sin C-\sin D=2\cos\dfrac{C+D}{2}\sin\dfrac{C-D}{2}$<br>
$\cos C+\cos D=2\cos\dfrac{C+D}{2}\cos\dfrac{C-D}{2}$, $\quad\cos C-\cos D=-2\sin\dfrac{C+D}{2}\sin\dfrac{C-D}{2}$</p>
<h4>Product → sum</h4>
<p>$2\sin A\cos B=\sin(A+B)+\sin(A-B)$, $\quad2\cos A\cos B=\cos(A+B)+\cos(A-B)$, $\quad2\sin A\sin B=\cos(A-B)-\cos(A+B)$</p>
<h4>Ratio trick</h4>
<p>If $\dfrac{\sin\alpha}{\sin\beta}=\dfrac pq$, then $\dfrac{\tan\frac{\alpha+\beta}{2}}{\tan\frac{\alpha-\beta}{2}}=\dfrac{p+q}{p-q}$ (componendo–dividendo).</p>""",
[["sin C + sin D", r"2\sin\dfrac{C+D}{2}\cos\dfrac{C-D}{2}"], ["cos C + cos D", r"2\cos\dfrac{C+D}{2}\cos\dfrac{C-D}{2}"], ["cos C − cos D", r"-2\sin\dfrac{C+D}{2}\sin\dfrac{C-D}{2}"],
 ["2 cos A cos B", r"\cos(A+B)+\cos(A-B)"], ["2 sin A sin B", r"\cos(A-B)-\cos(A+B)"]],
[
 ("MHT-CET 2026 · 13 May (E)", r"The value of the expression $\tan9^\circ-\tan27^\circ-\tan63^\circ+\tan81^\circ$ is",
  r"$4$", [r"$2$", r"$0$", r"$\sqrt3$"],
  [r"Regroup: $(\tan9^\circ+\tan81^\circ)-(\tan27^\circ+\tan63^\circ)$; note $\tan81^\circ=\cot9^\circ$ and $\tan63^\circ=\cot27^\circ$.",
   r"$\tan x+\cot x=\dfrac{1}{\sin x\cos x}=\dfrac{2}{\sin2x}$. So we get $\dfrac{2}{\sin18^\circ}-\dfrac{2}{\sin54^\circ}$.",
   r"$\sin18^\circ=\dfrac{\sqrt5-1}{4}$, $\sin54^\circ=\cos36^\circ=\dfrac{\sqrt5+1}{4}$: $\ \dfrac{8}{\sqrt5-1}-\dfrac{8}{\sqrt5+1}=\dfrac{8\cdot2}{4}$.",
   r"<b>Answer:</b> $4$."]),
 ("MHT-CET 2023 · 12 May (E)", r"$\cos^248^\circ-\sin^212^\circ=$",
  r"$\dfrac{\sqrt5+1}{8}$", [r"$\dfrac{\sqrt5-1}{8}$", r"$\dfrac{\sqrt5+1}{4}$", r"$\dfrac{\sqrt3+1}{8}$"],
  [r"Use $\cos^2A-\sin^2B=\cos(A+B)\cos(A-B)$.",
   r"$=\cos60^\circ\cos36^\circ$.",
   r"$=\dfrac12\times\dfrac{\sqrt5+1}{4}$.",
   r"<b>Answer:</b> $\dfrac{\sqrt5+1}{8}$."]),
 ("MHT-CET 2020 · 20 Oct (E)", r"$\dfrac{\sin A+\sin7A+\sin13A}{\cos A+\cos7A+\cos13A}=$",
  r"$\tan7A$", [r"$\cot7A$", r"$\tan13A$", r"$\tan6A$"],
  [r"Pair the outer terms: $\sin13A+\sin A=2\sin7A\cos6A$ and $\cos13A+\cos A=2\cos7A\cos6A$.",
   r"Numerator $=\sin7A(2\cos6A+1)$.",
   r"Denominator $=\cos7A(2\cos6A+1)$.",
   r"<b>Answer:</b> the ratio is $\dfrac{\sin7A}{\cos7A}=\tan7A$."]),
 ("MHT-CET 2025 · 19 Apr (M)", r"If $3\sin\alpha=5\sin\beta$, then $\dfrac{\tan\frac{\alpha+\beta}{2}}{\tan\frac{\alpha-\beta}{2}}=$",
  r"$4$", [r"$2$", r"$\dfrac14$", r"$8$"],
  [r"$\dfrac{\sin\alpha}{\sin\beta}=\dfrac53$. Componendo–dividendo: $\dfrac{\sin\alpha+\sin\beta}{\sin\alpha-\sin\beta}=\dfrac{5+3}{5-3}=4$.",
   r"Left side $=\dfrac{2\sin\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}}{2\cos\frac{\alpha+\beta}{2}\sin\frac{\alpha-\beta}{2}}$.",
   r"$=\dfrac{\tan\frac{\alpha+\beta}{2}}{\tan\frac{\alpha-\beta}{2}}$.",
   r"<b>Answer:</b> $4$."]),
 ("MHT-CET 2020 · 13 Oct (M)", r"$\cos x\cdot\cos7x-\cos5x\cdot\cos13x=$",
  r"$\sin12x\sin6x$", [r"$\cos12x\cos6x$", r"$\sin8x\sin4x$", r"$-\sin12x\sin6x$"],
  [r"$\cos x\cos7x=\dfrac12(\cos8x+\cos6x)$ and $\cos5x\cos13x=\dfrac12(\cos18x+\cos8x)$.",
   r"Subtract: $\dfrac12(\cos6x-\cos18x)$.",
   r"$\cos C-\cos D=-2\sin\dfrac{C+D}{2}\sin\dfrac{C-D}{2}$: $\ \dfrac12\cdot(-2)\sin12x\sin(-6x)$.",
   r"<b>Answer:</b> $\sin12x\sin6x$."]),
 ("MHT-CET 2024 · 16 May (E)", r"The value of $\cos20^\circ+2\sin^255^\circ-\sqrt2\sin65^\circ$ is",
  r"$1$", [r"$0$", r"$\sqrt2$", r"$2$"],
  [r"$2\sin^255^\circ=1-\cos110^\circ=1+\sin20^\circ$.",
   r"$\sqrt2\sin65^\circ=\sqrt2\sin(45^\circ+20^\circ)=\cos20^\circ+\sin20^\circ$.",
   r"Expression $=\cos20^\circ+1+\sin20^\circ-\cos20^\circ-\sin20^\circ$.",
   r"<b>Answer:</b> $1$."]),
 ("MHT-CET 2025 · 20 Apr (M)", r"The value of $\sqrt3\cot20^\circ-4\cos20^\circ$ is",
  r"$1$", [r"$-1$", r"$\sqrt3$", r"$0$"],
  [r"$=\dfrac{\sqrt3\cos20^\circ-4\sin20^\circ\cos20^\circ}{\sin20^\circ}=\dfrac{\sqrt3\cos20^\circ-2\sin40^\circ}{\sin20^\circ}$.",
   r"$\sqrt3\cos20^\circ=2\sin60^\circ\cos20^\circ=\sin80^\circ+\sin40^\circ$.",
   r"Numerator $=\sin80^\circ-\sin40^\circ=2\cos60^\circ\sin20^\circ=\sin20^\circ$.",
   r"<b>Answer:</b> $\dfrac{\sin20^\circ}{\sin20^\circ}=1$."]),
], tip=r"For sums like $\sin A+\sin7A+\sin13A$, pair the <b>first and last</b> terms — the middle angle appears as a common factor.")

topic(T, "triangle", "Trigonometric Functions of Angles of a Triangle",
r"""<h4>When $A+B+C=\pi$</h4>
<ul><li>$\tan A+\tan B+\tan C=\tan A\tan B\tan C$.</li>
<li>$\tan\dfrac A2\tan\dfrac B2+\tan\dfrac B2\tan\dfrac C2+\tan\dfrac C2\tan\dfrac A2=1$.</li>
<li>$\sin2A+\sin2B+\sin2C=4\sin A\sin B\sin C$.</li>
<li>$\cos^2A+\cos^2B+\cos^2C=1-2\cos A\cos B\cos C$.</li>
<li>$\sin(A+B)=\sin C$, $\ \cos(A+B)=-\cos C$, $\ \sin\dfrac{A+B}{2}=\cos\dfrac C2$.</li></ul>""",
[["Tan identity", r"\tan A+\tan B+\tan C=\tan A\tan B\tan C"], ["Half-angle identity", r"\sum\tan\dfrac A2\tan\dfrac B2=1"], ["sin 2A sum", r"\sum\sin2A=4\sin A\sin B\sin C"]],
[
 ("MHT-CET 2026 · 14 May (E)", r"In $\Delta ABC$, $\angle C=\dfrac{2\pi}{3}$. Then the value of $\cos^2A+\cos^2B-\cos A\cos B$ is",
  r"$\dfrac34$", [r"$\dfrac32$", r"$\dfrac12$", r"$1$"],
  [r"$A+B=\pi-\dfrac{2\pi}{3}=\dfrac{\pi}{3}$, so $\cos(A+B)=\dfrac12$.",
   r"$\cos^2A+\cos^2B=1+\cos(A+B)\cos(A-B)$ (from $\cos^2A-\sin^2B=\cos(A+B)\cos(A-B)$).",
   r"$\cos A\cos B=\dfrac12[\cos(A+B)+\cos(A-B)]$. Put $\cos(A+B)=\dfrac12$: $\ 1+\dfrac12\cos(A-B)-\dfrac14-\dfrac12\cos(A-B)$.",
   r"<b>Answer:</b> $\dfrac34$ (check with $A=B=30^\circ$: $\dfrac34+\dfrac34-\dfrac34$)."]),
 ("MHT-CET 2020 · 15 Oct (E)", r"If $A+B+C=180^\circ$, then the value of $\tan\dfrac A2\tan\dfrac B2+\tan\dfrac B2\tan\dfrac C2+\tan\dfrac C2\tan\dfrac A2$ is",
  r"$1$", [r"$0$", r"$2$", r"$\tan\dfrac A2\tan\dfrac B2\tan\dfrac C2$"],
  [r"$\dfrac{A+B}{2}=90^\circ-\dfrac C2$, so $\tan\dfrac{A+B}{2}=\cot\dfrac C2=\dfrac{1}{\tan\frac C2}$.",
   r"$\dfrac{\tan\frac A2+\tan\frac B2}{1-\tan\frac A2\tan\frac B2}=\dfrac1{\tan\frac C2}$.",
   r"Cross-multiply: $\tan\dfrac C2\left(\tan\dfrac A2+\tan\dfrac B2\right)=1-\tan\dfrac A2\tan\dfrac B2$.",
   r"<b>Answer:</b> rearranging, the sum equals $1$."]),
 (P, r"In $\Delta ABC$, if $\tan A=1$ and $\tan B=2$, then $\tan C=$",
  r"$3$", [r"$-3$", r"$\dfrac13$", r"$1$"],
  [r"$C=\pi-(A+B)$, so $\tan C=-\tan(A+B)$.",
   r"$\tan(A+B)=\dfrac{1+2}{1-1\cdot2}=\dfrac{3}{-1}=-3$.",
   r"$\tan C=-(-3)$.",
   r"<b>Answer:</b> $3$ (check: $1+2+3=1\cdot2\cdot3$)."]),
], tip=r"In a triangle, always rewrite one angle as $\pi$ minus the other two — then use the compound-angle formulas.")

write(T, "hsc-11-maths-1-ch3-trigonometry-2", "Trigonometry – II")
