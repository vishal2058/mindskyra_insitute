#!/usr/bin/env python3
"""HSC Class 12 Maths Part 2 Ch 5 – Application of Definite Integration (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part2.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

topic(T, "curve-axis", "Area under a Curve (with an Axis)",
r"""<ul><li>Area between $y=f(x)$, the X-axis and $x=a$, $x=b$: $\ A=\displaystyle\int_a^b|y|\,dx$.</li>
<li>Area between $x=g(y)$, the Y-axis and $y=c$, $y=d$: $\ A=\displaystyle\int_c^d|x|\,dy$.</li>
<li>If the curve goes below the axis, take that part with a minus sign (area is always positive).</li>
<li>Symmetry saves time: for $y^2=4ax$ use twice the upper half.</li></ul>""",
[["About X-axis", r"A=\int_a^b|y|\,dx"], ["About Y-axis", r"A=\int_c^d|x|\,dy"]],
[
 (P, r"The area bounded by $y=x^2$, the X-axis and the lines $x=1$, $x=3$ is",
  r"$\dfrac{26}{3}$ sq. units", [r"$9$ sq. units", r"$\dfrac{28}{3}$ sq. units", r"$8$ sq. units"],
  [r"$A=\int_1^3x^2\,dx=\left[\dfrac{x^3}{3}\right]_1^3=9-\dfrac13$.",
   r"<b>Answer:</b> $\dfrac{26}{3}$ sq. units."]),
 (P, r"The area bounded by $y=\sin x$ and the X-axis between $x=0$ and $x=2\pi$ is",
  "4 sq. units", ["0", "2 sq. units", r"$2\pi$ sq. units"],
  [r"$\int_0^\pi\sin x\,dx=2$, and the part from $\pi$ to $2\pi$ is below the axis with area $2$.",
   r"Total $=2+2$. (Integrating straight through would wrongly give $0$.)",
   "<b>Answer:</b> 4 sq. units."]),
 (P, r"The area bounded by the curve $y^2=4x$, the Y-axis and the line $y=2$ is",
  r"$\dfrac23$ sq. units", [r"$\dfrac43$ sq. units", r"$\dfrac13$ sq. units", r"$2$ sq. units"],
  [r"About the Y-axis: $x=\dfrac{y^2}{4}$, $A=\int_0^2\dfrac{y^2}{4}dy=\dfrac{8}{12}$.",
   r"<b>Answer:</b> $\dfrac23$ sq. units."]),
], tip="Area is never negative — split where the curve crosses the axis.")

topic(T, "between-curves", "Area between Two Curves",
r"""<ul><li>Find the intersection points first — they give the limits.</li>
<li>$A=\displaystyle\int_a^b[\text{upper}-\text{lower}]\,dx$ (or right − left with $dy$).</li>
<li>Standard results: area between $y^2=4ax$ and $x^2=4by$ is $\dfrac{16ab}{3}$; between $y^2=4ax$ and $y=mx$ is $\dfrac{8a^2}{3m^3}$.</li></ul>""",
[["Between curves", r"A=\int_a^b(y_{\text{upper}}-y_{\text{lower}})\,dx"], ["Two parabolas", r"y^2=4ax,\ x^2=4by:\ A=\dfrac{16ab}{3}"], ["Parabola & line", r"y^2=4ax,\ y=mx:\ A=\dfrac{8a^2}{3m^3}"]],
[
 (P, r"The area enclosed between $y=x$ and $y=x^2$ is",
  r"$\dfrac16$ sq. units", [r"$\dfrac13$ sq. units", r"$\dfrac12$ sq. units", r"$\dfrac23$ sq. units"],
  [r"They meet at $x=0,1$; on $(0,1)$, $x>x^2$.",
   r"$A=\int_0^1(x-x^2)dx=\dfrac12-\dfrac13$.",
   r"<b>Answer:</b> $\dfrac16$ sq. units."]),
 (P, r"The area between the parabolas $y^2=4x$ and $x^2=4y$ is",
  r"$\dfrac{16}{3}$ sq. units", [r"$\dfrac{8}{3}$ sq. units", r"$\dfrac{32}{3}$ sq. units", r"$16$ sq. units"],
  [r"Standard result $\dfrac{16ab}{3}$ with $a=b=1$.",
   r"(Directly: $\int_0^4\left(2\sqrt x-\dfrac{x^2}{4}\right)dx=\dfrac{32}{3}-\dfrac{16}{3}$.)",
   r"<b>Answer:</b> $\dfrac{16}{3}$ sq. units."]),
 (P, r"The area bounded by $y^2=4x$ and the line $y=x$ is",
  r"$\dfrac83$ sq. units", [r"$\dfrac43$ sq. units", r"$\dfrac{16}{3}$ sq. units", r"$\dfrac{32}{3}$ sq. units"],
  [r"They meet at $x=0,4$. $A=\int_0^4(2\sqrt x-x)dx=\dfrac{32}{3}-8$.",
   r"<b>Answer:</b> $\dfrac83$ sq. units."]),
], tip="Sketch quickly: which curve is on top between the intersection points? Upper − lower, always.")

topic(T, "standard-areas", "Areas of Circle & Ellipse",
r"""<ul><li>Circle $x^2+y^2=a^2$: area $\pi a^2$ (by $4\int_0^a\sqrt{a^2-x^2}dx$).</li>
<li>Ellipse $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$: area $\pi ab$.</li>
<li>Part of a circle cut by a line: use $\int\sqrt{a^2-x^2}dx=\dfrac x2\sqrt{a^2-x^2}+\dfrac{a^2}{2}\sin^{-1}\dfrac xa$.</li></ul>""",
[["Circle", r"\pi a^2"], ["Ellipse", r"\pi ab"], ["Quarter circle", r"\int_0^a\sqrt{a^2-x^2}dx=\dfrac{\pi a^2}{4}"]],
[
 (P, r"The area of the ellipse $\dfrac{x^2}{16}+\dfrac{y^2}{9}=1$ is",
  r"$12\pi$ sq. units", [r"$25\pi$ sq. units", r"$7\pi$ sq. units", r"$144\pi$ sq. units"],
  [r"$a=4$, $b=3$: area $\pi ab$.",
   r"<b>Answer:</b> $12\pi$ sq. units."]),
 (P, r"The area of the region in the first quadrant enclosed by $x^2+y^2=16$ and the axes is",
  r"$4\pi$ sq. units", [r"$16\pi$ sq. units", r"$8\pi$ sq. units", r"$2\pi$ sq. units"],
  [r"Quarter of the circle of radius 4: $\dfrac{16\pi}{4}$.",
   r"<b>Answer:</b> $4\pi$ sq. units."]),
], tip="Learn πab for the ellipse — it turns a long integral into one line.")

add_bank(T, 'Application of Definite Integration', {'Area bounded by a curve and a line': 'between-curves', 'Area between two curves': 'between-curves',
                                                     'Area bounded by a curve and an axis': 'curve-axis'})
order(T)
write(T, "hsc-12-maths-2-ch5-application-of-definite-integration", "Application of Definite Integration")
