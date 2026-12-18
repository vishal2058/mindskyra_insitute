#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 7 – Conic Sections (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "parabola", "Parabola",
r"""<h4>Standard parabola $y^2=4ax$ ($a>0$)</h4>
<ul><li>Vertex $(0,0)$, focus $S(a,0)$, directrix $x=-a$, axis: X-axis.</li>
<li>Latus rectum: length $4a$, ends $(a,\pm2a)$.</li>
<li>Focal distance of $P(x_1,y_1)$: $SP=x_1+a$ (distance to the directrix).</li>
<li>Parametric point: $(at^2,\,2at)$.</li></ul>
<h4>The other three positions</h4>
<p>$y^2=-4ax$ (opens left), $\ x^2=4ay$ (opens up: focus $(0,a)$, directrix $y=-a$, focal distance $y_1+a$), $\ x^2=-4ay$ (opens down).</p>
<h4>Tangent and normal to $y^2=4ax$</h4>
<p>Tangent with slope $m$: $y=mx+\dfrac am$. Normal with slope $m$: $y=mx-2am-am^3$.</p>""",
[["Focus, directrix", r"y^2=4ax:\ S(a,0),\ x=-a"], ["Latus rectum", r"4a"], ["Focal distance", r"SP=x_1+a"], ["Tangent (slope m)", r"y=mx+\dfrac am"], ["Normal (slope m)", r"y=mx-2am-am^3"]],
[
 ("MHT-CET 2026 · 19 May (E)", r"The equation of the common tangent to the parabolas $y^2=4x$ and $x^2=32y$ is",
  r"$x+2y+4=0$", [r"$x-2y+4=0$", r"$2x+y+4=0$", r"$x+2y-4=0$"],
  [r"Any tangent to $y^2=4x$ ($a=1$): $y=mx+\dfrac1m$.",
   r"For $x^2=32y$, put $y=mx+c$: $x^2-32mx-32c=0$ must have equal roots ⇒ $(32m)^2+128c=0\Rightarrow c=-8m^2$.",
   r"Equal intercepts: $\dfrac1m=-8m^2\Rightarrow m^3=-\dfrac18\Rightarrow m=-\dfrac12$, $c=-2$.",
   r"<b>Answer:</b> $y=-\dfrac x2-2$, i.e. $x+2y+4=0$."]),
 ("MHT-CET 2020 · 13 Oct (E)", r"The focal distance of the point $(4,4)$ on the parabola with vertex at $(0,0)$ and symmetric about the Y-axis is",
  r"$5$", [r"$4$", r"$3$", r"$8$"],
  [r"Symmetric about the Y-axis, vertex at origin: $x^2=4ay$.",
   r"$(4,4)$ lies on it: $16=16a\Rightarrow a=1$.",
   r"For $x^2=4ay$, focal distance $=y_1+a=4+1$.",
   r"<b>Answer:</b> $5$."]),
 ("MHT-CET 2012", r"If the line $2x+y+\lambda=0$ is a normal to the parabola $y^2=8x$, then $\lambda=$",
  r"$-24$", [r"$24$", r"$-8$", r"$12$"],
  [r"$y^2=8x$ has $a=2$. Normal with slope $m$: $y=mx-2am-am^3$.",
   r"The line $y=-2x-\lambda$ has slope $m=-2$.",
   r"Constant term: $-2(2)(-2)-2(-2)^3=8+16=24$, so the normal is $y=-2x+24$.",
   r"<b>Answer:</b> $-\lambda=24\Rightarrow\lambda=-24$."]),
 (P, r"For the parabola $y^2=12x$, the focus and length of latus rectum are",
  r"$(3,0)$ and $12$", [r"$(0,3)$ and $12$", r"$(3,0)$ and $3$", r"$(-3,0)$ and $12$"],
  [r"Compare with $y^2=4ax$: $4a=12\Rightarrow a=3$.",
   r"Focus $=(a,0)=(3,0)$.",
   r"Latus rectum $=4a=12$.",
   r"<b>Answer:</b> $(3,0)$ and $12$."]),
 (P, r"The area of the triangle formed by the vertex and the ends of the latus rectum of $y^2=16x$ is",
  r"$32$ sq. units", [r"$16$ sq. units", r"$64$ sq. units", r"$8$ sq. units"],
  [r"$4a=16\Rightarrow a=4$. Ends of latus rectum: $(4,8)$ and $(4,-8)$; vertex $(0,0)$.",
   r"Base (the latus rectum) $=16$; height = distance of vertex from $x=4$ $=4$.",
   r"Area $=\dfrac12\times16\times4$.",
   r"<b>Answer:</b> $32$ sq. units (in general $2a^2$)."]),
], tip=r"Focal distance = distance from the directrix: $x_1+a$ for $y^2=4ax$, $y_1+a$ for $x^2=4ay$.")

topic(T, "ellipse", "Ellipse",
r"""<h4>$\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ with $a>b$</h4>
<ul><li>$b^2=a^2(1-e^2)$, so $e=\sqrt{1-\dfrac{b^2}{a^2}}$ and $0<e<1$.</li>
<li>Foci $(\pm ae,0)$, directrices $x=\pm\dfrac ae$, latus rectum $\dfrac{2b^2}{a}$.</li>
<li>Major axis $2a$, minor axis $2b$. Sum of focal distances $SP+S'P=2a$.</li>
<li>Parametric point (eccentric angle $\theta$): $(a\cos\theta,\,b\sin\theta)$.</li></ul>
<p>If $b>a$ the major axis is along the Y-axis: use $a^2=b^2(1-e^2)$ and foci $(0,\pm be)$.</p>
<h4>Shifted ellipse</h4><p>Complete the squares to reach $\dfrac{(x-h)^2}{A}+\dfrac{(y-k)^2}{B}=1$; centre $(h,k)$.</p>""",
[["Eccentricity", r"e=\sqrt{1-\dfrac{b^2}{a^2}}"], ["Foci", r"(\pm ae,0)"], ["Latus rectum", r"\dfrac{2b^2}{a}"], ["Focal sum", r"SP+S'P=2a"], ["Parametric", r"(a\cos\theta,\ b\sin\theta)"]],
[
 ("MHT-CET 2026 · 19 May (E)", r"The point on the ellipse $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$ which is equidistant from its foci is",
  r"$(0,3)$", [r"$(5,0)$", r"$(3,0)$", r"$(0,5)$"],
  [r"Foci are $(\pm4,0)$ (since $c^2=25-9=16$).",
   r"Points equidistant from $(4,0)$ and $(-4,0)$ lie on the Y-axis.",
   r"The ellipse meets the Y-axis at $(0,\pm3)$; $(0,5)$ is not on it.",
   r"<b>Answer:</b> $(0,3)$."]),
 ("MHT-CET 2026 · 13 May (M)", r"In an ellipse, $OB$ is the semi-minor axis, $S$ and $S'$ are its foci ($a>b$) and $\angle SBS'$ is a right angle. The eccentricity of the ellipse is",
  r"$\dfrac1{\sqrt2}$", [r"$\dfrac12$", r"$\dfrac13$", r"$\dfrac1{\sqrt3}$"],
  [r"$B=(0,b)$, $S=(ae,0)$, $S'=(-ae,0)$. By symmetry $\angle SBO=45^\circ$, so $OB=OS$: $b=ae$.",
   r"Also $b^2=a^2(1-e^2)$.",
   r"$a^2e^2=a^2(1-e^2)\Rightarrow2e^2=1$.",
   r"<b>Answer:</b> $e=\dfrac1{\sqrt2}$."]),
 ("MHT-CET 2025 · 19 Apr (E)", r"The eccentricity of the ellipse $9x^2+5y^2-30y=0$ is",
  r"$\dfrac23$", [r"$\dfrac{\sqrt5}{3}$", r"$\dfrac13$", r"$\dfrac{3}{4}$"],
  [r"Complete the square: $9x^2+5(y^2-6y+9)=45\Rightarrow9x^2+5(y-3)^2=45$.",
   r"Divide by 45: $\dfrac{x^2}{5}+\dfrac{(y-3)^2}{9}=1$ — major axis along Y ($9>5$).",
   r"$e=\sqrt{1-\dfrac59}=\sqrt{\dfrac49}$.",
   r"<b>Answer:</b> $\dfrac23$."]),
 ("MHT-CET 2025 · 23 Apr (E)", r"The foci of the conic $25x^2+16y^2-150x=175$ are",
  r"$(3,\pm3)$", [r"$(\pm3,3)$", r"$(3,\pm4)$", r"$(0,\pm3)$"],
  [r"Complete the square: $25(x^2-6x+9)+16y^2=175+225\Rightarrow25(x-3)^2+16y^2=400$.",
   r"$\dfrac{(x-3)^2}{16}+\dfrac{y^2}{25}=1$: centre $(3,0)$, major axis vertical ($25>16$).",
   r"$c=\sqrt{25-16}=3$, so foci are $3$ units above and below the centre.",
   r"<b>Answer:</b> $(3,3)$ and $(3,-3)$."]),
 ("MHT-CET 2025 · 5 May (E)", r"The eccentric angle of the point $P(-6,2)$ of the ellipse $\dfrac{x^2}{48}+\dfrac{y^2}{16}=1$ is",
  r"$150^\circ$", [r"$30^\circ$", r"$135^\circ$", r"$120^\circ$"],
  [r"$a=\sqrt{48}=4\sqrt3$, $b=4$. Point $=(a\cos\theta,b\sin\theta)$.",
   r"$\cos\theta=\dfrac{-6}{4\sqrt3}=-\dfrac{\sqrt3}{2}$ and $\sin\theta=\dfrac24=\dfrac12$.",
   r"$\cos$ negative, $\sin$ positive ⇒ Q-II angle with reference $30^\circ$.",
   r"<b>Answer:</b> $150^\circ$."]),
 ("MHT-CET 2025 · 25 Apr (M)", r"The eccentricity of the curve represented by $x=3(\cos t+\sin t)$, $y=4(\cos t-\sin t)$ is",
  r"$\dfrac{\sqrt7}{4}$", [r"$\dfrac{7}{16}$", r"$\dfrac{\sqrt7}{3}$", r"$\dfrac34$"],
  [r"$\dfrac{x^2}{9}+\dfrac{y^2}{16}=(\cos t+\sin t)^2+(\cos t-\sin t)^2=2$.",
   r"So $\dfrac{x^2}{18}+\dfrac{y^2}{32}=1$ — major axis along Y.",
   r"$e=\sqrt{1-\dfrac{18}{32}}=\sqrt{\dfrac{14}{32}}=\sqrt{\dfrac7{16}}$.",
   r"<b>Answer:</b> $\dfrac{\sqrt7}{4}$."]),
 ("MHT-CET 2020 · 13 Oct (M)", r"The co-ordinates of the foci of the ellipse $16x^2+9y^2=144$ are",
  r"$(0,\pm\sqrt7)$", [r"$(\pm\sqrt7,0)$", r"$(0,\pm5)$", r"$(\pm5,0)$"],
  [r"Divide by 144: $\dfrac{x^2}{9}+\dfrac{y^2}{16}=1$ — the bigger number is under $y^2$.",
   r"Major axis along Y: $c^2=16-9=7$.",
   r"Foci lie on the Y-axis at distance $\sqrt7$.",
   r"<b>Answer:</b> $(0,\pm\sqrt7)$."]),
], tip=r"Find which denominator is bigger first — that decides whether the foci are on the X-axis or the Y-axis.")

topic(T, "hyperbola", "Hyperbola",
r"""<h4>$\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1$</h4>
<ul><li>$b^2=a^2(e^2-1)$, so $e=\sqrt{1+\dfrac{b^2}{a^2}}$ and $e>1$.</li>
<li>Foci $(\pm ae,0)$, directrices $x=\pm\dfrac ae$, latus rectum $\dfrac{2b^2}{a}$.</li>
<li>Transverse axis $2a$, conjugate axis $2b$. $|SP-S'P|=2a$.</li>
<li>Rectangular hyperbola: $a=b$, so $e=\sqrt2$.</li>
<li>Parametric point: $(a\sec\theta,\,b\tan\theta)$.</li></ul>""",
[["Eccentricity", r"e=\sqrt{1+\dfrac{b^2}{a^2}}"], ["Foci", r"(\pm ae,0)"], ["Focal difference", r"|SP-S'P|=2a"], ["Rectangular", r"e=\sqrt2"]],
[
 ("MHT-CET 2026 · 12 May (E)", r"The equation $16x^2-3y^2-32x+12y-44=0$ represents a hyperbola whose eccentricity is",
  r"$\sqrt{\dfrac{19}{3}}$", [r"$\sqrt{\dfrac{19}{16}}$", r"$\dfrac{19}{3}$", r"$\sqrt{\dfrac{13}{3}}$"],
  [r"Complete the squares: $16(x^2-2x+1)-3(y^2-4y+4)=44+16-12$.",
   r"$16(x-1)^2-3(y-2)^2=48\Rightarrow\dfrac{(x-1)^2}{3}-\dfrac{(y-2)^2}{16}=1$.",
   r"$a^2=3$, $b^2=16$: $e=\sqrt{1+\dfrac{16}{3}}$.",
   r"<b>Answer:</b> $e=\sqrt{\dfrac{19}{3}}$ (centre $(1,2)$)."]),
 ("MHT-CET 2025 · 22 Apr (E)", r"The foci of a hyperbola coincide with the foci of the ellipse $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. The equation of the hyperbola with eccentricity $2$ is",
  r"$\dfrac{x^2}{4}-\dfrac{y^2}{12}=1$", [r"$\dfrac{x^2}{12}-\dfrac{y^2}{4}=1$", r"$\dfrac{x^2}{4}-\dfrac{y^2}{16}=1$", r"$\dfrac{x^2}{16}-\dfrac{y^2}{4}=1$"],
  [r"Ellipse foci: $c=\sqrt{25-9}=4$, i.e. $(\pm4,0)$.",
   r"Hyperbola: $ae=4$ with $e=2$ ⇒ $a=2$.",
   r"$b^2=a^2(e^2-1)=4\times3=12$.",
   r"<b>Answer:</b> $\dfrac{x^2}{4}-\dfrac{y^2}{12}=1$."]),
 ("MHT-CET 2020 · 15 Oct (M)", r"If the foci of the ellipse $\dfrac{x^2}{16}+\dfrac{y^2}{b^2}=1$ and the hyperbola $\dfrac{x^2}{144}-\dfrac{y^2}{81}=\dfrac1{25}$ coincide, then $b^2=$",
  r"$7$", [r"$9$", r"$5$", r"$1$"],
  [r"Hyperbola: multiply by 25: $\dfrac{x^2}{144/25}-\dfrac{y^2}{81/25}=1$.",
   r"Its $c^2=\dfrac{144+81}{25}=9$, so foci $(\pm3,0)$.",
   r"Ellipse: $c^2=16-b^2=9$.",
   r"<b>Answer:</b> $b^2=7$."]),
 ("MHT-CET 2020 · 20 Oct (M)", r"The centre of the hyperbola $9x^2-36x-16y^2+96y-252=0$ is",
  r"$(2,3)$", [r"$(-2,-3)$", r"$(3,2)$", r"$(2,-3)$"],
  [r"Group: $9(x^2-4x)-16(y^2-6y)=252$.",
   r"Complete squares: $9(x-2)^2-36-16(y-3)^2+144=252$.",
   r"$9(x-2)^2-16(y-3)^2=144$, so the centre is where $x-2=0$, $y-3=0$.",
   r"<b>Answer:</b> $(2,3)$."]),
 ("MHT-CET 2020 · 19 Oct (M)", r"The eccentricity of a rectangular hyperbola is",
  r"$\sqrt2$", [r"$2$", r"$\dfrac1{\sqrt2}$", r"$1$"],
  [r"Rectangular hyperbola: $a=b$.",
   r"$e^2=1+\dfrac{b^2}{a^2}=1+1=2$.",
   r"$e=\sqrt2$.",
   r"<b>Answer:</b> $\sqrt2$."]),
 ("MHT-CET 2019 · 3 May (M)", r"The eccentricity of the hyperbola $25x^2-9y^2=225$ is",
  r"$\dfrac{\sqrt{34}}{3}$", [r"$\dfrac{\sqrt{34}}{5}$", r"$\dfrac43$", r"$\dfrac{5}{3}$"],
  [r"Divide by 225: $\dfrac{x^2}{9}-\dfrac{y^2}{25}=1$.",
   r"$a^2=9$, $b^2=25$.",
   r"$e=\sqrt{1+\dfrac{25}{9}}=\sqrt{\dfrac{34}{9}}$.",
   r"<b>Answer:</b> $\dfrac{\sqrt{34}}{3}$."]),
], tip=r"Ellipse: $c^2=a^2-b^2$. Hyperbola: $c^2=a^2+b^2$. Mixing these up is the most common mistake.")

topic(T, "tangents", "Tangents to Ellipse and Hyperbola",
r"""<ul><li>Tangent at $(x_1,y_1)$: ellipse $\dfrac{xx_1}{a^2}+\dfrac{yy_1}{b^2}=1$; hyperbola $\dfrac{xx_1}{a^2}-\dfrac{yy_1}{b^2}=1$.</li>
<li>$y=mx+c$ touches the ellipse if $c^2=a^2m^2+b^2$, and the hyperbola if $c^2=a^2m^2-b^2$.</li>
<li>Chord of contact from $(x_1,y_1)$ has the same form as the tangent at $(x_1,y_1)$.</li></ul>""",
[["Ellipse tangency", r"c^2=a^2m^2+b^2"], ["Hyperbola tangency", r"c^2=a^2m^2-b^2"], ["Tangent at a point (ellipse)", r"\dfrac{xx_1}{a^2}+\dfrac{yy_1}{b^2}=1"]],
[
 ("MHT-CET 2026 · 20 May (M)", r"If the line $4x-3y+k=0$ touches the ellipse $5x^2+9y^2=45$, then the value of $k$ is",
  r"$\pm3\sqrt{21}$", [r"$21$", r"$\pm3$", r"$63$"],
  [r"Ellipse: $\dfrac{x^2}{9}+\dfrac{y^2}{5}=1$, so $a^2=9$, $b^2=5$.",
   r"Line: $y=\dfrac43x+\dfrac k3$, so $m=\dfrac43$ and $c=\dfrac k3$.",
   r"$c^2=a^2m^2+b^2=9\cdot\dfrac{16}{9}+5=21\Rightarrow\dfrac{k^2}{9}=21$.",
   r"<b>Answer:</b> $k^2=189\Rightarrow k=\pm3\sqrt{21}$."]),
 ("MHT-CET 2026 · 15 Apr (M)", r"If the line $4x+3y=7$ touches the hyperbola $x^2-y^2=7$, then the sum of the co-ordinates of the point of contact is",
  r"$1$", [r"$7$", r"$-1$", r"$5$"],
  [r"Tangent at $(x_1,y_1)$ to $x^2-y^2=7$: $xx_1-yy_1=7$.",
   r"Compare with $4x+3y=7$: $x_1=4$, $-y_1=3\Rightarrow y_1=-3$.",
   r"Check: $16-9=7$ ✔ — the point lies on the hyperbola.",
   r"<b>Answer:</b> $x_1+y_1=4+(-3)=1$."]),
 ("MHT-CET 2026 · 14 May (E)", r"Tangents are drawn from the point $P(3,4)$ to the ellipse $\dfrac{x^2}{9}+\dfrac{y^2}{4}=1$, touching it at $A$ and $B$. The length of $AB$ is",
  r"$\dfrac{8\sqrt{10}}{5}$", [r"$\dfrac{4\sqrt2}{5}$", r"$\dfrac{16\sqrt2}{5}$", r"$\dfrac{9\sqrt{10}}{5}$"],
  [r"$AB$ is the chord of contact: $\dfrac{3x}{9}+\dfrac{4y}{4}=1$, i.e. $x=3-3y$.",
   r"Put in the ellipse: $(1-y)^2+\dfrac{y^2}{4}=1\Rightarrow\dfrac54y^2-2y=0\Rightarrow y=0$ or $\dfrac85$.",
   r"$A(3,0)$, $B\left(-\dfrac95,\dfrac85\right)$: $AB=\sqrt{\left(\dfrac{24}{5}\right)^2+\left(\dfrac85\right)^2}=\dfrac{\sqrt{640}}{5}$.",
   r"<b>Answer:</b> $\dfrac{8\sqrt{10}}{5}$."]),
], tip=r"Tangent at a known point: replace $x^2\to xx_1$, $y^2\to yy_1$. For a given slope, use $c^2=a^2m^2\pm b^2$.")

write(T, "hsc-11-maths-1-ch7-conic-sections", "Conic Sections")
