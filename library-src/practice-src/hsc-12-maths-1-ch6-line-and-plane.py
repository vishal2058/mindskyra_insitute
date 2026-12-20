#!/usr/bin/env python3
"""HSC Class 12 Maths Part 1 Ch 6 – Line and Plane (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part1.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

# ─────────────── 1. Equation of a line ───────────────
topic(T, "line-equation", "Equation of a Line in Space",
r"""<ul><li>Through $A(\bar a)$, parallel to $\bar b$: $\ \bar r=\bar a+\lambda\bar b$. Cartesian: $\dfrac{x-x_1}{a}=\dfrac{y-y_1}{b}=\dfrac{z-z_1}{c}$ ($a,b,c$ = direction ratios).</li>
<li>Through two points: $\bar r=\bar a+\lambda(\bar b-\bar a)$, i.e. $\dfrac{x-x_1}{x_2-x_1}=\dfrac{y-y_1}{y_2-y_1}=\dfrac{z-z_1}{z_2-z_1}$.</li>
<li>Always bring a line to the standard form (coefficient of $x,y,z$ equal to 1) before reading its direction ratios: $\dfrac{1-x}{2}$ means d.r. $-2$.</li></ul>""",
[["Vector form", r"\bar r=\bar a+\lambda\bar b"], ["Cartesian form", r"\dfrac{x-x_1}{a}=\dfrac{y-y_1}{b}=\dfrac{z-z_1}{c}"], ["Two-point form", r"\dfrac{x-x_1}{x_2-x_1}=\dfrac{y-y_1}{y_2-y_1}=\dfrac{z-z_1}{z_2-z_1}"]],
[
 (P, r"The direction ratios of the line $\dfrac{1-x}{2}=\dfrac{2y+3}{4}=\dfrac{z}{-1}$ are",
  r"$-2,\ 2,\ -1$", [r"$2,\ 4,\ -1$", r"$-2,\ 4,\ -1$", r"$2,\ 2,\ 1$"],
  [r"Standard form: $\dfrac{x-1}{-2}=\dfrac{y+\frac32}{2}=\dfrac{z}{-1}$.",
   r"<b>Answer:</b> $-2,\ 2,\ -1$."]),
 (P, r"The Cartesian equation of the line through $(1,2,3)$ and $(3,-1,5)$ is",
  r"$\dfrac{x-1}{2}=\dfrac{y-2}{-3}=\dfrac{z-3}{2}$", [r"$\dfrac{x-1}{3}=\dfrac{y-2}{-1}=\dfrac{z-3}{5}$", r"$\dfrac{x-1}{2}=\dfrac{y-2}{3}=\dfrac{z-3}{2}$", r"$\dfrac{x+1}{2}=\dfrac{y+2}{-3}=\dfrac{z+3}{2}$"],
  [r"Direction ratios $=(3-1,\ -1-2,\ 5-3)=(2,-3,2)$.",
   r"<b>Answer:</b> $\dfrac{x-1}{2}=\dfrac{y-2}{-3}=\dfrac{z-3}{2}$."]),
 (P, r"The line $\dfrac{x-2}{3}=\dfrac{y+1}{2}=\dfrac{z-3}{-6}$ meets the XY-plane at",
  r"$\left(\dfrac72,\ 0,\ 0\right)$", [r"$(2,-1,0)$", r"$\left(\dfrac52,\ -\dfrac23,\ 0\right)$", r"$(5,1,0)$"],
  [r"On the XY-plane $z=0$: $\dfrac{0-3}{-6}=\dfrac12=\lambda$.",
   r"$x=2+3\cdot\dfrac12=\dfrac72$, $y=-1+2\cdot\dfrac12=0$.",
   r"<b>Answer:</b> $\left(\dfrac72,\ 0,\ 0\right)$."]),
], tip="Before reading direction ratios, make sure x, y, z each have coefficient +1 in the numerators.")
# ─────────────── 2. Angle between lines ───────────────
topic(T, "angle-lines", "Angle between Two Lines",
r"""<p>For direction ratios $(a_1,b_1,c_1)$ and $(a_2,b_2,c_2)$:</p>
<p>$\cos\theta=\dfrac{|a_1a_2+b_1b_2+c_1c_2|}{\sqrt{a_1^2+b_1^2+c_1^2}\sqrt{a_2^2+b_2^2+c_2^2}}$</p>
<ul><li>Perpendicular ⇔ $a_1a_2+b_1b_2+c_1c_2=0$.</li><li>Parallel ⇔ $\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}=\dfrac{c_1}{c_2}$.</li></ul>""",
[["Angle", r"\cos\theta=\dfrac{|a_1a_2+b_1b_2+c_1c_2|}{\sqrt{\sum a_1^2}\sqrt{\sum a_2^2}}"], ["Perpendicular", r"a_1a_2+b_1b_2+c_1c_2=0"], ["Parallel", r"\dfrac{a_1}{a_2}=\dfrac{b_1}{b_2}=\dfrac{c_1}{c_2}"]],
[
 (P, r"The lines $\dfrac{x-1}{2}=\dfrac{y}{k}=\dfrac{z+1}{3}$ and $\dfrac{x}{3}=\dfrac{y-2}{-3}=\dfrac{z}{1}$ are perpendicular if $k=$",
  "3", ["−3", "2", "1"],
  [r"$2\cdot3+k(-3)+3\cdot1=0\Rightarrow9-3k=0$.",
   "<b>Answer:</b> $k=3$."]),
 (P, r"The acute angle between the lines with direction ratios $1,1,0$ and $1,0,1$ is",
  r"$60^\circ$", [r"$45^\circ$", r"$30^\circ$", r"$90^\circ$"],
  [r"$\cos\theta=\dfrac{1+0+0}{\sqrt2\sqrt2}=\dfrac12$.",
   r"<b>Answer:</b> $60^\circ$."]),
], tip="Perpendicular lines: dot product of direction ratios = 0. This one condition is asked every year.")

# ─────────────── 3. Distances for lines ───────────────
topic(T, "line-distance", "Distance from a Line, Skew Lines & Shortest Distance",
r"""<ul><li><b>Distance of $P$ from the line</b> $\bar r=\bar a+\lambda\bar b$: $\ d=\dfrac{|(\bar p-\bar a)\times\bar b|}{|\bar b|}$. (Or take the foot $Q$ on the line with $\overline{PQ}\perp\bar b$.)</li>
<li><b>Skew lines</b> $\bar r=\bar a_1+\lambda\bar b_1$, $\bar r=\bar a_2+\mu\bar b_2$: $\ SD=\dfrac{|(\bar a_2-\bar a_1)\cdot(\bar b_1\times\bar b_2)|}{|\bar b_1\times\bar b_2|}$.</li>
<li>Lines <b>intersect</b> (are coplanar) ⇔ $(\bar a_2-\bar a_1)\cdot(\bar b_1\times\bar b_2)=0$.</li>
<li><b>Parallel lines</b> $\bar r=\bar a_1+\lambda\bar b$, $\bar r=\bar a_2+\mu\bar b$: $d=\dfrac{|(\bar a_2-\bar a_1)\times\bar b|}{|\bar b|}$.</li></ul>""",
[["Point to line", r"d=\dfrac{|(\bar p-\bar a)\times\bar b|}{|\bar b|}"], ["Shortest distance", r"SD=\dfrac{|(\bar a_2-\bar a_1)\cdot(\bar b_1\times\bar b_2)|}{|\bar b_1\times\bar b_2|}"], ["Intersecting lines", r"(\bar a_2-\bar a_1)\cdot(\bar b_1\times\bar b_2)=0"], ["Parallel lines", r"d=\dfrac{|(\bar a_2-\bar a_1)\times\bar b|}{|\bar b|}"]],
[
 (P, r"The shortest distance between the lines $\bar r=(\hat i+\hat j)+\lambda(2\hat i-\hat j+\hat k)$ and $\bar r=(2\hat i+\hat j-\hat k)+\mu(3\hat i-5\hat j+2\hat k)$ is",
  r"$\dfrac{10}{\sqrt{59}}$", [r"$\dfrac{10}{59}$", r"$\dfrac{5}{\sqrt{59}}$", r"$\sqrt{59}$"],
  [r"$\bar a_2-\bar a_1=(1,0,-1)$.",
   r"$\bar b_1\times\bar b_2=\begin{vmatrix}\hat i&\hat j&\hat k\\2&-1&1\\3&-5&2\end{vmatrix}=(3,-1,-7)$, magnitude $\sqrt{59}$.",
   r"$(1,0,-1)\cdot(3,-1,-7)=3+7=10$.",
   r"<b>Answer:</b> $\dfrac{10}{\sqrt{59}}$."]),
 (P, r"The distance of the point $(1,2,3)$ from the X-axis is",
  r"$\sqrt{13}$", ["1", r"$\sqrt5$", r"$\sqrt{14}$"],
  [r"The foot of the perpendicular on the X-axis is $(1,0,0)$.",
   r"Distance $=\sqrt{0+4+9}=\sqrt{13}$.",
   r"<b>Answer:</b> $\sqrt{13}$."]),
], tip="Shortest distance = |(ā₂ − ā₁)·(b̄₁ × b̄₂)| ÷ |b̄₁ × b̄₂|. If the numerator is 0, the lines intersect.")

# ─────────────── 4. Equation of a plane ───────────────
topic(T, "plane-equation", "Equation of a Plane",
r"""<ul><li>Through $A(\bar a)$ with normal $\bar n$: $\ (\bar r-\bar a)\cdot\bar n=0$; Cartesian $a(x-x_1)+b(y-y_1)+c(z-z_1)=0$.</li>
<li>Normal form: $\bar r\cdot\hat n=p$ ($p$ = distance from the origin); $\ lx+my+nz=p$.</li>
<li>Through three points: $\begin{vmatrix}x-x_1&y-y_1&z-z_1\\x_2-x_1&y_2-y_1&z_2-z_1\\x_3-x_1&y_3-y_1&z_3-z_1\end{vmatrix}=0$.</li>
<li>Intercept form: $\dfrac xa+\dfrac yb+\dfrac zc=1$.</li>
<li>Through the line of intersection of two planes: $(a_1x+b_1y+c_1z+d_1)+\lambda(a_2x+b_2y+c_2z+d_2)=0$.</li>
<li>Plane parallel to the XY-plane: $z=k$ (similarly $x=k$, $y=k$).</li></ul>""",
[["Point–normal", r"a(x-x_1)+b(y-y_1)+c(z-z_1)=0"], ["Normal form", r"\bar r\cdot\hat n=p"], ["Intercept form", r"\dfrac xa+\dfrac yb+\dfrac zc=1"], ["Family of planes", r"P_1+\lambda P_2=0"]],
[
 (P, r"The equation of the plane through $(2,-1,3)$ with normal $3\hat i+2\hat j-\hat k$ is",
  r"$3x+2y-z=1$", [r"$3x+2y-z=7$", r"$2x-y+3z=1$", r"$3x+2y-z+1=0$"],
  [r"$3(x-2)+2(y+1)-(z-3)=0$.",
   r"$3x-6+2y+2-z+3=0\Rightarrow3x+2y-z=1$.",
   r"<b>Answer:</b> $3x+2y-z=1$."]),
 (P, r"A plane meets the axes at $A$, $B$, $C$ such that the centroid of $\triangle ABC$ is $(1,2,3)$. The equation of the plane is",
  r"$\dfrac x3+\dfrac y6+\dfrac z9=1$", [r"$\dfrac x1+\dfrac y2+\dfrac z3=1$", r"$x+2y+3z=3$", r"$\dfrac x3+\dfrac y6+\dfrac z9=3$"],
  [r"With intercepts $a,b,c$, the centroid is $\left(\dfrac a3,\dfrac b3,\dfrac c3\right)=(1,2,3)$.",
   r"So $a=3,\ b=6,\ c=9$.",
   r"<b>Answer:</b> $\dfrac x3+\dfrac y6+\dfrac z9=1$."]),
 (P, r"The equation of the plane through $(1,1,1)$ and the line of intersection of $x+y+z=6$ and $2x+3y+4z+5=0$ is",
  r"$20x+23y+26z=69$", [r"$20x+23y+26z+69=0$", r"$x+y+z=3$", r"$23x+20y+26z=69$"],
  [r"Family: $(x+y+z-6)+\lambda(2x+3y+4z+5)=0$.",
   r"At $(1,1,1)$: $-3+14\lambda=0\Rightarrow\lambda=\dfrac{3}{14}$.",
   r"Multiply by 14: $14(x+y+z-6)+3(2x+3y+4z+5)=0\Rightarrow20x+23y+26z-69=0$.",
   r"<b>Answer:</b> $20x+23y+26z=69$."]),
 (P, r"The distance of the plane $2x-y+2z+9=0$ from the origin is",
  "3", ["9", r"$\dfrac{9}{\sqrt5}$", "1"],
  [r"$p=\dfrac{|9|}{\sqrt{4+1+4}}=\dfrac93$.",
   "<b>Answer:</b> 3."]),
], tip="‘Through the line of intersection of two planes’ ⇒ always use P₁ + λP₂ = 0 and find λ from the extra condition.")

# ─────────────── 5. Angles with planes ───────────────
topic(T, "plane-angles", "Angles: Plane–Plane & Line–Plane; Coplanar Lines",
r"""<ul><li>Between planes with normals $\bar n_1,\bar n_2$: $\cos\theta=\dfrac{|\bar n_1\cdot\bar n_2|}{|\bar n_1||\bar n_2|}$.</li>
<li>Between line (direction $\bar b$) and plane (normal $\bar n$): $\sin\theta=\dfrac{|\bar b\cdot\bar n|}{|\bar b||\bar n|}$ — note <b>sin</b>.</li>
<li>Line ∥ plane ⇔ $\bar b\cdot\bar n=0$; line ⊥ plane ⇔ $\bar b\parallel\bar n$.</li>
<li>Two lines are coplanar ⇔ $(\bar a_2-\bar a_1)\cdot(\bar b_1\times\bar b_2)=0$.</li></ul>""",
[["Plane–plane", r"\cos\theta=\dfrac{|\bar n_1\cdot\bar n_2|}{|\bar n_1||\bar n_2|}"], ["Line–plane", r"\sin\theta=\dfrac{|\bar b\cdot\bar n|}{|\bar b||\bar n|}"], ["Line ∥ plane", r"\bar b\cdot\bar n=0"]],
[
 (P, r"The angle between the planes $x+y+2z=3$ and $2x-y+z=5$ is",
  r"$\dfrac{\pi}{3}$", [r"$\dfrac{\pi}{6}$", r"$\dfrac{\pi}{4}$", r"$\dfrac{\pi}{2}$"],
  [r"$\cos\theta=\dfrac{|2-1+2|}{\sqrt6\sqrt6}=\dfrac36=\dfrac12$.",
   r"<b>Answer:</b> $\dfrac{\pi}{3}$."]),
 (P, r"The line $\dfrac{x-1}{2}=\dfrac{y+1}{3}=\dfrac{z}{k}$ is parallel to the plane $x+y+z=4$ if $k=$",
  "−5", ["5", "−1", "1"],
  [r"Parallel ⇒ $\bar b\cdot\bar n=0$: $2+3+k=0$.",
   "<b>Answer:</b> $k=-5$."]),
 (P, r"The angle between the line $\dfrac{x}{1}=\dfrac{y}{0}=\dfrac{z}{1}$ and the plane $z=0$ is",
  r"$45^\circ$", [r"$30^\circ$", r"$60^\circ$", r"$90^\circ$"],
  [r"$\bar b=(1,0,1)$, $\bar n=(0,0,1)$: $\sin\theta=\dfrac{1}{\sqrt2\cdot1}$.",
   r"<b>Answer:</b> $45^\circ$."]),
], tip="Line–plane angle uses SIN (the normal is at 90° to the plane). Plane–plane and line–line use COS.")

# ─────────────── 6. Distance from a plane ───────────────
topic(T, "plane-distance", "Distance of a Point from a Plane & between Parallel Planes",
r"""<ul><li>Point $(x_1,y_1,z_1)$ to plane $ax+by+cz+d=0$: $\ d=\dfrac{|ax_1+by_1+cz_1+d|}{\sqrt{a^2+b^2+c^2}}$.</li>
<li>Vector form: point $\bar a$ to plane $\bar r\cdot\bar n=p$: $\ d=\dfrac{|\bar a\cdot\bar n-p|}{|\bar n|}$.</li>
<li>Parallel planes $ax+by+cz+d_1=0$ and $ax+by+cz+d_2=0$: $\ d=\dfrac{|d_1-d_2|}{\sqrt{a^2+b^2+c^2}}$ (make the $x,y,z$ coefficients identical first).</li></ul>""",
[["Point to plane", r"d=\dfrac{|ax_1+by_1+cz_1+d|}{\sqrt{a^2+b^2+c^2}}"], ["Parallel planes", r"d=\dfrac{|d_1-d_2|}{\sqrt{a^2+b^2+c^2}}"]],
[
 (P, r"The distance of the point $(2,1,-1)$ from the plane $x-2y+4z=9$ is",
  r"$\dfrac{13}{\sqrt{21}}$", [r"$\dfrac{13}{21}$", r"$\dfrac{5}{\sqrt{21}}$", r"$\sqrt{21}$"],
  [r"$d=\dfrac{|2-2-4-9|}{\sqrt{1+4+16}}=\dfrac{13}{\sqrt{21}}$.",
   r"<b>Answer:</b> $\dfrac{13}{\sqrt{21}}$."]),
 (P, r"The distance between the parallel planes $2x+y-2z=6$ and $4x+2y-4z=3$ is",
  r"$\dfrac32$", [r"$1$", r"$3$", r"$\dfrac12$"],
  [r"Write the second plane as $2x+y-2z=\dfrac32$.",
   r"$d=\dfrac{|6-\frac32|}{\sqrt{4+1+4}}=\dfrac{9/2}{3}=\dfrac32$.",
   r"<b>Answer:</b> $\dfrac32$."]),
], tip="Before using the parallel-planes formula, make the x, y, z coefficients exactly the same.")

add_bank(T, 'Line and Plane', {'Angle between two lines': 'angle-lines', 'Angle between a line and a plane': 'plane-angles', 'Shortest distance': 'line-distance',
                                'Intersecting lines': 'line-distance', 'Equation of a plane': 'plane-equation', 'Distance of a point from a line': 'line-distance',
                                'Distance of a point from a plane': 'plane-distance'})
order(T)
write(T, "hsc-12-maths-1-ch6-line-and-plane", "Line and Plane")
