#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 2 – Trigonometry I. Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "ratios-signs", "Trigonometric Ratios and their Signs",
r"""<h4>Ratios of any angle</h4>
<p>Take a point $P(x,y)$ on the terminal arm of angle $\theta$, at distance $r=\sqrt{x^2+y^2}$ from the origin. Then
$\sin\theta=\dfrac yr,\ \cos\theta=\dfrac xr,\ \tan\theta=\dfrac yx$, and $\operatorname{cosec}\theta,\ \sec\theta,\ \cot\theta$ are their reciprocals.</p>
<h4>Which ratio is positive? — “All Silver Tea Cups”</h4>
<ul><li><b>Quadrant I</b> ($0$ to $90^\circ$): <b>All</b> ratios positive.</li>
<li><b>Quadrant II</b> ($90^\circ$ to $180^\circ$): only <b>Sin</b> (and cosec) positive.</li>
<li><b>Quadrant III</b> ($180^\circ$ to $270^\circ$): only <b>Tan</b> (and cot) positive.</li>
<li><b>Quadrant IV</b> ($270^\circ$ to $360^\circ$): only <b>Cos</b> (and sec) positive.</li></ul>
<h4>Finding the other ratios from one</h4>
<p>Draw a right triangle with the given ratio, find the third side by Pythagoras, then fix the sign using the quadrant.</p>""",
[["Basic ratios", r"\sin\theta=\dfrac yr,\ \ \cos\theta=\dfrac xr,\ \ \tan\theta=\dfrac yx"], ["Reciprocals", r"\operatorname{cosec}\theta=\dfrac1{\sin\theta},\ \sec\theta=\dfrac1{\cos\theta},\ \cot\theta=\dfrac1{\tan\theta}"],
 ["Range", r"-1\le\sin\theta,\cos\theta\le1"], ["Signs", r"\text{I: all}\quad\text{II: }\sin\quad\text{III: }\tan\quad\text{IV: }\cos"]],
[
 (P, r"If $\tan\theta=2$ and $\theta$ lies in the third quadrant, then $\sin\theta$ is",
  r"$-\dfrac{2}{\sqrt5}$", [r"$\dfrac{2}{\sqrt5}$", r"$-\dfrac{1}{\sqrt5}$", r"$\dfrac{1}{\sqrt5}$"],
  [r"$\tan\theta=\dfrac21$: take opposite side $2$ and adjacent side $1$.",
   r"Hypotenuse $=\sqrt{2^2+1^2}=\sqrt5$, so $|\sin\theta|=\dfrac{2}{\sqrt5}$.",
   r"In the third quadrant only $\tan$ and $\cot$ are positive, so $\sin\theta<0$.",
   r"<b>Answer:</b> $\sin\theta=-\dfrac{2}{\sqrt5}$."]),
 (P, r"If $\sec\theta=\dfrac{13}{12}$ and $\theta$ lies in the fourth quadrant, then $\tan\theta$ is",
  r"$-\dfrac{5}{12}$", [r"$\dfrac{5}{12}$", r"$-\dfrac{12}{5}$", r"$\dfrac{5}{13}$"],
  [r"$\cos\theta=\dfrac{12}{13}$: adjacent $=12$, hypotenuse $=13$.",
   r"Opposite side $=\sqrt{13^2-12^2}=\sqrt{25}=5$, so $|\tan\theta|=\dfrac{5}{12}$.",
   r"In the fourth quadrant only $\cos$ and $\sec$ are positive, so $\tan\theta<0$.",
   r"<b>Answer:</b> $\tan\theta=-\dfrac{5}{12}$."]),
 (P, r"The terminal arm of an angle $\theta$ passes through $(-3,4)$. Then $\cos\theta+\sin\theta$ is",
  r"$\dfrac15$", [r"$-\dfrac15$", r"$\dfrac75$", r"$-\dfrac75$"],
  [r"$x=-3$, $y=4$, so $r=\sqrt{9+16}=5$.",
   r"$\cos\theta=\dfrac xr=-\dfrac35$ and $\sin\theta=\dfrac yr=\dfrac45$.",
   r"Add: $-\dfrac35+\dfrac45=\dfrac15$.",
   r"<b>Answer:</b> $\dfrac15$."]),
], tip=r"Get the size of the ratio from a right triangle first; decide the sign <b>last</b>, from the quadrant.")

topic(T, "identities", "Fundamental Identities",
r"""<h4>The three Pythagorean identities</h4>
<p>$\sin^2\theta+\cos^2\theta=1,\qquad 1+\tan^2\theta=\sec^2\theta,\qquad 1+\cot^2\theta=\operatorname{cosec}^2\theta$.</p>
<h4>Two very useful tricks</h4>
<ul><li>$\sec\theta+\tan\theta=k\ \Rightarrow\ \sec\theta-\tan\theta=\dfrac1k$ (because their product is $\sec^2\theta-\tan^2\theta=1$).</li>
<li>$\operatorname{cosec}\theta+\cot\theta=k\ \Rightarrow\ \operatorname{cosec}\theta-\cot\theta=\dfrac1k$.</li>
<li>If $t+\dfrac1t=k$ then $t^2+\dfrac1{t^2}=k^2-2$ — square again for the 4th powers.</li></ul>""",
[["Pythagorean identities", r"\sin^2\theta+\cos^2\theta=1"], ["", r"\sec^2\theta-\tan^2\theta=1"], ["", r"\operatorname{cosec}^2\theta-\cot^2\theta=1"],
 ["Pair trick", r"(\sec\theta+\tan\theta)(\sec\theta-\tan\theta)=1"]],
[
 ("MHT-CET 2020 · 14 Oct (M)", r"If $\operatorname{cosec}\theta+\cot\theta=5$, then $\sin\theta=$",
  r"$\dfrac{5}{13}$", [r"$\dfrac{12}{13}$", r"$\dfrac{13}{5}$", r"$\dfrac{5}{12}$"],
  [r"Since $\operatorname{cosec}^2\theta-\cot^2\theta=1$, we get $\operatorname{cosec}\theta-\cot\theta=\dfrac15$.",
   r"Add the two equations: $2\operatorname{cosec}\theta=5+\dfrac15=\dfrac{26}{5}$.",
   r"So $\operatorname{cosec}\theta=\dfrac{13}{5}$.",
   r"<b>Answer:</b> $\sin\theta=\dfrac{5}{13}$."]),
 ("MHT-CET 2020 · 20 Oct (M)", r"If $\tan\theta+\cot\theta=4$, then $\tan^4\theta+\cot^4\theta=$",
  r"$194$", [r"$196$", r"$256$", r"$14$"],
  [r"Let $t=\tan\theta$, so $t+\dfrac1t=4$.",
   r"Square: $t^2+\dfrac1{t^2}=4^2-2=14$.",
   r"Square again: $t^4+\dfrac1{t^4}=14^2-2=196-2$.",
   r"<b>Answer:</b> $194$."]),
 ("MHT-CET 2020 · 15 Oct (E)", r"If $\sin x+\sin^2x=1$, then $\cos^8x+2\cos^6x+\cos^4x=$",
  r"$1$", [r"$0$", r"$2$", r"$-1$"],
  [r"From $\sin x+\sin^2x=1$: $\sin x=1-\sin^2x=\cos^2x$.",
   r"The expression is $\cos^4x(\cos^4x+2\cos^2x+1)=\left[\cos^2x(\cos^2x+1)\right]^2=(\cos^4x+\cos^2x)^2$.",
   r"Put $\cos^2x=\sin x$: $\cos^4x+\cos^2x=\sin^2x+\sin x=1$.",
   r"<b>Answer:</b> $1^2=1$."]),
 ("MHT-CET 2020 · 15 Oct (M)", r"If $x=3\sin\theta$, $y=3\cos\theta\cos\phi$ and $z=3\cos\theta\sin\phi$, then $x^2+y^2+z^2=$",
  r"$9$", [r"$3$", r"$27$", r"$1$"],
  [r"$y^2+z^2=9\cos^2\theta(\cos^2\phi+\sin^2\phi)=9\cos^2\theta$.",
   r"$x^2=9\sin^2\theta$.",
   r"$x^2+y^2+z^2=9(\sin^2\theta+\cos^2\theta)=9\times1$.",
   r"<b>Answer:</b> $9$."]),
 ("MHT-CET 2020 · 12 Oct (E)", r"$\sec^2\theta-\tan^2\theta$ is equal to",
  r"$1$", [r"$0$", r"$-1$", r"$\sec\theta+\tan\theta$"],
  [r"Start from $\sin^2\theta+\cos^2\theta=1$.",
   r"Divide every term by $\cos^2\theta$: $\tan^2\theta+1=\sec^2\theta$.",
   r"Rearrange: $\sec^2\theta-\tan^2\theta=1$.",
   r"<b>Answer:</b> $1$."]),
 (P, r"If $\sec\theta+\tan\theta=3$ with $0<\theta<\dfrac{\pi}{2}$, then $\sin\theta=$",
  r"$\dfrac45$", [r"$\dfrac35$", r"$\dfrac53$", r"$\dfrac34$"],
  [r"$\sec\theta-\tan\theta=\dfrac13$ (product of the pair is 1).",
   r"Adding: $2\sec\theta=\dfrac{10}{3}\Rightarrow\sec\theta=\dfrac53$. Subtracting: $2\tan\theta=\dfrac83\Rightarrow\tan\theta=\dfrac43$.",
   r"$\sin\theta=\tan\theta\cdot\cos\theta=\dfrac43\times\dfrac35$.",
   r"<b>Answer:</b> $\dfrac45$."]),
], tip=r"Whenever you see $\sec\theta\pm\tan\theta$ or $\operatorname{cosec}\theta\pm\cot\theta$, use the pair trick — product $=1$.")

topic(T, "allied", "Values of Any Angle (Allied Angles)",
r"""<h4>Reduce any angle in 3 steps</h4>
<ol><li>Remove full turns: subtract multiples of $360^\circ$ ($2\pi$).</li>
<li>Write the angle as $180^\circ\pm\theta$ or $360^\circ-\theta$ (ratio <b>stays the same</b>), or $90^\circ\pm\theta$ / $270^\circ\pm\theta$ (ratio <b>changes</b>: sin↔cos, tan↔cot, sec↔cosec).</li>
<li>Put the sign of the original ratio in that quadrant (ASTC).</li></ol>
<h4>Standard values</h4>
<p>$\sin30^\circ=\dfrac12,\ \sin45^\circ=\dfrac1{\sqrt2},\ \sin60^\circ=\dfrac{\sqrt3}{2}$; $\ \tan30^\circ=\dfrac1{\sqrt3},\ \tan60^\circ=\sqrt3$. Also $\sin(-\theta)=-\sin\theta$, $\cos(-\theta)=\cos\theta$.</p>""",
[["Negative angle", r"\sin(-\theta)=-\sin\theta,\ \ \cos(-\theta)=\cos\theta"], ["Supplement", r"\sin(180^\circ-\theta)=\sin\theta,\ \cos(180^\circ-\theta)=-\cos\theta"],
 ["Complement", r"\sin(90^\circ-\theta)=\cos\theta,\ \tan(90^\circ-\theta)=\cot\theta"], ["Period of tan", r"\tan(\theta+n\pi)=\tan\theta"]],
[
 ("MHT-CET 2020 · 15 Oct (M)", r"$\sin690^\circ\times\sec240^\circ=$",
  r"$1$", [r"$-1$", r"$\dfrac12$", r"$-\dfrac12$"],
  [r"$690^\circ=720^\circ-30^\circ$, so $\sin690^\circ=\sin(-30^\circ)=-\dfrac12$.",
   r"$240^\circ=180^\circ+60^\circ$ is in Q-III, where $\cos$ is negative: $\cos240^\circ=-\dfrac12$, so $\sec240^\circ=-2$.",
   r"Multiply: $\left(-\dfrac12\right)(-2)=1$.",
   r"<b>Answer:</b> $1$."]),
 ("MHT-CET 2026 · 11 Apr (M)", r"The value of the expression $\tan(x+9\pi)$ is equal to",
  r"$\tan x$", [r"$-\tan x$", r"$\cot x$", r"$-\cot x$"],
  [r"$\tan$ repeats after every $\pi$: $\tan(\theta+\pi)=\tan\theta$.",
   r"$9\pi$ is just 9 such periods.",
   r"So $\tan(x+9\pi)=\tan x$.",
   r"<b>Answer:</b> $\tan x$."]),
 ("MHT-CET 2020 · 12 Oct (M)", r"$\tan1^\circ\times\tan2^\circ\times\tan3^\circ\times\cdots\times\tan89^\circ=$",
  r"$1$", [r"$0$", r"$\sqrt3$", r"$\dfrac{1}{\sqrt3}$"],
  [r"Pair angles that add to $90^\circ$: $\tan89^\circ=\tan(90^\circ-1^\circ)=\cot1^\circ$.",
   r"So $\tan1^\circ\tan89^\circ=\tan1^\circ\cot1^\circ=1$; the same for $(2^\circ,88^\circ),\ldots,(44^\circ,46^\circ)$.",
   r"The middle term left alone is $\tan45^\circ=1$.",
   r"<b>Answer:</b> the product is $1$."]),
 (P, r"The value of $\cos\left(-\dfrac{17\pi}{3}\right)$ is",
  r"$\dfrac12$", [r"$-\dfrac12$", r"$\dfrac{\sqrt3}{2}$", r"$-\dfrac{\sqrt3}{2}$"],
  [r"$\cos(-\theta)=\cos\theta$, so we need $\cos\dfrac{17\pi}{3}$.",
   r"$\dfrac{17\pi}{3}=6\pi-\dfrac{\pi}{3}$; remove the full turns ($6\pi$): $\cos\left(-\dfrac{\pi}{3}\right)$.",
   r"$\cos\left(-\dfrac{\pi}{3}\right)=\cos\dfrac{\pi}{3}=\dfrac12$.",
   r"<b>Answer:</b> $\dfrac12$."]),
], tip=r"$180^\circ\pm\theta$ and $360^\circ-\theta$ keep the ratio; $90^\circ\pm\theta$ and $270^\circ\pm\theta$ switch it (sin↔cos).")

topic(T, "polar-period", "Polar Co-ordinates and Periodicity",
r"""<h4>Polar co-ordinates</h4>
<p>A point $(x,y)$ can also be written as $(r,\theta)$ where $x=r\cos\theta,\ y=r\sin\theta$, $r=\sqrt{x^2+y^2}$ and $\tan\theta=\dfrac yx$ (choose $\theta$ in the correct quadrant).</p>
<h4>Periods</h4>
<ul><li>$\sin x,\ \cos x,\ \sec x,\ \operatorname{cosec}x$: period $2\pi$. $\ \tan x,\ \cot x$: period $\pi$.</li>
<li>$\sin(ax+b)$ has period $\dfrac{2\pi}{|a|}$; $\tan(ax+b)$ has period $\dfrac{\pi}{|a|}$.</li>
<li>$|\sin x|$, $\sin^2x$, $|\cos x|$ have period $\pi$.</li></ul>""",
[["Cartesian → polar", r"r=\sqrt{x^2+y^2},\ \ \tan\theta=\dfrac yx"], ["Polar → Cartesian", r"x=r\cos\theta,\ y=r\sin\theta"], ["Period", r"\sin(ax+b):\ \dfrac{2\pi}{|a|},\quad\tan(ax+b):\ \dfrac{\pi}{|a|}"]],
[
 (P, r"The polar co-ordinates of the point whose Cartesian co-ordinates are $(-1,\sqrt3)$ are",
  r"$\left(2,\dfrac{2\pi}{3}\right)$", [r"$\left(2,\dfrac{\pi}{3}\right)$", r"$\left(2,\dfrac{5\pi}{6}\right)$", r"$\left(\sqrt2,\dfrac{2\pi}{3}\right)$"],
  [r"$r=\sqrt{(-1)^2+(\sqrt3)^2}=\sqrt4=2$.",
   r"$\cos\theta=-\dfrac12$ and $\sin\theta=\dfrac{\sqrt3}{2}$, so $\theta$ is in Q-II.",
   r"The Q-II angle with these values is $\pi-\dfrac{\pi}{3}=\dfrac{2\pi}{3}$.",
   r"<b>Answer:</b> $\left(2,\dfrac{2\pi}{3}\right)$."]),
 (P, r"The period of $f(x)=\sin\left(\dfrac{2x}{3}+\dfrac{\pi}{4}\right)$ is",
  r"$3\pi$", [r"$\dfrac{3\pi}{2}$", r"$\dfrac{4\pi}{3}$", r"$6\pi$"],
  [r"For $\sin(ax+b)$ the period is $\dfrac{2\pi}{|a|}$.",
   r"Here $a=\dfrac23$ (the $+\dfrac{\pi}{4}$ does not change the period).",
   r"Period $=2\pi\div\dfrac23=2\pi\times\dfrac32=3\pi$.",
   r"<b>Answer:</b> $3\pi$."]),
 (P, r"The maximum value of $5+3\cos\theta$ is",
  r"$8$", [r"$5$", r"$2$", r"$3$"],
  [r"$\cos\theta$ always lies between $-1$ and $1$.",
   r"So $3\cos\theta$ lies between $-3$ and $3$.",
   r"Add 5: $5+3\cos\theta$ lies between $2$ and $8$.",
   r"<b>Answer:</b> maximum $=8$."]),
], tip=r"$\sin^2x$, $|\sin x|$ and $\tan x$ all have period $\pi$ — not $2\pi$.")

write(T, "hsc-11-maths-1-ch2-trigonometry-1", "Trigonometry – I")
