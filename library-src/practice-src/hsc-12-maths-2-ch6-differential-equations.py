#!/usr/bin/env python3
"""HSC Class 12 Maths Part 2 Ch 6 – Differential Equations (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part2.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

topic(T, "order-degree", "Order, Degree & Formation",
r"""<ul><li><b>Order</b> = order of the highest derivative. <b>Degree</b> = power of that highest derivative after the equation is free of radicals and fractions in derivatives (not defined if a derivative sits inside $\sin$, $e^{(\ )}$, $\log$ …).</li>
<li><b>Formation:</b> a family with $n$ arbitrary constants gives a DE of order $n$ — differentiate $n$ times and eliminate the constants.</li>
<li>Count only <b>independent</b> constants: $(C_1+C_2)$ is one constant.</li></ul>""",
[["Order", r"\text{highest derivative}"], ["Constants → order", r"n\ \text{arbitrary constants}\Rightarrow\text{order } n"]],
[
 (P, r"The order and degree of $\left(\dfrac{d^2y}{dx^2}\right)^3+\left(\dfrac{dy}{dx}\right)^4+y=0$ are",
  "2 and 3", ["2 and 4", "3 and 2", "4 and 2"],
  [r"Highest derivative is $\dfrac{d^2y}{dx^2}$ (order 2) and its power is 3.",
   "<b>Answer:</b> order 2, degree 3."]),
 (P, r"The degree of $\sqrt{1+\left(\dfrac{dy}{dx}\right)^2}=\dfrac{d^2y}{dx^2}$ is",
  "2", ["1", r"$\dfrac12$", "4"],
  [r"Square both sides: $1+\left(\dfrac{dy}{dx}\right)^2=\left(\dfrac{d^2y}{dx^2}\right)^2$.",
   "Highest derivative $y''$ appears with power 2.",
   "<b>Answer:</b> 2."]),
 (P, r"The differential equation of the family $y=Ae^{2x}+Be^{-2x}$ is",
  r"$\dfrac{d^2y}{dx^2}=4y$", [r"$\dfrac{d^2y}{dx^2}=-4y$", r"$\dfrac{dy}{dx}=2y$", r"$\dfrac{d^2y}{dx^2}=2y$"],
  [r"$y'=2Ae^{2x}-2Be^{-2x}$, $y''=4Ae^{2x}+4Be^{-2x}=4y$.",
   r"<b>Answer:</b> $\dfrac{d^2y}{dx^2}=4y$."]),
], tip="Two arbitrary constants ⇒ the DE has order 2. Remove radicals before reading the degree.")

topic(T, "separable", "Variables Separable",
r"""<p>If the DE can be written $f(y)\,dy=g(x)\,dx$, integrate both sides.</p>
<ul><li>Form $\dfrac{dy}{dx}=f(ax+by+c)$: put $v=ax+by+c$.</li>
<li>For a particular solution, use the given condition to find $c$.</li></ul>""",
[["Separable", r"\int f(y)\,dy=\int g(x)\,dx+c"]],
[
 (P, r"The general solution of $\dfrac{dy}{dx}=e^{x-y}$ is",
  r"$e^y=e^x+c$", [r"$e^{-y}=e^x+c$", r"$e^y=e^{-x}+c$", r"$y=x+c$"],
  [r"$e^y\,dy=e^x\,dx$.",
   r"<b>Answer:</b> $e^y=e^x+c$."]),
 (P, r"The solution of $\dfrac{dy}{dx}=\dfrac{y}{x}$ with $y(1)=2$ is",
  r"$y=2x$", [r"$y=x+1$", r"$y=x^2+1$", r"$xy=2$"],
  [r"$\dfrac{dy}{y}=\dfrac{dx}{x}\Rightarrow\log y=\log x+\log c\Rightarrow y=cx$.",
   r"$y(1)=2\Rightarrow c=2$.",
   r"<b>Answer:</b> $y=2x$."]),
 (P, r"The general solution of $(1+x^2)\,dy=(1+y^2)\,dx$ is",
  r"$\tan^{-1}y-\tan^{-1}x=c$", [r"$\tan^{-1}y+\tan^{-1}x=c$", r"$\tan^{-1}(y-x)=c$", r"$\log(1+y^2)=\log(1+x^2)+c$"],
  [r"$\dfrac{dy}{1+y^2}=\dfrac{dx}{1+x^2}$.",
   r"<b>Answer:</b> $\tan^{-1}y-\tan^{-1}x=c$."]),
], tip="Get all y’s with dy and all x’s with dx before integrating.")

topic(T, "homogeneous", "Homogeneous Differential Equations",
r"""<p>$\dfrac{dy}{dx}=\dfrac{f(x,y)}{g(x,y)}$ with $f,g$ homogeneous of the same degree. Put $y=vx$, so $\dfrac{dy}{dx}=v+x\dfrac{dv}{dx}$; the equation becomes separable in $v$ and $x$.</p>""",
[["Substitution", r"y=vx,\quad\dfrac{dy}{dx}=v+x\dfrac{dv}{dx}"]],
[
 (P, r"The solution of $\dfrac{dy}{dx}=\dfrac{x+y}{x}$ is",
  r"$y=x\log|x|+cx$", [r"$y=\log|x|+cx$", r"$x=y\log|y|+cy$", r"$y=x^2+cx$"],
  [r"$y=vx$: $v+x\dfrac{dv}{dx}=1+v\Rightarrow dv=\dfrac{dx}{x}$.",
   r"$v=\log|x|+c\Rightarrow y=x\log|x|+cx$.",
   r"<b>Answer:</b> $y=x\log|x|+cx$."]),
 (P, r"To solve $x\dfrac{dy}{dx}=y+\sqrt{x^2+y^2}$ we put",
  r"$y=vx$", [r"$y=x+v$", r"$x=v^2$", r"$y=\log v$"],
  [r"$\dfrac{dy}{dx}=\dfrac{y+\sqrt{x^2+y^2}}{x}$ is homogeneous of degree 1.",
   r"<b>Answer:</b> $y=vx$."]),
], tip="Every term of the same total degree? It’s homogeneous — put y = vx.")

topic(T, "linear", "Linear Differential Equations",
r"""<p>$\dfrac{dy}{dx}+Py=Q$ ($P,Q$ functions of $x$). Integrating factor $\text{I.F.}=e^{\int P\,dx}$; solution $y\cdot\text{I.F.}=\displaystyle\int Q\cdot\text{I.F.}\,dx+c$.</p>
<ul><li>If it is linear in $x$: $\dfrac{dx}{dy}+P_1x=Q_1$, I.F. $=e^{\int P_1dy}$.</li>
<li>Remember $e^{\log f(x)}=f(x)$.</li></ul>""",
[["Standard form", r"\dfrac{dy}{dx}+Py=Q"], ["Integrating factor", r"\text{I.F.}=e^{\int P\,dx}"], ["Solution", r"y\cdot\text{I.F.}=\int Q\cdot\text{I.F.}\,dx+c"]],
[
 (P, r"The integrating factor of $x\dfrac{dy}{dx}-y=x^2\log x$ is",
  r"$\dfrac1x$", [r"$x$", r"$-x$", r"$\log x$"],
  [r"Divide by $x$: $\dfrac{dy}{dx}-\dfrac yx=x\log x$, so $P=-\dfrac1x$.",
   r"I.F. $=e^{-\log x}=\dfrac1x$.",
   r"<b>Answer:</b> $\dfrac1x$."]),
 (P, r"The solution of $\dfrac{dy}{dx}+y=e^{x}$ is",
  r"$y=\dfrac{e^x}{2}+ce^{-x}$", [r"$y=e^x+ce^{-x}$", r"$y=\dfrac{e^{-x}}{2}+ce^{x}$", r"$ye^x=e^x+c$"],
  [r"I.F. $=e^x$: $ye^x=\int e^{2x}dx=\dfrac{e^{2x}}{2}+c$.",
   r"<b>Answer:</b> $y=\dfrac{e^x}{2}+ce^{-x}$."]),
 (P, r"The integrating factor of $\dfrac{dy}{dx}+y\tan x=\sec x$ is",
  r"$\sec x$", [r"$\cos x$", r"$\tan x$", r"$e^{\tan x}$"],
  [r"$e^{\int\tan x\,dx}=e^{\log\sec x}=\sec x$.",
   r"<b>Answer:</b> $\sec x$."]),
], tip="Make the coefficient of dy/dx equal to 1 before reading P.")

topic(T, "applications", "Applications – Growth, Decay & Cooling",
r"""<ul><li>Growth/decay: $\dfrac{dx}{dt}=kx\Rightarrow x=x_0e^{kt}$ ($k>0$ growth, $k<0$ decay).</li>
<li>Half-life $T$: $x_0e^{kT}=\dfrac{x_0}{2}\Rightarrow T=\dfrac{\log2}{|k|}$.</li>
<li>Newton’s law of cooling: $\dfrac{d\theta}{dt}=-k(\theta-\theta_0)\Rightarrow\theta-\theta_0=Ce^{-kt}$.</li></ul>""",
[["Growth/decay", r"x=x_0e^{kt}"], ["Half-life", r"T=\dfrac{\log2}{|k|}"], ["Newton's cooling", r"\theta-\theta_0=Ce^{-kt}"]],
[
 (P, r"A population doubles in 10 years and grows at a rate proportional to its size. It becomes 8 times in",
  "30 years", ["40 years", "80 years", "20 years"],
  [r"$P=P_0e^{kt}$ with $e^{10k}=2$.",
   r"$8=2^3=e^{30k}$.",
   "<b>Answer:</b> 30 years."]),
 (P, r"A substance decays at a rate proportional to the amount present. If half of it remains after 5 years, the fraction left after 15 years is",
  r"$\dfrac18$", [r"$\dfrac14$", r"$\dfrac16$", r"$\dfrac13$"],
  [r"Every 5 years the amount halves: $\left(\dfrac12\right)^3$.",
   r"<b>Answer:</b> $\dfrac18$."]),
], tip="Growth/decay always gives an exponential — doubling/halving times make the arithmetic instant.")

add_bank(T, 'Differential Equations', {'Linear differential equation': 'linear', 'Variables separable': 'separable', 'Order and degree': 'order-degree',
                                        'Particular solution': 'separable', 'Homogeneous differential equation': 'homogeneous'})
order(T)
write(T, "hsc-12-maths-2-ch6-differential-equations", "Differential Equations")
