#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 5 – Straight Line (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "slope", "Slope, Locus and Section Formula",
r"""<h4>Slope (gradient)</h4>
<ul><li>Through $(x_1,y_1)$ and $(x_2,y_2)$: $m=\dfrac{y_2-y_1}{x_2-x_1}$. If the line makes angle $\theta$ with the X-axis, $m=\tan\theta$.</li>
<li><b>Parallel</b> lines: $m_1=m_2$. <b>Perpendicular</b> lines: $m_1m_2=-1$.</li>
<li>Slope of $ax+by+c=0$ is $-\dfrac ab$.</li></ul>
<h4>Section formula &amp; midpoint</h4>
<p>The point dividing $AB$ in ratio $m:n$ internally is $\left(\dfrac{mx_2+nx_1}{m+n},\dfrac{my_2+ny_1}{m+n}\right)$. Midpoint: $\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)$.</p>""",
[["Slope", r"m=\dfrac{y_2-y_1}{x_2-x_1}=\tan\theta"], ["Slope of ax+by+c=0", r"m=-\dfrac ab"], ["Perpendicular", r"m_1m_2=-1"], ["Section formula", r"\left(\dfrac{mx_2+nx_1}{m+n},\ \dfrac{my_2+ny_1}{m+n}\right)"]],
[
 ("MHT-CET 2022 · 5 Aug (E)", r"If the line through the points $(-2,6)$ and $(4,8)$ is perpendicular to the line through the points $(8,12)$ and $(x,24)$, then $x=$",
  r"$4$", [r"$-4$", r"$12$", r"$2$"],
  [r"Slope of the first line $=\dfrac{8-6}{4-(-2)}=\dfrac26=\dfrac13$.",
   r"Perpendicular ⇒ slope of the second line $=-3$.",
   r"$\dfrac{24-12}{x-8}=-3\Rightarrow x-8=-4$.",
   r"<b>Answer:</b> $x=4$."]),
 (P, r"The point dividing the join of $A(2,-3)$ and $B(8,9)$ internally in the ratio $1:2$ is",
  r"$(4,1)$", [r"$(6,5)$", r"$(5,3)$", r"$(4,-1)$"],
  [r"Section formula with $m:n=1:2$.",
   r"$x=\dfrac{1\cdot8+2\cdot2}{3}=\dfrac{12}{3}=4$.",
   r"$y=\dfrac{1\cdot9+2(-3)}{3}=\dfrac{3}{3}=1$.",
   r"<b>Answer:</b> $(4,1)$."]),
 (P, r"The locus of a point that is equidistant from $A(1,2)$ and $B(3,4)$ is",
  r"$x+y-5=0$", [r"$x-y+1=0$", r"$x+y-3=0$", r"$2x+y-6=0$"],
  [r"Let $P(x,y)$ with $PA^2=PB^2$: $(x-1)^2+(y-2)^2=(x-3)^2+(y-4)^2$.",
   r"Expand and cancel $x^2,y^2$: $-2x+1-4y+4=-6x+9-8y+16$.",
   r"$4x+4y=20$.",
   r"<b>Answer:</b> $x+y-5=0$ (the perpendicular bisector of $AB$)."]),
], tip=r"Perpendicular slopes multiply to $-1$: flip the fraction and change the sign.")

topic(T, "forms", "Equations of a Line in Different Forms",
r"""<ul><li><b>Slope–point:</b> $y-y_1=m(x-x_1)$.</li>
<li><b>Two-point:</b> $\dfrac{y-y_1}{y_2-y_1}=\dfrac{x-x_1}{x_2-x_1}$.</li>
<li><b>Slope–intercept:</b> $y=mx+c$.</li>
<li><b>Intercept form:</b> $\dfrac xa+\dfrac yb=1$ (cuts the axes at $(a,0)$ and $(0,b)$). Area with the axes $=\dfrac12|ab|$.</li>
<li><b>Normal form:</b> $x\cos\alpha+y\sin\alpha=p$, where $p$ is the perpendicular distance from the origin and $\alpha$ the angle that perpendicular makes with the X-axis.</li></ul>
<h4>Useful facts</h4>
<ul><li>If $(h,k)$ is the midpoint of the part of a line between the axes, the line is $\dfrac xh+\dfrac yk=2$.</li>
<li>A line through $(h,k)$ makes the <b>least</b> triangle area with the axes when $(h,k)$ is that midpoint; least area $=2hk$.</li></ul>""",
[["Slope–point", r"y-y_1=m(x-x_1)"], ["Intercept form", r"\dfrac xa+\dfrac yb=1"], ["Normal form", r"x\cos\alpha+y\sin\alpha=p"], ["Midpoint (h,k) between axes", r"\dfrac xh+\dfrac yk=2"]],
[
 ("MHT-CET 2026 · 19 May (E)", r"The equation of the line $\sqrt3x+y+4=0$ in the normal form is",
  r"$x\cos210^\circ+y\sin210^\circ=2$", [r"$x\cos30^\circ+y\sin30^\circ=2$", r"$x\cos210^\circ+y\sin210^\circ=4$", r"$x\cos150^\circ+y\sin150^\circ=2$"],
  [r"Make the constant positive on the right: $-\sqrt3x-y=4$.",
   r"Divide by $\sqrt{(\sqrt3)^2+1^2}=2$: $-\dfrac{\sqrt3}{2}x-\dfrac12y=2$.",
   r"$\cos\alpha=-\dfrac{\sqrt3}{2}$, $\sin\alpha=-\dfrac12$ ⇒ $\alpha=210^\circ$ (Q-III).",
   r"<b>Answer:</b> $x\cos210^\circ+y\sin210^\circ=2$."]),
 ("MHT-CET 2026 · 14 May (M)", r"If $P(a,b)$ is the midpoint of a line segment intercepted between the co-ordinate axes, then the equation of the line is",
  r"$\dfrac xa+\dfrac yb=2$", [r"$\dfrac xa+\dfrac yb=1$", r"$ax+by=2$", r"$\dfrac xb+\dfrac ya=2$"],
  [r"Let the line cut the axes at $(h,0)$ and $(0,k)$; its midpoint is $\left(\dfrac h2,\dfrac k2\right)$.",
   r"So $\dfrac h2=a$ and $\dfrac k2=b$, i.e. $h=2a$, $k=2b$.",
   r"Intercept form: $\dfrac{x}{2a}+\dfrac{y}{2b}=1$.",
   r"<b>Answer:</b> $\dfrac xa+\dfrac yb=2$."]),
 ("MHT-CET 2026 · 13 May (M)", r"A straight line passes through the point $(3,3)$ and intersects the positive co-ordinate axes. The minimum area of the triangle so formed with the axes is",
  r"$18$ sq. units", [r"$9$ sq. units", r"$36$ sq. units", r"$12$ sq. units"],
  [r"Line: $\dfrac xa+\dfrac yb=1$ through $(3,3)$: $\dfrac3a+\dfrac3b=1$. Area $=\dfrac12ab$.",
   r"By AM ≥ GM: $1=\dfrac3a+\dfrac3b\ge2\sqrt{\dfrac{9}{ab}}\Rightarrow ab\ge36$.",
   r"Equality when $\dfrac3a=\dfrac3b=\dfrac12$, i.e. $a=b=6$ ($(3,3)$ is the midpoint).",
   r"<b>Answer:</b> minimum area $=\dfrac12\times36=18$ sq. units."]),
 ("MHT-CET 2026 · 20 Apr (E)", r"A straight line makes equal negative intercepts on the co-ordinate axes. If the perpendicular distance from the origin to the line is $4$ units, then the equation of the line is",
  r"$x+y+4\sqrt2=0$", [r"$x+y-4\sqrt2=0$", r"$x+y+4=0$", r"$x-y+4\sqrt2=0$"],
  [r"Equal intercepts $-a$ and $-a$: $\dfrac{x}{-a}+\dfrac{y}{-a}=1\Rightarrow x+y+a=0$ ($a>0$).",
   r"Distance from origin $=\dfrac{|a|}{\sqrt{1+1}}=\dfrac a{\sqrt2}=4$.",
   r"So $a=4\sqrt2$.",
   r"<b>Answer:</b> $x+y+4\sqrt2=0$."]),
 ("MHT-CET 2024 · 10 May (E)", r"If the length of the perpendicular to a line from the origin is $2\sqrt2$ units and this perpendicular makes an angle of $135^\circ$ with the X-axis, then the equation of the line is",
  r"$x-y+4=0$", [r"$x+y-4=0$", r"$x-y-4=0$", r"$x+y+4=0$"],
  [r"Normal form $x\cos\alpha+y\sin\alpha=p$ with $\alpha=135^\circ$, $p=2\sqrt2$.",
   r"$\cos135^\circ=-\dfrac1{\sqrt2}$, $\sin135^\circ=\dfrac1{\sqrt2}$.",
   r"$-\dfrac x{\sqrt2}+\dfrac y{\sqrt2}=2\sqrt2\Rightarrow-x+y=4$.",
   r"<b>Answer:</b> $x-y+4=0$."]),
 ("MHT-CET 2022 · 8 Aug (M)", r"If $N(3,4)$ is the foot of the perpendicular drawn from the origin to a line, then the equation of the line is",
  r"$3x+4y=25$", [r"$4x-3y=0$", r"$3x+4y=7$", r"$4x+3y=24$"],
  [r"$ON$ has slope $\dfrac43$, so the line (perpendicular to $ON$) has slope $-\dfrac34$.",
   r"It passes through $N(3,4)$: $y-4=-\dfrac34(x-3)$.",
   r"$4y-16=-3x+9\Rightarrow3x+4y=25$.",
   r"<b>Answer:</b> $3x+4y=25$."]),
 ("MHT-CET 2012", r"If $2a+b+3c=0$, then the line $ax+by+c=0$ always passes through the point",
  r"$\left(\dfrac23,\dfrac13\right)$", [r"$\left(\dfrac13,\dfrac23\right)$", r"$(2,1)$", r"$(2,3)$"],
  [r"Divide $2a+b+3c=0$ by 3: $a\cdot\dfrac23+b\cdot\dfrac13+c=0$.",
   r"Compare with $ax+by+c=0$.",
   r"The line is satisfied by $x=\dfrac23$, $y=\dfrac13$ for every $a,b,c$.",
   r"<b>Answer:</b> $\left(\dfrac23,\dfrac13\right)$."]),
], tip=r"For the normal form, divide by $\sqrt{a^2+b^2}$ and make the constant on the right <b>positive</b> first.")

topic(T, "distance", "Distance of a Point from a Line",
r"""<ul><li>Distance of $(x_1,y_1)$ from $ax+by+c=0$: $\ d=\dfrac{|ax_1+by_1+c|}{\sqrt{a^2+b^2}}$.</li>
<li>Distance between parallel lines $ax+by+c_1=0$ and $ax+by+c_2=0$: $\ d=\dfrac{|c_1-c_2|}{\sqrt{a^2+b^2}}$ (make the $x,y$ coefficients equal first).</li>
<li>Foot of perpendicular from $(x_1,y_1)$: $\dfrac{x-x_1}{a}=\dfrac{y-y_1}{b}=-\dfrac{ax_1+by_1+c}{a^2+b^2}$.</li></ul>""",
[["Point–line distance", r"d=\dfrac{|ax_1+by_1+c|}{\sqrt{a^2+b^2}}"], ["Parallel lines", r"d=\dfrac{|c_1-c_2|}{\sqrt{a^2+b^2}}"], ["Foot of perpendicular", r"\dfrac{x-x_1}{a}=\dfrac{y-y_1}{b}=-\dfrac{ax_1+by_1+c}{a^2+b^2}"]],
[
 ("MHT-CET 2020 · 14 Oct (M)", r"The length of the perpendicular from the point $P(a,b)$ to the line $\dfrac xa+\dfrac yb=1$ is",
  r"$\dfrac{ab}{\sqrt{a^2+b^2}}$", [r"$\dfrac{a^2b^2}{\sqrt{a^2+b^2}}$", r"$\sqrt{a^2+b^2}$", r"$\dfrac{a+b}{\sqrt{a^2+b^2}}$"],
  [r"Write the line as $bx+ay-ab=0$.",
   r"$d=\dfrac{|b\cdot a+a\cdot b-ab|}{\sqrt{b^2+a^2}}$.",
   r"Numerator $=|ab|$.",
   r"<b>Answer:</b> $\dfrac{ab}{\sqrt{a^2+b^2}}$ (for $a,b>0$)."]),
 (P, r"The distance between the parallel lines $3x+4y=9$ and $6x+8y=15$ is",
  r"$\dfrac{3}{10}$", [r"$\dfrac35$", r"$\dfrac{6}{5}$", r"$\dfrac{3}{2}$"],
  [r"Make the coefficients equal: the second line is $3x+4y=\dfrac{15}{2}$.",
   r"$d=\dfrac{\left|9-\frac{15}{2}\right|}{\sqrt{3^2+4^2}}$.",
   r"$=\dfrac{3/2}{5}$.",
   r"<b>Answer:</b> $\dfrac{3}{10}$."]),
 (P, r"The foot of the perpendicular from $(2,3)$ to the line $x+y-11=0$ is",
  r"$(5,6)$", [r"$(6,5)$", r"$(4,7)$", r"$(3,8)$"],
  [r"$\dfrac{x-2}{1}=\dfrac{y-3}{1}=-\dfrac{2+3-11}{1+1}$.",
   r"Right side $=-\dfrac{-6}{2}=3$.",
   r"$x=2+3=5$, $y=3+3=6$.",
   r"<b>Answer:</b> $(5,6)$ (check: $5+6-11=0$)."]),
], tip=r"Before using the parallel-lines formula, make sure both equations have the <b>same</b> $a$ and $b$.")

topic(T, "angle-family", "Angle between Lines, Concurrency and Family of Lines",
r"""<ul><li>Acute angle between lines with slopes $m_1,m_2$: $\tan\theta=\left|\dfrac{m_1-m_2}{1+m_1m_2}\right|$.</li>
<li>Three lines are concurrent if $\begin{vmatrix}a_1&b_1&c_1\\a_2&b_2&c_2\\a_3&b_3&c_3\end{vmatrix}=0$.</li>
<li>Any line through the intersection of $L_1=0$ and $L_2=0$: $L_1+\lambda L_2=0$.</li>
<li>Diagonals of a square or rhombus are perpendicular and bisect each other.</li></ul>""",
[["Angle between lines", r"\tan\theta=\left|\dfrac{m_1-m_2}{1+m_1m_2}\right|"], ["Family through intersection", r"L_1+\lambda L_2=0"], ["Concurrency", r"\det\begin{bmatrix}a_i&b_i&c_i\end{bmatrix}=0"]],
[
 ("MHT-CET 2025 · 26 Apr (E)", r"The acute angle between the line $4x-2y+13=0$ and the line which makes equal intercepts with the co-ordinate axes is",
  r"$\tan^{-1}3$", [r"$\tan^{-1}\dfrac13$", r"$\dfrac{\pi}{4}$", r"$\tan^{-1}2$"],
  [r"Equal intercepts ⇒ $x+y=a$, slope $m_1=-1$. Given line: slope $m_2=-\dfrac{4}{-2}=2$.",
   r"$\tan\theta=\left|\dfrac{2-(-1)}{1+2(-1)}\right|=\left|\dfrac{3}{-1}\right|$.",
   r"$\tan\theta=3$.",
   r"<b>Answer:</b> $\theta=\tan^{-1}3$."]),
 ("MHT-CET 2019 · 3 May (M)", r"The acute angle between the lines $x-3=0$ and $x+y=19$ is",
  r"$\dfrac{\pi}{4}$", [r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{6}$", r"$\dfrac{\pi}{2}$"],
  [r"$x=3$ is a vertical line (angle $90^\circ$ with the X-axis).",
   r"$x+y=19$ has slope $-1$, so it makes $135^\circ$ with the X-axis.",
   r"Angle between them $=135^\circ-90^\circ=45^\circ$.",
   r"<b>Answer:</b> $\dfrac{\pi}{4}$."]),
 ("MHT-CET 2022 · 7 Aug (E)", r"If the lines $4x+3y-1=0$, $x-y+5=0$ and $kx+5y-3=0$ are concurrent, then $k=$",
  r"$6$", [r"$-6$", r"$4$", r"$5$"],
  [r"Solve the first two: from $x-y+5=0$, $y=x+5$; then $4x+3x+15-1=0\Rightarrow x=-2$, $y=3$.",
   r"The third line must pass through $(-2,3)$.",
   r"$-2k+15-3=0\Rightarrow2k=12$.",
   r"<b>Answer:</b> $k=6$."]),
 ("MHT-CET 2024 · 3 May (E)", r"The equation of the line passing through the point of intersection of the lines $3x-y=5$ and $x+3y=1$ and making equal intercepts on the axes is",
  r"$5x+5y=7$", [r"$x+y=1$", r"$5x+5y=8$", r"$x-y=\dfrac95$"],
  [r"Solve: from $3x-y=5$, $y=3x-5$; then $x+9x-15=1\Rightarrow x=\dfrac85$, $y=-\dfrac15$.",
   r"Equal intercepts ⇒ the line is $x+y=a$.",
   r"$a=\dfrac85-\dfrac15=\dfrac75$.",
   r"<b>Answer:</b> $5x+5y=7$."]),
 ("MHT-CET 2026 · 12 May (E)", r"If $(2,8)$ is one vertex of a square and $x-y+3=0$ is one of its diagonals, then the equation of the other diagonal is",
  r"$x+y-10=0$", [r"$x-y+6=0$", r"$x+y-6=0$", r"$x-y-10=0$"],
  [r"$(2,8)$ does not lie on $x-y+3=0$ (as $2-8+3\ne0$), so it lies on the other diagonal.",
   r"Diagonals of a square are perpendicular: the given one has slope 1, so the other has slope $-1$.",
   r"$y-8=-1(x-2)\Rightarrow x+y=10$.",
   r"<b>Answer:</b> $x+y-10=0$."]),
 ("MHT-CET 2026 · 17 Apr (M)", r"If $A(2,-3)$ and $C(-6,7)$ are opposite vertices of a rhombus $ABCD$, then the equation of the diagonal $BD$ is",
  r"$4x-5y+18=0$", [r"$5x+4y+2=0$", r"$4x+5y-2=0$", r"$5x-4y+18=0$"],
  [r"$BD$ is the perpendicular bisector of $AC$. Midpoint of $AC=\left(\dfrac{2-6}{2},\dfrac{-3+7}{2}\right)=(-2,2)$.",
   r"Slope of $AC=\dfrac{7+3}{-6-2}=-\dfrac54$, so slope of $BD=\dfrac45$.",
   r"$y-2=\dfrac45(x+2)\Rightarrow5y-10=4x+8$.",
   r"<b>Answer:</b> $4x-5y+18=0$."]),
], tip=r"Square or rhombus? Its diagonals are perpendicular bisectors of each other — that is usually the whole question.")

write(T, "hsc-11-maths-1-ch5-straight-line", "Straight Line")
