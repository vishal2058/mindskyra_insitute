#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 1 – Complex Numbers (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "iota", "Powers of i and Algebra of Complex Numbers",
r"""<h4>Powers of $i$ repeat every 4</h4>
<p>$i=\sqrt{-1}$, $\ i^2=-1$, $\ i^3=-i$, $\ i^4=1$. To find $i^n$, divide $n$ by 4 and use the remainder: $i^{4k+r}=i^r$.</p>
<ul><li>Sum of any 4 consecutive powers of $i$ is $0$.</li>
<li>$\dfrac{1+i}{1-i}=i$ and $\dfrac{1-i}{1+i}=-i$; $\ (1+i)^2=2i$, $(1-i)^2=-2i$.</li></ul>
<h4>Algebra</h4>
<p>$z=a+ib$: real part $a$, imaginary part $b$. Two complex numbers are equal only if real parts are equal <b>and</b> imaginary parts are equal. To divide, multiply top and bottom by the conjugate of the bottom.</p>""",
[["Cycle of i", r"i^{4k}=1,\ i^{4k+1}=i,\ i^{4k+2}=-1,\ i^{4k+3}=-i"], ["Useful ratio", r"\dfrac{1+i}{1-i}=i"], ["Squares", r"(1\pm i)^2=\pm2i"]],
[
 ("MHT-CET 2022 · 5 Aug (E)", r"The value of $\dfrac{i^{592}+i^{590}+i^{588}+i^{586}+i^{584}}{i^{582}+i^{580}+i^{578}+i^{576}+i^{574}}$ is",
  r"$-1$", [r"$1$", r"$i$", r"$-i$"],
  [r"Take out the smallest power: numerator $=i^{584}(i^8+i^6+i^4+i^2+1)$.",
   r"Denominator $=i^{574}(i^8+i^6+i^4+i^2+1)$ — the same bracket.",
   r"Ratio $=i^{584-574}=i^{10}$; $10=4\times2+2$, so $i^{10}=i^2$.",
   r"<b>Answer:</b> $-1$."]),
 ("MHT-CET 2022 · 10 Aug (M)", r"If $\left(\dfrac{1-i}{1+i}\right)^{100}=a+ib$, where $a,b\in\mathbb R$, then",
  r"$a=1,\ b=0$", [r"$a=0,\ b=1$", r"$a=-1,\ b=0$", r"$a=0,\ b=-1$"],
  [r"$\dfrac{1-i}{1+i}=\dfrac{(1-i)^2}{(1+i)(1-i)}=\dfrac{-2i}{2}=-i$.",
   r"$(-i)^{100}=i^{100}$ (even power).",
   r"$100$ is a multiple of 4, so $i^{100}=1=1+0i$.",
   r"<b>Answer:</b> $a=1$, $b=0$."]),
 ("MHT-CET 2026 · 19 Apr (M)", r"The smallest positive integer $n$ for which $\left(\dfrac{1+i}{1-i}\right)^n=1$ is",
  r"$4$", [r"$2$", r"$8$", r"$1$"],
  [r"$\dfrac{1+i}{1-i}=\dfrac{(1+i)^2}{1-i^2}=\dfrac{2i}{2}=i$.",
   r"We need $i^n=1$.",
   r"$i^1=i,\ i^2=-1,\ i^3=-i,\ i^4=1$ — the first time it is 1 is $n=4$.",
   r"<b>Answer:</b> $4$."]),
 ("MHT-CET 2026 · 14 May (M)", r"If $x=\dfrac{25}{3-4i}$, then $2x^3-11x^2+44x+27=$",
  r"$2$", [r"$27$", r"$0$", r"$-2$"],
  [r"$x=\dfrac{25(3+4i)}{9+16}=3+4i$. So $x-3=4i\Rightarrow(x-3)^2=-16\Rightarrow x^2-6x+25=0$.",
   r"Divide: $2x^3-11x^2+44x+27=(x^2-6x+25)(2x+1)+2$.",
   r"The bracket $x^2-6x+25$ is $0$ for this $x$.",
   r"<b>Answer:</b> $2$."]),
 (P, r"If $(x+iy)(2-3i)=4+i$, then $x+y=$",
  r"$\dfrac{19}{13}$", [r"$\dfrac{5}{13}$", r"$\dfrac{14}{13}$", r"$1$"],
  [r"$x+iy=\dfrac{4+i}{2-3i}=\dfrac{(4+i)(2+3i)}{4+9}$.",
   r"$(4+i)(2+3i)=8+12i+2i+3i^2=5+14i$.",
   r"So $x=\dfrac5{13}$ and $y=\dfrac{14}{13}$.",
   r"<b>Answer:</b> $x+y=\dfrac{19}{13}$."]),
], tip=r"For $i^n$: divide $n$ by 4 and keep only the remainder. Four consecutive powers always add to 0.")

topic(T, "modulus-arg", "Modulus, Argument and Polar Form",
r"""<ul><li>Modulus $|z|=\sqrt{a^2+b^2}$ (distance from the origin).</li>
<li>Argument $\theta$: angle with the positive X-axis, from $\tan\theta=\dfrac ba$ placed in the correct quadrant. Principal value: $-\pi<\theta\le\pi$.</li>
<li>Polar form $z=r(\cos\theta+i\sin\theta)=re^{i\theta}$.</li>
<li>$|z_1z_2|=|z_1||z_2|$, $\ \arg(z_1z_2)=\arg z_1+\arg z_2$; for division the arguments subtract.</li>
<li>De Moivre: $(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta$.</li>
<li>Multiplying by $e^{i\alpha}$ rotates a point anticlockwise by $\alpha$ about the origin.</li></ul>""",
[["Modulus", r"|z|=\sqrt{a^2+b^2}"], ["Polar form", r"z=r(\cos\theta+i\sin\theta)=re^{i\theta}"], ["Product", r"r_1e^{i\theta_1}\cdot r_2e^{i\theta_2}=r_1r_2e^{i(\theta_1+\theta_2)}"], ["De Moivre", r"(\cos\theta+i\sin\theta)^n=\cos n\theta+i\sin n\theta"]],
[
 ("MHT-CET 2021 · 21 Sep (M)", r"The complex number with argument $\dfrac{5\pi}{6}$ at a distance of $2$ units from the origin is",
  r"$-\sqrt3+i$", [r"$\sqrt3-i$", r"$\sqrt3+i$", r"$-\sqrt3-i$"],
  [r"$z=r(\cos\theta+i\sin\theta)$ with $r=2$, $\theta=\dfrac{5\pi}{6}$.",
   r"$\cos\dfrac{5\pi}{6}=-\dfrac{\sqrt3}{2}$ and $\sin\dfrac{5\pi}{6}=\dfrac12$.",
   r"$z=2\left(-\dfrac{\sqrt3}{2}+\dfrac i2\right)$.",
   r"<b>Answer:</b> $-\sqrt3+i$."]),
 ("MHT-CET 2026 · 13 May (E)", r"If $z_1=3e^{\frac{5\pi}{12}i}$ and $z_2=4e^{\frac{\pi}{12}i}$, then $z_1z_2=$",
  r"$12i$", [r"$12$", r"$7i$", r"$-12i$"],
  [r"Multiply the moduli: $3\times4=12$.",
   r"Add the arguments: $\dfrac{5\pi}{12}+\dfrac{\pi}{12}=\dfrac{6\pi}{12}=\dfrac{\pi}{2}$.",
   r"$z_1z_2=12e^{i\pi/2}=12\left(\cos\dfrac\pi2+i\sin\dfrac\pi2\right)=12(0+i)$.",
   r"<b>Answer:</b> $12i$."]),
 ("MHT-CET 2026 · 13 May (M)", r"If $z=\dfrac{\sqrt3+i}{2}$, then the value of $z^{69}$ is",
  r"$-i$", [r"$i$", r"$1$", r"$-1$"],
  [r"$z=\dfrac{\sqrt3}{2}+\dfrac i2=\cos\dfrac{\pi}{6}+i\sin\dfrac{\pi}{6}$.",
   r"De Moivre: $z^{69}=\cos\dfrac{69\pi}{6}+i\sin\dfrac{69\pi}{6}$, and $\dfrac{69\pi}{6}=\dfrac{23\pi}{2}=10\pi+\dfrac{3\pi}{2}$.",
   r"$\cos\dfrac{3\pi}{2}=0$, $\sin\dfrac{3\pi}{2}=-1$.",
   r"<b>Answer:</b> $z^{69}=-i$."]),
 ("MHT-CET 2026 · 12 May (E)", r"The modulus and argument of $(1+i\sqrt3)^8$ are respectively",
  r"$256$ and $\dfrac{2\pi}{3}$", [r"$256$ and $\dfrac{8\pi}{3}$", r"$16$ and $\dfrac{2\pi}{3}$", r"$256$ and $\dfrac{\pi}{3}$"],
  [r"$1+i\sqrt3=2\left(\cos\dfrac\pi3+i\sin\dfrac\pi3\right)$.",
   r"Raise to the 8th power: modulus $2^8=256$, argument $\dfrac{8\pi}{3}$.",
   r"Bring into $(-\pi,\pi]$: $\dfrac{8\pi}{3}-2\pi=\dfrac{2\pi}{3}$.",
   r"<b>Answer:</b> $256$ and $\dfrac{2\pi}{3}$."]),
 ("MHT-CET 2026 · 19 Apr (E)", r"The point $A(5,12)$ is rotated about the origin $O$ in the XY-plane through an angle of $30^\circ$ anticlockwise to a new position $B$. The ordinate of $B$ is",
  r"$\dfrac{5+12\sqrt3}{2}$", [r"$\dfrac{5\sqrt3-12}{2}$", r"$\dfrac{12+5\sqrt3}{2}$", r"$13$"],
  [r"Rotation by $30^\circ$ = multiplying $z=5+12i$ by $\cos30^\circ+i\sin30^\circ=\dfrac{\sqrt3}{2}+\dfrac i2$.",
   r"$(5+12i)\left(\dfrac{\sqrt3}{2}+\dfrac i2\right)=\dfrac{5\sqrt3}{2}+\dfrac{5i}{2}+6\sqrt3\,i-6$.",
   r"Imaginary part (the ordinate) $=\dfrac52+6\sqrt3$.",
   r"<b>Answer:</b> $\dfrac{5+12\sqrt3}{2}$."]),
 ("MHT-CET 2022 · 8 Aug (M)", r"The Cartesian form of the complex number $z=4(\cos300^\circ+i\sin300^\circ)$ is",
  r"$2-2\sqrt3\,i$", [r"$2+2\sqrt3\,i$", r"$-2+2\sqrt3\,i$", r"$2\sqrt3-2i$"],
  [r"$300^\circ=360^\circ-60^\circ$ is in Q-IV.",
   r"$\cos300^\circ=\dfrac12$ and $\sin300^\circ=-\dfrac{\sqrt3}{2}$.",
   r"$z=4\left(\dfrac12-\dfrac{\sqrt3}{2}i\right)$.",
   r"<b>Answer:</b> $2-2\sqrt3\,i$."]),
 ("MHT-CET 2022 · 7 Aug (M)", r"The argument of $\dfrac{1-i\sqrt3}{1+i\sqrt3}$ is",
  r"$-\dfrac{2\pi}{3}$", [r"$\dfrac{2\pi}{3}$", r"$-\dfrac{\pi}{3}$", r"$\dfrac{\pi}{3}$"],
  [r"$\arg(1-i\sqrt3)=-\dfrac{\pi}{3}$ (Q-IV) and $\arg(1+i\sqrt3)=\dfrac{\pi}{3}$.",
   r"For a quotient, subtract the arguments.",
   r"$-\dfrac{\pi}{3}-\dfrac{\pi}{3}=-\dfrac{2\pi}{3}$, already in $(-\pi,\pi]$.",
   r"<b>Answer:</b> $-\dfrac{2\pi}{3}$."]),
 ("MHT-CET 2022 · 5 Aug (M)", r"If $\arg z<0$, then $\arg(-z)-\arg z=$",
  r"$\pi$", [r"$-\pi$", r"$\dfrac{\pi}{2}$", r"$0$"],
  [r"$-z$ is $z$ rotated by $\pi$ (it is the opposite point through the origin).",
   r"If $\arg z=\theta<0$, then $\arg(-z)=\theta+\pi$ (this stays inside $(-\pi,\pi]$).",
   r"Difference $=(\theta+\pi)-\theta$.",
   r"<b>Answer:</b> $\pi$."]),
 ("MHT-CET 2026 · 13 Apr (M)", r"The polar form of the complex number $z=\dfrac{1}{1+i}$ is",
  r"$\dfrac1{\sqrt2}\left[\cos\left(-\dfrac\pi4\right)+i\sin\left(-\dfrac\pi4\right)\right]$", [r"$\sqrt2\left[\cos\dfrac\pi4+i\sin\dfrac\pi4\right]$", r"$\dfrac1{\sqrt2}\left[\cos\dfrac\pi4+i\sin\dfrac\pi4\right]$", r"$\sqrt2\left[\cos\left(-\dfrac\pi4\right)+i\sin\left(-\dfrac\pi4\right)\right]$"],
  [r"$z=\dfrac{1-i}{(1+i)(1-i)}=\dfrac{1-i}{2}=\dfrac12-\dfrac12i$.",
   r"$|z|=\sqrt{\dfrac14+\dfrac14}=\dfrac1{\sqrt2}$.",
   r"Real part $+$, imaginary part $-$ ⇒ Q-IV, $\tan\theta=-1$ ⇒ $\theta=-\dfrac\pi4$.",
   r"<b>Answer:</b> $\dfrac1{\sqrt2}\left[\cos\left(-\dfrac\pi4\right)+i\sin\left(-\dfrac\pi4\right)\right]$."]),
], tip=r"Products/powers? Switch to polar form: multiply moduli, add arguments. Then bring the angle back into $(-\pi,\pi]$.")

topic(T, "roots", "Square Roots and Cube Roots of Unity",
r"""<h4>Square root of $a+ib$</h4>
<p>Put $\sqrt{a+ib}=x+iy$: then $x^2-y^2=a$ and $2xy=b$; also $x^2+y^2=\sqrt{a^2+b^2}$. Solve, and pick signs so that $xy$ has the sign of $b$.</p>
<h4>Cube roots of unity: $1,\ \omega,\ \omega^2$</h4>
<p>$\omega=\dfrac{-1+i\sqrt3}{2}$, $\ \omega^2=\dfrac{-1-i\sqrt3}{2}$.</p>
<ul><li>$\omega^3=1$ and $1+\omega+\omega^2=0$.</li>
<li>So $1+\omega=-\omega^2$, $\ 1+\omega^2=-\omega$, $\ \omega+\omega^2=-1$.</li>
<li>$\omega^n$: divide $n$ by 3 and keep the remainder.</li></ul>""",
[["Cube roots of unity", r"\omega=\dfrac{-1+i\sqrt3}{2},\ \ \omega^2=\overline{\omega}"], ["Key facts", r"\omega^3=1,\quad1+\omega+\omega^2=0"], ["Square root", r"x^2-y^2=a,\ \ 2xy=b"]],
[
 ("MHT-CET 2021 · 24 Sep (M)", r"The square roots of the complex number $-5+12i$ are",
  r"$\pm(2+3i)$", [r"$\pm(3+2i)$", r"$\pm(2-3i)$", r"$\pm(3-2i)$"],
  [r"Let $\sqrt{-5+12i}=x+iy$: $x^2-y^2=-5$ and $2xy=12$.",
   r"Also $x^2+y^2=\sqrt{25+144}=13$. Adding: $2x^2=8\Rightarrow x=\pm2$; then $y^2=9\Rightarrow y=\pm3$.",
   r"$xy=6>0$, so $x$ and $y$ have the same sign.",
   r"<b>Answer:</b> $\pm(2+3i)$."]),
 ("MHT-CET 2021 · 20 Sep (E)", r"If $\omega$ is a complex cube root of unity and $(1+\omega)^7=A+B\omega$, then $A$ and $B$ are respectively",
  r"$1,\ 1$", [r"$0,\ 1$", r"$1,\ 0$", r"$-1,\ 1$"],
  [r"$1+\omega=-\omega^2$.",
   r"$(1+\omega)^7=(-\omega^2)^7=-\omega^{14}$, and $\omega^{14}=\omega^{12}\omega^2=\omega^2$.",
   r"$-\omega^2=1+\omega$ (from $1+\omega+\omega^2=0$).",
   r"<b>Answer:</b> $A=1$, $B=1$."]),
 ("MHT-CET 2026 · 18 Apr (M)", r"The value of $\left(\dfrac{-1+i\sqrt3}{2}\right)^{18}+\left(\dfrac{-1-i\sqrt3}{2}\right)^{18}$ is",
  r"$2$", [r"$0$", r"$-1$", r"$1$"],
  [r"The two numbers are $\omega$ and $\omega^2$.",
   r"$\omega^{18}=(\omega^3)^6=1$ and $(\omega^2)^{18}=(\omega^3)^{12}=1$.",
   r"Sum $=1+1$.",
   r"<b>Answer:</b> $2$."]),
 ("MHT-CET 2025 · 5 May (E)", r"The area of the triangle whose vertices are $i$, $\omega$ and $\omega^2$ ($\omega$ a complex cube root of unity other than 1) is",
  r"$\dfrac{\sqrt3}{4}$ sq. units", [r"$\dfrac{3\sqrt3}{4}$ sq. units", r"$\dfrac{\sqrt3}{2}$ sq. units", r"$\dfrac{3\sqrt3}{2}$ sq. units"],
  [r"As points: $i=(0,1)$, $\omega=\left(-\dfrac12,\dfrac{\sqrt3}{2}\right)$, $\omega^2=\left(-\dfrac12,-\dfrac{\sqrt3}{2}\right)$.",
   r"$\omega\omega^2$ is a vertical segment on $x=-\dfrac12$ of length $\sqrt3$ — take it as the base.",
   r"Height = horizontal distance of $(0,1)$ from $x=-\dfrac12$ $=\dfrac12$.",
   r"<b>Answer:</b> Area $=\dfrac12\cdot\sqrt3\cdot\dfrac12=\dfrac{\sqrt3}{4}$."]),
 (P, r"If $\omega$ is a complex cube root of unity, then $(1-\omega+\omega^2)(1+\omega-\omega^2)=$",
  r"$4$", [r"$0$", r"$1$", r"$2$"],
  [r"$1+\omega^2=-\omega$, so $1-\omega+\omega^2=-2\omega$.",
   r"$1+\omega=-\omega^2$, so $1+\omega-\omega^2=-2\omega^2$.",
   r"Product $=(-2\omega)(-2\omega^2)=4\omega^3$.",
   r"<b>Answer:</b> $4$."]),
], tip=r"With $\omega$, replace $1+\omega$ by $-\omega^2$ (and similar) <b>before</b> expanding anything.")

topic(T, "locus", "Geometry and Locus of Complex Numbers",
r"""<ul><li>$|z-z_0|=r$: circle with centre $z_0$, radius $r$.</li>
<li>$|z-z_1|=|z-z_2|$: perpendicular bisector of the segment joining $z_1$ and $z_2$.</li>
<li>$|z-z_1|+|z-z_2|=2a$ ($2a>|z_1-z_2|$): ellipse. $\ \big||z-z_1|-|z-z_2|\big|=2a$ ($2a<|z_1-z_2|$): hyperbola.</li>
<li>If $|z-z_1|-|z-z_2|=|z_1-z_2|$ exactly, $z$ lies on the line through $z_1,z_2$, beyond $z_2$ (a ray).</li></ul>""",
[["Circle", r"|z-z_0|=r"], ["Perpendicular bisector", r"|z-z_1|=|z-z_2|"], ["Triangle inequality", r"\big||z_1|-|z_2|\big|\le|z_1+z_2|\le|z_1|+|z_2|"]],
[
 ("MHT-CET 2025 · 21 Apr (E)", r"The locus of the points represented by $|z+3|-|z-3|=6$, where $z$ is a complex number, is",
  r"part of the X-axis (the ray $x\ge3$)", [r"a circle of radius 1", r"a straight line with slope 1", r"a parabola"],
  [r"$|z+3|$ and $|z-3|$ are distances of $z$ from $A(-3,0)$ and $B(3,0)$; $AB=6$.",
   r"$PA-PB=AB$ holds only when $P$ is on line $AB$, on the far side of $B$ (triangle inequality becomes equality).",
   r"So $y=0$ and $x\ge3$.",
   r"<b>Answer:</b> a part of the X-axis — the ray $x\ge3$ (the paper's option was “X-axis”)."]),
 (P, r"The locus of $z$ satisfying $|z-2i|=|z+2i|$ is",
  r"the X-axis", [r"the Y-axis", r"a circle", r"the line $y=x$"],
  [r"Equal distances from $2i=(0,2)$ and $-2i=(0,-2)$.",
   r"Such points lie on the perpendicular bisector of the segment joining them.",
   r"That bisector is the line $y=0$.",
   r"<b>Answer:</b> the X-axis."]),
 (P, r"If $|z-3+4i|=2$, the greatest value of $|z|$ is",
  r"$7$", [r"$5$", r"$3$", r"$9$"],
  [r"$z$ lies on a circle with centre $3-4i$ (that is $(3,-4)$) and radius 2.",
   r"Distance of the centre from the origin $=\sqrt{9+16}=5$.",
   r"Farthest point of the circle from the origin $=5+2$.",
   r"<b>Answer:</b> $7$ (the least value is $5-2=3$)."]),
], tip=r"Read $|z-a|$ as “distance of $z$ from the point $a$” — most locus questions become simple geometry.")

write(T, "hsc-11-maths-2-ch1-complex-numbers", "Complex Numbers")
