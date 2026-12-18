#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 6 – Circle (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "equation", "Equation of a Circle — Centre and Radius",
r"""<h4>Standard form</h4>
<p>Centre $(h,k)$, radius $r$: $\ (x-h)^2+(y-k)^2=r^2$. Centre at origin: $x^2+y^2=r^2$.</p>
<h4>General form</h4>
<p>$x^2+y^2+2gx+2fy+c=0$ has <b>centre</b> $(-g,-f)$ and <b>radius</b> $\sqrt{g^2+f^2-c}$.</p>
<ul><li>The coefficients of $x^2$ and $y^2$ must be equal (make them 1 first) and there is no $xy$ term.</li>
<li>Concentric circles have the same $g$ and $f$ — only $c$ changes.</li>
<li>A circle touching a line has radius = distance of the centre from that line.</li></ul>""",
[["Standard form", r"(x-h)^2+(y-k)^2=r^2"], ["General form", r"x^2+y^2+2gx+2fy+c=0"], ["Centre, radius", r"C(-g,-f),\quad r=\sqrt{g^2+f^2-c}"]],
[
 ("MHT-CET 2020 · 15 Oct (M)", r"If the radius of the circle $x^2+y^2-4x+6y+k=0$ is $5$, then $k=$",
  r"$-12$", [r"$12$", r"$-38$", r"$13$"],
  [r"Compare with $x^2+y^2+2gx+2fy+c=0$: $g=-2$, $f=3$, $c=k$.",
   r"$r^2=g^2+f^2-c=4+9-k=13-k$.",
   r"$13-k=25$.",
   r"<b>Answer:</b> $k=-12$."]),
 ("MHT-CET 2024 · 4 May (M)", r"The equation of the circle which has its centre at the point $(3,4)$ and touches the line $5x+12y-11=0$ is",
  r"$x^2+y^2-6x-8y+9=0$", [r"$x^2+y^2-6x-8y+16=0$", r"$x^2+y^2+6x+8y+9=0$", r"$x^2+y^2-6x-8y-9=0$"],
  [r"Radius = distance of $(3,4)$ from the line $=\dfrac{|15+48-11|}{\sqrt{25+144}}=\dfrac{52}{13}=4$.",
   r"Equation: $(x-3)^2+(y-4)^2=16$.",
   r"Expand: $x^2-6x+9+y^2-8y+16-16=0$.",
   r"<b>Answer:</b> $x^2+y^2-6x-8y+9=0$."]),
 ("MHT-CET 2024 · 16 May (M)", r"The equation of the circle concentric with the circle $2x^2+2y^2-6x+8y+1=0$ and of double its area is",
  r"$4x^2+4y^2-12x+16y-21=0$", [r"$2x^2+2y^2-6x+8y+11=0$", r"$2x^2+2y^2-6x+8y-11=0$", r"$4x^2+4y^2-12x+16y+21=0$"],
  [r"Divide by 2: $x^2+y^2-3x+4y+\dfrac12=0$. Centre $\left(\dfrac32,-2\right)$, $r^2=\dfrac94+4-\dfrac12=\dfrac{23}{4}$.",
   r"Double area ⇒ double $r^2$: new $r^2=\dfrac{23}{2}$.",
   r"Same centre: $x^2+y^2-3x+4y+c=0$ with $\dfrac94+4-c=\dfrac{23}{2}\Rightarrow c=-\dfrac{21}{4}$.",
   r"<b>Answer:</b> multiply by 4: $4x^2+4y^2-12x+16y-21=0$."]),
 ("MHT-CET 2022 · 7 Aug (M)", r"If the lines $2x-3y=5$ and $3x-4y=7$ are diameters of a circle of area $154$ sq. units, then the equation of the circle is ($\pi=\dfrac{22}{7}$)",
  r"$x^2+y^2-2x+2y-47=0$", [r"$x^2+y^2+2x-2y-47=0$", r"$x^2+y^2-2x+2y-62=0$", r"$x^2+y^2+2x-2y-62=0$"],
  [r"Diameters meet at the centre. Solve: $2x-3y=5$, $3x-4y=7$ ⇒ $x=1$, $y=-1$.",
   r"$\pi r^2=154\Rightarrow r^2=154\times\dfrac{7}{22}=49$.",
   r"$(x-1)^2+(y+1)^2=49\Rightarrow x^2+y^2-2x+2y+2-49=0$.",
   r"<b>Answer:</b> $x^2+y^2-2x+2y-47=0$."]),
 (P, r"The centre and radius of the circle $3x^2+3y^2-6x+12y-6=0$ are",
  r"$(1,-2)$ and $\sqrt7$", [r"$(-1,2)$ and $\sqrt7$", r"$(1,-2)$ and $7$", r"$(3,-6)$ and $\sqrt{51}$"],
  [r"Divide by 3 so that $x^2,y^2$ have coefficient 1: $x^2+y^2-2x+4y-2=0$.",
   r"$g=-1$, $f=2$, $c=-2$ ⇒ centre $(-g,-f)=(1,-2)$.",
   r"$r=\sqrt{1+4+2}=\sqrt7$.",
   r"<b>Answer:</b> centre $(1,-2)$, radius $\sqrt7$."]),
], tip=r"Always make the coefficients of $x^2$ and $y^2$ equal to 1 before reading off $g$, $f$ and $c$.")

topic(T, "diameter-parametric", "Diameter Form and Parametric Form",
r"""<h4>Diameter form</h4>
<p>If $(x_1,y_1)$ and $(x_2,y_2)$ are ends of a diameter: $\ (x-x_1)(x-x_2)+(y-y_1)(y-y_2)=0$.</p>
<h4>Parametric form</h4>
<p>For $(x-h)^2+(y-k)^2=r^2$: $\ x=h+r\cos\theta,\ y=k+r\sin\theta$. For $x^2+y^2=r^2$: $(r\cos\theta,r\sin\theta)$.</p>
<p>To get the Cartesian equation back: $\cos^2\theta+\sin^2\theta=1$.</p>""",
[["Diameter form", r"(x-x_1)(x-x_2)+(y-y_1)(y-y_2)=0"], ["Parametric", r"x=h+r\cos\theta,\ \ y=k+r\sin\theta"]],
[
 ("MHT-CET 2021 · 24 Sep (E)", r"If $y=2x$ is a chord of the circle $x^2+y^2-10x=0$, then the equation of the circle with this chord as diameter is",
  r"$x^2+y^2-2x-4y=0$", [r"$x^2+y^2+2x+4y=0$", r"$x^2+y^2-2x+4y=0$", r"$x^2+y^2-4x-2y=0$"],
  [r"Ends of the chord: put $y=2x$ in the circle: $x^2+4x^2-10x=0\Rightarrow5x(x-2)=0$.",
   r"$x=0$ or $2$ ⇒ points $(0,0)$ and $(2,4)$.",
   r"Diameter form: $(x-0)(x-2)+(y-0)(y-4)=0$.",
   r"<b>Answer:</b> $x^2+y^2-2x-4y=0$."]),
 (P, r"The Cartesian equation of the curve $x=3+5\cos\theta$, $y=-2+5\sin\theta$ is",
  r"$x^2+y^2-6x+4y-12=0$", [r"$x^2+y^2+6x-4y-12=0$", r"$x^2+y^2-6x+4y+12=0$", r"$x^2+y^2-6x+4y-25=0$"],
  [r"$\cos\theta=\dfrac{x-3}{5}$ and $\sin\theta=\dfrac{y+2}{5}$.",
   r"Use $\cos^2\theta+\sin^2\theta=1$: $(x-3)^2+(y+2)^2=25$.",
   r"Expand: $x^2-6x+9+y^2+4y+4-25=0$.",
   r"<b>Answer:</b> $x^2+y^2-6x+4y-12=0$."]),
 (P, r"The equation of the circle with $(1,2)$ and $(4,5)$ as ends of a diameter is",
  r"$x^2+y^2-5x-7y+14=0$", [r"$x^2+y^2+5x+7y+14=0$", r"$x^2+y^2-5x-7y-14=0$", r"$x^2+y^2-4x-10y+14=0$"],
  [r"Diameter form: $(x-1)(x-4)+(y-2)(y-5)=0$.",
   r"$(x^2-5x+4)+(y^2-7y+10)=0$.",
   r"Collect terms.",
   r"<b>Answer:</b> $x^2+y^2-5x-7y+14=0$."]),
], tip=r"Given ends of a diameter? Write $(x-x_1)(x-x_2)+(y-y_1)(y-y_2)=0$ straight away — no need to find centre and radius.")

topic(T, "tangent", "Tangents, Length of Tangent and Director Circle",
r"""<ul><li>Tangent to $x^2+y^2=a^2$ at $(x_1,y_1)$: $\ xx_1+yy_1=a^2$; at $(a\cos\theta,a\sin\theta)$: $x\cos\theta+y\sin\theta=a$.</li>
<li>Tangent to $x^2+y^2+2gx+2fy+c=0$ at $(x_1,y_1)$: $\ xx_1+yy_1+g(x+x_1)+f(y+y_1)+c=0$.</li>
<li>$y=mx+c$ touches $x^2+y^2=a^2$ if $c^2=a^2(1+m^2)$.</li>
<li><b>Length of tangent</b> from $(x_1,y_1)$: $\sqrt{S_1}$, where $S_1=x_1^2+y_1^2+2gx_1+2fy_1+c$.</li>
<li>Angle $\theta$ between the two tangents from $P$: $\sin\dfrac\theta2=\dfrac{r}{CP}$.</li>
<li><b>Director circle</b> (tangents from its points are perpendicular): same centre, radius $r\sqrt2$.</li></ul>""",
[["Tangent at (x₁,y₁)", r"xx_1+yy_1=a^2"], ["Tangency condition", r"c^2=a^2(1+m^2)"], ["Length of tangent", r"L=\sqrt{S_1}"], ["Director circle", r"\text{radius}=r\sqrt2"]],
[
 ("MHT-CET 2026 · 20 May (M)", r"If the length of the tangent segment from the point $(8,-3)$ to the circle $x^2+y^2-2x+ky-23=0$ is $\sqrt{10}$, then the value of $k$ is",
  r"$8$", [r"$10$", r"$24$", r"$34$"],
  [r"Length of tangent $=\sqrt{S_1}$; so $S_1=10$.",
   r"$S_1=8^2+(-3)^2-2(8)+k(-3)-23=64+9-16-3k-23=34-3k$.",
   r"$34-3k=10\Rightarrow3k=24$.",
   r"<b>Answer:</b> $k=8$."]),
 ("MHT-CET 2026 · 19 May (M)", r"The equation of the director circle of the circle $x^2+y^2+3x-8y-3=0$ is",
  r"$4x^2+4y^2+12x-32y-97=0$", [r"$4x^2+4y^2+12x-32y-12=0$", r"$x^2+y^2+12x-32y-\dfrac{97}{4}=0$", r"$x^2+y^2+3x-8y-12=0$"],
  [r"Centre $\left(-\dfrac32,4\right)$, $r^2=\dfrac94+16+3=\dfrac{85}{4}$.",
   r"Director circle: same centre, radius$^2=2r^2=\dfrac{85}{2}$.",
   r"$x^2+y^2+3x-8y+\left(\dfrac94+16\right)-\dfrac{85}{2}=0\Rightarrow x^2+y^2+3x-8y-\dfrac{97}{4}=0$.",
   r"<b>Answer:</b> $4x^2+4y^2+12x-32y-97=0$."]),
 ("MHT-CET 2026 · 15 May (E)", r"The angle between the tangents drawn from the point $(1,1)$ to the circle $2x^2+2y^2-8x+4y+5=0$ is",
  r"$\dfrac{\pi}{2}$", [r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{4}$", r"$\dfrac{\pi}{6}$"],
  [r"Divide by 2: $x^2+y^2-4x+2y+\dfrac52=0$. Centre $C(2,-1)$, $r^2=4+1-\dfrac52=\dfrac52$.",
   r"$CP^2=(2-1)^2+(-1-1)^2=5$.",
   r"$\sin\dfrac\theta2=\dfrac{r}{CP}=\sqrt{\dfrac{5/2}{5}}=\dfrac1{\sqrt2}\Rightarrow\dfrac\theta2=\dfrac{\pi}{4}$.",
   r"<b>Answer:</b> $\theta=\dfrac{\pi}{2}$."]),
 ("MHT-CET 2026 · 15 May (E)", r"The co-ordinates of the point on the curve $x^2+y^2=8$ which is nearest to the point $(2,0)$ are",
  r"$(2\sqrt2,0)$", [r"$(2,2)$", r"$(\sqrt2,\sqrt6)$", r"$(\sqrt6,\sqrt2)$"],
  [r"The nearest point of a circle lies on the line joining the centre $O(0,0)$ to the given point.",
   r"$(2,0)$ is on the positive X-axis, inside the circle ($r=2\sqrt2>2$).",
   r"Go from $O$ along the positive X-axis a distance $r=2\sqrt2$.",
   r"<b>Answer:</b> $(2\sqrt2,0)$."]),
 ("MHT-CET 2024 · 11 May (M)", r"The equation of the tangent to the circle $x=5\cos\theta$, $y=5\sin\theta$ at the point $\theta=\dfrac{\pi}{3}$ on it is",
  r"$x+\sqrt3y=10$", [r"$\sqrt3x+y=10$", r"$x+\sqrt3y=5$", r"$x-\sqrt3y=10$"],
  [r"Tangent to $x^2+y^2=a^2$ at $(a\cos\theta,a\sin\theta)$: $x\cos\theta+y\sin\theta=a$.",
   r"$a=5$, $\cos\dfrac\pi3=\dfrac12$, $\sin\dfrac\pi3=\dfrac{\sqrt3}{2}$: $\dfrac x2+\dfrac{\sqrt3y}{2}=5$.",
   r"Multiply by 2.",
   r"<b>Answer:</b> $x+\sqrt3y=10$."]),
 ("MHT-CET 2024 · 3 May (E)", r"The tangent to the circle $x^2+y^2=5$ at $(1,-2)$ also touches the circle $x^2+y^2-8x+6y+20=0$. The point of contact with the second circle is",
  r"$(3,-1)$", [r"$(-3,1)$", r"$(5,0)$", r"$(4,-3)$"],
  [r"Tangent at $(1,-2)$: $x(1)+y(-2)=5$, i.e. $x-2y-5=0$.",
   r"Second circle: centre $(4,-3)$, $r=\sqrt{16+9-20}=\sqrt5$. Point of contact = foot of perpendicular from the centre.",
   r"$\dfrac{x-4}{1}=\dfrac{y+3}{-2}=-\dfrac{4+6-5}{1+4}=-1\Rightarrow x=3,\ y=-1$.",
   r"<b>Answer:</b> $(3,-1)$."]),
 (P, r"The value of $c$ for which the line $y=x+c$ touches the circle $x^2+y^2=8$ is",
  r"$\pm4$", [r"$\pm2\sqrt2$", r"$\pm8$", r"$\pm2$"],
  [r"Condition of tangency: $c^2=a^2(1+m^2)$.",
   r"Here $m=1$ and $a^2=8$.",
   r"$c^2=8\times2=16$.",
   r"<b>Answer:</b> $c=\pm4$."]),
], tip=r"Length of tangent from a point $=\sqrt{S_1}$ — just put the point into the circle's equation (with $x^2,y^2$ coefficients 1).")

topic(T, "two-circles", "Two Circles and Common Tangents",
r"""<p>Let $d$ = distance between centres, $r_1,r_2$ = radii.</p>
<ul><li>$d>r_1+r_2$: separate — <b>4</b> common tangents.</li>
<li>$d=r_1+r_2$: touch externally — <b>3</b>.</li>
<li>$|r_1-r_2|<d<r_1+r_2$: intersect — <b>2</b>.</li>
<li>$d=|r_1-r_2|$: touch internally — <b>1</b>.</li>
<li>$d<|r_1-r_2|$: one inside the other — <b>0</b>.</li></ul>""",
[["Separate", r"d>r_1+r_2\ \Rightarrow\ 4"], ["Touch externally", r"d=r_1+r_2\ \Rightarrow\ 3"], ["Intersect", r"|r_1-r_2|<d<r_1+r_2\ \Rightarrow\ 2"], ["Touch internally", r"d=|r_1-r_2|\ \Rightarrow\ 1"]],
[
 ("MHT-CET 2025 · 19 Apr (M)", r"The number of common tangents that can be drawn to the circles $x^2+y^2-6x=0$ and $x^2+y^2+6x+2y+1=0$ is",
  r"$4$", [r"$3$", r"$2$", r"$1$"],
  [r"Circle 1: centre $(3,0)$, $r_1=3$. Circle 2: centre $(-3,-1)$, $r_2=\sqrt{9+1-1}=3$.",
   r"$d=\sqrt{6^2+1^2}=\sqrt{37}\approx6.08$.",
   r"$r_1+r_2=6<d$: the circles are separate.",
   r"<b>Answer:</b> $4$ common tangents."]),
 ("MHT-CET 2024 · 15 May (M)", r"The number of common tangents to the circles $x^2+y^2-x=0$ and $x^2+y^2+x=0$ is",
  r"$3$", [r"$1$", r"$2$", r"$4$"],
  [r"Circle 1: centre $\left(\dfrac12,0\right)$, $r_1=\dfrac12$. Circle 2: centre $\left(-\dfrac12,0\right)$, $r_2=\dfrac12$.",
   r"$d=1$ and $r_1+r_2=1$.",
   r"$d=r_1+r_2$: they touch externally (at the origin).",
   r"<b>Answer:</b> $3$ common tangents."]),
 (P, r"The circles $x^2+y^2=16$ and $x^2+y^2-6x+8=0$",
  r"touch internally", [r"touch externally", r"intersect at two points", r"are separate"],
  [r"Circle 1: centre $(0,0)$, $r_1=4$. Circle 2: centre $(3,0)$, $r_2=\sqrt{9-8}=1$.",
   r"$d=3$; $\ r_1+r_2=5$ and $|r_1-r_2|=3$.",
   r"$d=|r_1-r_2|$.",
   r"<b>Answer:</b> they touch internally (only 1 common tangent)."]),
], tip=r"Compute $d$, $r_1+r_2$ and $|r_1-r_2|$ — then read the number of common tangents from the table (4, 3, 2, 1, 0).")

write(T, "hsc-11-maths-1-ch6-circle", "Circle")
