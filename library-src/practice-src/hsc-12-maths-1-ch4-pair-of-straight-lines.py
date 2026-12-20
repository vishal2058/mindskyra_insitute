#!/usr/bin/env python3
"""HSC Class 12 Maths Part 1 Ch 4 – Pair of Straight Lines (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part1.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

# ─────────────── 1. Joint equation ───────────────
topic(T, "joint-equation", "Combined (Joint) Equation of Two Lines",
r"""<p>If $u_1=0$ and $u_2=0$ are two lines, their <b>joint (combined) equation</b> is $u_1\cdot u_2=0$ — just multiply the two equations (with RHS 0).</p>
<ul><li>Lines through the origin with slopes $m_1,m_2$: $(y-m_1x)(y-m_2x)=0$, i.e. $m_1m_2x^2-(m_1+m_2)xy+y^2=0$.</li>
<li>A line through the origin making angle $\alpha$ with a line of slope $m$ has slope $\tan(\theta\pm\alpha)$ where $\tan\theta=m$.</li></ul>""",
[["Joint equation", r"u_1\cdot u_2=0"], ["Through origin with slopes m₁, m₂", r"m_1m_2x^2-(m_1+m_2)xy+y^2=0"], ["Angle α with slope m", r"m'=\dfrac{m\pm\tan\alpha}{1\mp m\tan\alpha}"]],
[
 (P, r"The joint equation of the lines $x+y=0$ and $x-2y=0$ is",
  r"$x^2-xy-2y^2=0$", [r"$x^2+xy-2y^2=0$", r"$x^2-xy+2y^2=0$", r"$x^2-3xy-2y^2=0$"],
  [r"Multiply: $(x+y)(x-2y)=x^2-2xy+xy-2y^2$.",
   r"<b>Answer:</b> $x^2-xy-2y^2=0$."]),
 (P, r"The joint equation of the lines through the origin and inclined at $45^\circ$ and $135^\circ$ to the X-axis is",
  r"$x^2-y^2=0$", [r"$x^2+y^2=0$", r"$xy=0$", r"$x^2-2xy+y^2=0$"],
  [r"Slopes are $\tan45^\circ=1$ and $\tan135^\circ=-1$: lines $y=x$ and $y=-x$.",
   r"$(y-x)(y+x)=y^2-x^2=0$.",
   r"<b>Answer:</b> $x^2-y^2=0$."]),
 (P, r"The joint equation of the coordinate axes is",
  r"$xy=0$", [r"$x^2+y^2=0$", r"$x^2-y^2=0$", r"$x+y=0$"],
  [r"X-axis: $y=0$; Y-axis: $x=0$. Product: $xy=0$.",
   r"<b>Answer:</b> $xy=0$."]),
], tip="Joint equation = product of the two line equations written with RHS = 0.")

# ─────────────── 2. Homogeneous equation ───────────────
topic(T, "homogeneous", "Homogeneous Equation ax² + 2hxy + by² = 0",
r"""<p>It always represents two lines through the origin (real if $h^2\ge ab$). If the slopes are $m_1, m_2$:</p>
<ul><li>$m_1+m_2=-\dfrac{2h}{b}$, $\quad m_1m_2=\dfrac{a}{b}$.</li>
<li>Angle between them: $\tan\theta=\left|\dfrac{2\sqrt{h^2-ab}}{a+b}\right|$.</li>
<li><b>Perpendicular</b> ⇔ $a+b=0$ (coefficient of $x^2$ + coefficient of $y^2$ = 0). <b>Coincident</b> ⇔ $h^2=ab$.</li>
<li>Lines through the origin <b>perpendicular</b> to this pair: $bx^2-2hxy+ay^2=0$.</li>
<li>If one slope is $k$ times the other: $4k\,h^2=(1+k)^2ab$.</li></ul>""",
[["Sum of slopes", r"m_1+m_2=-\dfrac{2h}{b}"], ["Product of slopes", r"m_1m_2=\dfrac{a}{b}"], ["Acute angle", r"\tan\theta=\left|\dfrac{2\sqrt{h^2-ab}}{a+b}\right|"], ["Perpendicular", r"a+b=0"], ["Coincident", r"h^2=ab"], ["Slopes in ratio k", r"4kh^2=(1+k)^2ab"]],
[
 ("MHT-CET 2026 · 19 May (M)", r"If one of the lines given by $6x^2-xy+4ky^2=0$ is $3x+4y=0$, then $k$ lies in the interval",
  r"$(-4,-2)$", [r"$(-2,0)$", r"$(0,2)$", r"$(2,4)$"],
  [r"$3x+4y=0$ has slope $m=-\dfrac34$. Put $y=mx$ in the equation: $6-m+4km^2=0$.",
   r"$6+\dfrac34+4k\cdot\dfrac{9}{16}=0\Rightarrow\dfrac{27}{4}+\dfrac{9k}{4}=0$.",
   r"$k=-3$, which lies in $(-4,-2)$.",
   r"<b>Answer:</b> $(-4,-2)$."]),
 (P, r"The acute angle between the lines $x^2-4xy+y^2=0$ is",
  r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$90^\circ$"],
  [r"$a=1,\ h=-2,\ b=1$.",
   r"$\tan\theta=\left|\dfrac{2\sqrt{4-1}}{2}\right|=\sqrt3$.",
   r"<b>Answer:</b> $60^\circ$."]),
 (P, r"The sum of the slopes of the lines $3x^2+5xy-2y^2=0$ is",
  r"$\dfrac52$", [r"$-\dfrac52$", r"$\dfrac32$", r"$-\dfrac32$"],
  [r"$a=3,\ 2h=5,\ b=-2$.",
   r"$m_1+m_2=-\dfrac{2h}{b}=-\dfrac{5}{-2}=\dfrac52$.",
   r"<b>Answer:</b> $\dfrac52$."]),
 (P, r"The lines $kx^2+4xy-5y^2=0$ are perpendicular if $k=$",
  "5", ["−5", "4", "−4"],
  [r"Perpendicular ⇔ $a+b=0$: $k-5=0$.",
   "<b>Answer:</b> 5."]),
 (P, r"The joint equation of the lines through the origin perpendicular to $x^2-5xy+6y^2=0$ is",
  r"$6x^2+5xy+y^2=0$", [r"$6x^2-5xy+y^2=0$", r"$x^2+5xy+6y^2=0$", r"$6x^2+5xy-y^2=0$"],
  [r"For $ax^2+2hxy+by^2=0$ the perpendicular pair is $bx^2-2hxy+ay^2=0$.",
   r"Here $a=1,\ 2h=-5,\ b=6$: $6x^2+5xy+y^2=0$.",
   r"<b>Answer:</b> $6x^2+5xy+y^2=0$."]),
 (P, r"If the lines $x^2+2hxy+9y^2=0$ are coincident, then $h=$",
  r"$\pm3$", [r"$\pm9$", r"$3$", r"$\pm\dfrac13$"],
  [r"Coincident ⇔ $h^2=ab=1\times9$.",
   r"<b>Answer:</b> $h=\pm3$."]),
], tip="Quick checks: perpendicular ⇔ a + b = 0, coincident ⇔ h² = ab. Read 2h carefully — the xy-coefficient is 2h, not h.")

# ─────────────── 3. General second-degree equation ───────────────
topic(T, "general-equation", "General Second-degree Equation",
r"""<p>This represents a pair of lines if
$\begin{vmatrix}a&h&g\\h&b&f\\g&f&c\end{vmatrix}=0$, i.e. $abc+2fgh-af^2-bg^2-ch^2=0$ (and $h^2\ge ab$).</p>
<ul><li>The two lines are parallel to the lines $ax^2+2hxy+by^2=0$, so the angle formula is the same.</li>
<li><b>Point of intersection:</b> solve $ax+hy+g=0$ and $hx+by+f=0$ (partial derivatives $=0$).</li>
<li><b>Parallel lines</b> ($h^2=ab$): distance between them $=2\sqrt{\dfrac{g^2-ac}{a(a+b)}}$.</li></ul>""",
[["Condition for a pair", r"abc+2fgh-af^2-bg^2-ch^2=0"], ["Intersection point", r"ax+hy+g=0,\quad hx+by+f=0"], ["Distance (parallel pair)", r"d=2\sqrt{\dfrac{g^2-ac}{a(a+b)}}"]],
[
 ("MHT-CET 2026 · 20 May (M)", r"If the equation $ax^2-y^2+2y+c=1$ represents a pair of perpendicular lines, then the values of $a$ and $c$ respectively are",
  r"$1,\ 0$", [r"$-1,\ 0$", r"$1,\ 1$", r"$-1,\ 2$"],
  [r"Rewrite: $ax^2-y^2+2y+(c-1)=0$. Perpendicular ⇒ $a+b=0$ with $b=-1$, so $a=1$.",
   r"Here $h=0,\ g=0,\ f=1$ and constant $C=c-1$.",
   r"Condition: $aBC+2fgh-af^2-Bg^2-Ch^2=(1)(-1)(c-1)-1=0\Rightarrow c-1=-1$.",
   r"<b>Answer:</b> $a=1,\ c=0$."]),
 ("MHT-CET 2026 · 13 May (M)", r"$x^2-y^2-x+\lambda y-2=0$, where $\lambda>0$, represents a pair of lines. Then the coordinates of their point of intersection are",
  r"$\left(\dfrac12,\ \dfrac32\right)$", [r"$\left(-\dfrac12,\ \dfrac32\right)$", r"$\left(\dfrac12,\ -\dfrac32\right)$", r"$\left(1,\ 3\right)$"],
  [r"$a=1,\ b=-1,\ h=0,\ g=-\dfrac12,\ f=\dfrac\lambda2,\ c=-2$.",
   r"Condition: $(1)(-1)(-2)-\dfrac{\lambda^2}{4}+\dfrac14=0\Rightarrow\lambda^2=9\Rightarrow\lambda=3$.",
   r"Intersection: $2x-1=0$ and $-2y+3=0$ (partial derivatives).",
   r"<b>Answer:</b> $\left(\dfrac12,\ \dfrac32\right)$."]),
 ("MHT-CET 2026 · 20 May (M)", r"The area of the triangle (in sq. units) formed by the pair of lines $x^2-4y^2-8x+16=0$ and the line $x=2$ is",
  "2", ["4", "1", "8"],
  [r"$x^2-8x+16=4y^2\Rightarrow(x-4)^2=(2y)^2\Rightarrow x-4=\pm2y$.",
   r"Both lines pass through $(4,0)$. At $x=2$: $y=\mp1$, giving $(2,1)$ and $(2,-1)$.",
   r"Base $=2$, height $=4-2=2$, area $=\dfrac12\times2\times2$.",
   "<b>Answer:</b> 2 sq. units."]),
 ("MHT-CET 2026 · 18 Apr (M)", r"Two lines are given by $x^2-4xy+4y^2+kx-2ky=0$. The value of $k$ so that the distance between them is $3$ is",
  r"$\pm3\sqrt5$", [r"$\pm\sqrt5$", r"$\pm15$", r"$\pm\dfrac{3}{\sqrt5}$"],
  [r"Factor: $(x-2y)^2+k(x-2y)=0\Rightarrow(x-2y)(x-2y+k)=0$.",
   r"Parallel lines $x-2y=0$ and $x-2y+k=0$; distance $=\dfrac{|k|}{\sqrt{1+4}}=3$.",
   r"$|k|=3\sqrt5$.",
   r"<b>Answer:</b> $k=\pm3\sqrt5$."]),
 (P, r"If $x^2+2xy+2x+my-3=0$ represents a pair of lines, then $m=$",
  "6 or −2", ["2 or −6", "3 or −1", "6 only"],
  [r"$a=1,\ h=1,\ b=0,\ g=1,\ f=\dfrac m2,\ c=-3$.",
   r"$abc+2fgh-af^2-bg^2-ch^2=0+m-\dfrac{m^2}{4}-0+3=0$.",
   r"$m^2-4m-12=0\Rightarrow(m-6)(m+2)=0$.",
   "<b>Answer:</b> $m=6$ or $m=-2$."]),
 (P, r"The lines $6x^2+5xy-4y^2+7x+13y-3=0$ meet at the point",
  r"$(-1,\ 1)$", [r"$(1,\ -1)$", r"$(1,\ 1)$", r"$(-1,\ -1)$"],
  [r"Solve $ax+hy+g=0$ and $hx+by+f=0$ with $a=6,\ h=\dfrac52,\ b=-4,\ g=\dfrac72,\ f=\dfrac{13}2$.",
   r"$6x+\dfrac52y+\dfrac72=0$ and $\dfrac52x-4y+\dfrac{13}2=0$, i.e. $12x+5y=-7$ and $5x-8y=-13$.",
   r"Solving: $x=-1,\ y=1$.",
   r"<b>Answer:</b> $(-1,\ 1)$."]),
], tip="For the point of intersection, differentiate partially w.r.t. x and y and equate to zero — faster than factorising.")
# ─────────────── 4. Bisectors & more ───────────────
topic(T, "bisectors", "Angle Bisectors & Parallel Lines",
r"""<ul><li>Joint equation of the bisectors of the angles between $ax^2+2hxy+by^2=0$:
$\ \dfrac{x^2-y^2}{a-b}=\dfrac{xy}{h}$, i.e. $h(x^2-y^2)=(a-b)xy$.</li>
<li>The two bisectors are always perpendicular (coefficients of $x^2$ and $y^2$ add to zero).</li>
<li>For a parallel pair from the general equation, the distance between them is $2\sqrt{\dfrac{g^2-ac}{a(a+b)}}$ (or factor and use $\dfrac{|c_1-c_2|}{\sqrt{A^2+B^2}}$).</li></ul>""",
[["Bisectors", r"h(x^2-y^2)=(a-b)xy"], ["Distance between parallel lines", r"\dfrac{|c_1-c_2|}{\sqrt{A^2+B^2}}"]],
[
 (P, r"The joint equation of the bisectors of the angles between $x^2-5xy+4y^2=0$ is",
  r"$5x^2-6xy-5y^2=0$", [r"$5x^2+6xy-5y^2=0$", r"$6x^2-5xy-6y^2=0$", r"$x^2-y^2=0$"],
  [r"$a=1,\ h=-\dfrac52,\ b=4$. Bisectors: $h(x^2-y^2)=(a-b)xy$.",
   r"$-\dfrac52(x^2-y^2)=-3xy$. Multiply by $-2$: $5x^2-5y^2=6xy$.",
   r"<b>Answer:</b> $5x^2-6xy-5y^2=0$."]),
 (P, r"The distance between the lines $9x^2-24xy+16y^2-12x+16y-12=0$ is",
  r"$\dfrac85$", [r"$\dfrac45$", r"$\dfrac{12}{5}$", r"$\dfrac{16}{5}$"],
  [r"$(3x-4y)^2-4(3x-4y)-12=0\Rightarrow(3x-4y-6)(3x-4y+2)=0$.",
   r"Distance $=\dfrac{|-6-2|}{\sqrt{9+16}}=\dfrac85$.",
   r"<b>Answer:</b> $\dfrac85$."]),
], tip="Bisectors: h(x² − y²) = (a − b)xy. Write it once, then substitute — sign errors are the only danger.")
add_bank(T, 'Pair of Straight Lines', {'Angle bisectors': 'bisectors', 'Joint equation': 'joint-equation', 'Slopes of the lines': 'homogeneous', 'Parallel lines': 'bisectors'})
order(T)
write(T, "hsc-12-maths-1-ch4-pair-of-straight-lines", "Pair of Straight Lines")
