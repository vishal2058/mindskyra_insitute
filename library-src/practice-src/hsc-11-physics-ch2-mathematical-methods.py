#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 2 – Mathematical Methods (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "vector-addition", "Vectors & Vector Addition",
r"""<p>A vector has magnitude and direction. In components, $\vec A=A_x\hat i+A_y\hat j+A_z\hat k$ and $|\vec A|=\sqrt{A_x^2+A_y^2+A_z^2}$.</p>
<h4>Resultant of two vectors at angle θ</h4><ul><li>$R^2=A^2+B^2+2AB\cos\theta$; maximum $A+B$ ($\theta=0$), minimum $|A-B|$ ($\theta=180^\circ$).</li>
<li>Two equal vectors: $R=2A\cos\dfrac\theta2$ — so $R=A$ when $\theta=120^\circ$ and $R=\sqrt3A$ when $\theta=60^\circ$.</li></ul>""",
[["Magnitude", r"|\vec A|=\sqrt{A_x^2+A_y^2+A_z^2}"], ["Resultant", r"R=\sqrt{A^2+B^2+2AB\cos\theta}"], ["Direction of resultant", r"\tan\alpha=\dfrac{B\sin\theta}{A+B\cos\theta}"],
 ["Equal vectors", r"R=2A\cos\dfrac\theta2"], ["Unit vector", r"\hat A=\dfrac{\vec A}{|\vec A|}"], ["Direction cosines", r"\cos\alpha=\dfrac{A_x}{|\vec A|}"]],
[
 ("MHT-CET 2020 · 13 Oct (E)", r"Two equal forces $F$ give a resultant of $\sqrt3F$. The angle between them is",
  r"$60^\circ$", [r"$30^\circ$", r"$90^\circ$", r"$120^\circ$"],
  [r"$2F\cos\dfrac\theta2=\sqrt3F\Rightarrow\cos\dfrac\theta2=\dfrac{\sqrt3}2$", r"$\dfrac\theta2=30^\circ\Rightarrow\theta=60^\circ$"]),
 ("MHT-CET 2020 · 16 Oct (M)", r"Two equal vectors have a resultant equal in magnitude to either of them. The angle between them is",
  r"$120^\circ$", [r"$60^\circ$", r"$90^\circ$", r"$180^\circ$"],
  [r"$2A\cos\dfrac\theta2=A\Rightarrow\cos\dfrac\theta2=\dfrac12$", r"$\theta=120^\circ$"]),
 ("MHT-CET 2019 · 2 May (M)", r"The resultant of vectors $\vec a$ and $\vec b$ has magnitude $\sqrt{a^2+b^2}$. The angle between them is",
  r"$90^\circ$", [r"$0^\circ$", r"$60^\circ$", r"$45^\circ$"],
  [r"$2ab\cos\theta=0\Rightarrow\theta=90^\circ$"]),
 ("MHT-CET 2020 · 13 Oct (E)", r"Two forces add up to $18\ \text{N}$ in magnitude, and their resultant of $12\ \text{N}$ is perpendicular to the smaller force. The forces are",
  r"$5\ \text{N}$ and $13\ \text{N}$", [r"$6\ \text{N}$ and $12\ \text{N}$", r"$8\ \text{N}$ and $10\ \text{N}$", r"$9\ \text{N}$ and $9\ \text{N}$"],
  [r"Resultant ⟂ smaller force P: $Q^2=P^2+R^2$", r"$(18-P)^2=P^2+144\Rightarrow324-36P=144\Rightarrow P=5,\ Q=13$"]),
 ("MHT-CET 2025 · 19 Apr (E)", r"The resultant of $\vec P$ and $\vec Q$ is $\vec R$. When $\vec Q$ is doubled, the new resultant is perpendicular to $\vec P$. Then $|\vec R|$ equals",
  r"$Q$", [r"$P$", r"$2Q$", r"$\sqrt{P^2+Q^2}$"],
  [r"New resultant ⟂ $\vec P$: $P+2Q\cos\theta=0\Rightarrow\cos\theta=-\dfrac{P}{2Q}$", r"$R^2=P^2+Q^2+2PQ\cos\theta=P^2+Q^2-P^2=Q^2$"]),
 ("MHT-CET 2026 · 18 Apr (E)", r"For $\vec A=0.6\hat i+m\hat j$ to be a unit vector, $m$ must be",
  r"$0.8$", [r"$0.4$", r"$0.6$", r"$1$"],
  [r"$0.36+m^2=1\Rightarrow m=0.8$"]),
 ("MHT-CET 2020 · 19 Oct (E)", r"The angle that $\vec A=4\hat i+3\hat k$ makes with the $x$-axis is",
  r"$\cos^{-1}(0.8)$", [r"$\cos^{-1}(0.6)$", r"$\tan^{-1}\left(\dfrac43\right)$", r"$45^\circ$"],
  [r"$|\vec A|=5$; $\ \cos\alpha=\dfrac45=0.8$"]),
 ("MHT-CET 2026 · 14 May (M)", r"A $6$-unit vector is added to a vector along the $x$-axis, and the resultant lies along the $y$-axis with magnitude $3\sqrt3$. The vector along the $x$-axis has magnitude",
  r"$3$", [r"$6$", r"$3\sqrt3$", r"$9$"],
  [r"The 6-unit vector must have components $(-a,\,3\sqrt3)$ to cancel the $x$-vector $a$", r"$a^2+27=36\Rightarrow a=3$"]),
 ("Practice (CET pattern)", r"The maximum and minimum resultants of two forces are $14\ \text{N}$ and $4\ \text{N}$. The forces are",
  r"$9\ \text{N}$ and $5\ \text{N}$", [r"$10\ \text{N}$ and $4\ \text{N}$", r"$7\ \text{N}$ and $7\ \text{N}$", r"$12\ \text{N}$ and $2\ \text{N}$"],
  [r"$A+B=14$, $A-B=4\Rightarrow A=9,\ B=5$"]),
], tip=r"Equal vectors: $R=2A\cos(\theta/2)$ — instant answers for 60°, 90° and 120°.")

topic(T, "dot-product", "Scalar (Dot) Product",
r"""<p>$\vec A\cdot\vec B=AB\cos\theta=A_xB_x+A_yB_y+A_zB_z$ — a scalar.</p>
<ul><li>Perpendicular vectors: $\vec A\cdot\vec B=0$. Component of $\vec A$ along $\vec B$: $\dfrac{\vec A\cdot\vec B}{|\vec B|}$.</li>
<li>If $(\vec A+\vec B)\perp(\vec A-\vec B)$ then $|\vec A|=|\vec B|$. If $|\vec A+\vec B|=|\vec A-\vec B|$ then $\vec A\perp\vec B$.</li></ul>""",
[["Dot product", r"\vec A\cdot\vec B=AB\cos\theta=A_xB_x+A_yB_y+A_zB_z"], ["Angle", r"\cos\theta=\dfrac{\vec A\cdot\vec B}{AB}"], ["Projection", r"A_B=\dfrac{\vec A\cdot\vec B}{|\vec B|}"],
 ["Work", r"W=\vec F\cdot\vec s"]],
[
 ("MHT-CET 2026 · 13 May (E)", r"For $\vec p=2\hat i+\lambda\hat j+\hat k$ and $\vec q=4\hat i-2\hat j+2\hat k$ to be perpendicular, $\lambda$ must be",
  r"$5$", [r"$-5$", r"$3$", r"$4$"],
  [r"$\vec p\cdot\vec q=8-2\lambda+2=0\Rightarrow\lambda=5$"]),
 ("MHT-CET 2026 · 12 May (M)", r"$5\hat i+2\hat j$ and $a\hat i+3\hat j$ are perpendicular. Then $a$ is",
  r"$-1.2$", [r"$1.2$", r"$-0.6$", r"$6$"],
  [r"$5a+6=0\Rightarrow a=-\dfrac65$"]),
 ("Practice (CET pattern)", r"The angle between $\hat i+\hat j$ and $\hat j+\hat k$ is",
  r"$60^\circ$", [r"$45^\circ$", r"$90^\circ$", r"$30^\circ$"],
  [r"Dot product $=1$; each magnitude $=\sqrt2$", r"$\cos\theta=\dfrac12\Rightarrow60^\circ$"]),
 ("MHT-CET 2020 · 13 Oct (M)", r"The component of $\vec a=2\hat i+3\hat j$ along $\vec b=\hat i+\hat j$ is",
  r"$\dfrac{5}{\sqrt2}$", [r"$5$", r"$\dfrac52$", r"$\sqrt{13}$"],
  [r"$\dfrac{\vec a\cdot\vec b}{|\vec b|}=\dfrac{2+3}{\sqrt2}$"]),
 ("MHT-CET 2026 · 13 Apr (M)", r"The sum of two forces is perpendicular to their difference. Then the forces",
  r"are equal in magnitude", [r"are perpendicular", r"are parallel", r"have a zero resultant"],
  [r"$(\vec A+\vec B)\cdot(\vec A-\vec B)=A^2-B^2=0$"]),
 ("MHT-CET 2026 · 11 Apr (E)", r"If $|\vec a+\vec b|=|\vec a-\vec b|$, the angle between $\vec a$ and $\vec b$ is",
  r"$90^\circ$", [r"$0^\circ$", r"$45^\circ$", r"$180^\circ$"],
  [r"Squaring: $a^2+b^2+2\vec a\cdot\vec b=a^2+b^2-2\vec a\cdot\vec b\Rightarrow\vec a\cdot\vec b=0$"]),
 ("Practice (CET pattern)", r"A force $\vec F=(3\hat i+4\hat j)\ \text{N}$ moves a body through $\vec s=(2\hat i+\hat j)\ \text{m}$. The work done is",
  r"$10\ \text{J}$", [r"$11\ \text{J}$", r"$5\ \text{J}$", r"$14\ \text{J}$"],
  [r"$W=\vec F\cdot\vec s=6+4=10\ \text{J}$"]),
], tip=r"Perpendicular ⇔ dot product zero. That single check solves most ‘find λ’ questions.")

topic(T, "cross-product", "Vector (Cross) Product",
r"""<p>$|\vec A\times\vec B|=AB\sin\theta$, directed perpendicular to both by the right-hand rule. $\vec A\times\vec B=-\vec B\times\vec A$ and $\vec A\times\vec A=0$.</p>
<p>$|\vec A\times\vec B|$ is the area of the parallelogram formed by the two vectors. Torque and angular momentum are cross products.</p>""",
[["Magnitude", r"|\vec A\times\vec B|=AB\sin\theta"], ["Unit vectors", r"\hat i\times\hat j=\hat k,\quad \hat j\times\hat k=\hat i,\quad \hat k\times\hat i=\hat j"],
 ["Parallelogram area", r"\text{Area}=|\vec A\times\vec B|"], ["Cross vs dot", r"\tan\theta=\dfrac{|\vec A\times\vec B|}{\vec A\cdot\vec B}"]],
[
 ("MHT-CET 2026 · 15 May (M)", r"For two vectors, $|\vec a\times\vec b|=\sqrt3\,(\vec a\cdot\vec b)$. The angle between them is",
  r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$90^\circ$"],
  [r"$ab\sin\theta=\sqrt3\,ab\cos\theta\Rightarrow\tan\theta=\sqrt3$"]),
 ("MHT-CET 2026 · 20 Apr (M)", r"The area of the parallelogram formed by $\vec a=\hat i+2\hat j$ and $\vec b=3\hat i+\hat j$ is",
  r"$5$ square units", [r"$7$ square units", r"$\sqrt{50}$ square units", r"$1$ square unit"],
  [r"$\vec a\times\vec b=(1\cdot1-2\cdot3)\hat k=-5\hat k$", r"Area $=5$"]),
 ("MHT-CET 2025 · 25 Apr (M)", r"Two vectors of magnitudes $5\sqrt3$ and $10$ make an angle of $30^\circ$. The magnitude of their cross product is",
  r"$25\sqrt3$", [r"$75$", r"$50\sqrt3$", r"$25$"],
  [r"$5\sqrt3\times10\times\sin30^\circ=25\sqrt3$"]),
 ("Practice (CET pattern)", r"$\hat j\times\hat i$ equals",
  r"$-\hat k$", [r"$\hat k$", r"zero", r"$\hat i$"],
  [r"$\hat i\times\hat j=\hat k$, and reversing the order changes the sign"]),
 ("Practice (CET pattern)", r"The cross product of two parallel vectors is",
  r"a null vector", [r"a unit vector", r"equal to their dot product", r"maximum"],
  [r"$\sin0^\circ=0$"]),
], tip=r"Order matters in cross products: $\vec A\times\vec B=-\vec B\times\vec A$.")

topic(T, "calculus", "Calculus Basics for Physics",
r"""<p>Velocity is the rate of change of position: $v=\dfrac{dx}{dt}$; acceleration $a=\dfrac{dv}{dt}$. Going back, displacement is the area under the $v$–$t$ curve: $x=\int v\,dt$.</p>
<p>Useful rules: $\dfrac{d}{dt}(t^n)=nt^{n-1}$ and $\int t^n\,dt=\dfrac{t^{n+1}}{n+1}$.</p>""",
[["Derivative", r"\dfrac{d}{dt}t^n=nt^{n-1}"], ["Integral", r"\int t^n\,dt=\dfrac{t^{n+1}}{n+1}+C"], ["Kinematics", r"v=\dfrac{dx}{dt},\quad a=\dfrac{dv}{dt},\quad x=\int v\,dt"]],
[
 ("Practice (CET pattern)", r"A particle moves as $x=3t^2+2t$ (SI units). Its velocity at $t=2\ \text{s}$ is",
  r"$14\ \text{m/s}$", [r"$16\ \text{m/s}$", r"$12\ \text{m/s}$", r"$6\ \text{m/s}$"],
  [r"$v=\dfrac{dx}{dt}=6t+2=14\ \text{m/s}$"]),
 ("MHT-CET 2023 · 14 May (E)", r"The position of a particle is $x=t^3-6t^2+3t$. Its acceleration is zero at",
  r"$t=2\ \text{s}$", [r"$t=1\ \text{s}$", r"$t=3\ \text{s}$", r"$t=0$"],
  [r"$v=3t^2-12t+3$, $\ a=6t-12=0\Rightarrow t=2\ \text{s}$"]),
 ("Practice (CET pattern)", r"A particle starts from the origin with velocity $v=3t^2\ \text{m/s}$. Its displacement in the first $2\ \text{s}$ is",
  r"$8\ \text{m}$", [r"$12\ \text{m}$", r"$6\ \text{m}$", r"$4\ \text{m}$"],
  [r"$x=\int_0^2 3t^2\,dt=\left[t^3\right]_0^2=8\ \text{m}$"]),
], tip=r"Differentiate to go x → v → a; integrate to come back.")

write(T, "hsc-11-physics-ch2-mathematical-methods", "Mathematical Methods")
