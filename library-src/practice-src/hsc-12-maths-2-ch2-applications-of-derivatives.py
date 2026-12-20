#!/usr/bin/env python3
"""HSC Class 12 Maths Part 2 Ch 2 – Applications of Derivatives (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part2.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

topic(T, "tangents", "Tangents & Normals",
r"""<ul><li>Slope of the tangent at $(x_1,y_1)$: $m=\left(\dfrac{dy}{dx}\right)_{(x_1,y_1)}$. Tangent: $y-y_1=m(x-x_1)$.</li>
<li>Normal: slope $-\dfrac1m$; $\ y-y_1=-\dfrac1m(x-x_1)$.</li>
<li>Tangent parallel to the X-axis ⇔ $\dfrac{dy}{dx}=0$; parallel to the Y-axis ⇔ $\dfrac{dx}{dy}=0$.</li>
<li>Tangent parallel to a line of slope $k$ ⇔ $\dfrac{dy}{dx}=k$.</li></ul>""",
[["Tangent", r"y-y_1=\left(\dfrac{dy}{dx}\right)(x-x_1)"], ["Normal", r"y-y_1=-\dfrac{1}{dy/dx}(x-x_1)"], ["Horizontal tangent", r"\dfrac{dy}{dx}=0"]],
[
 (P, r"The equation of the tangent to $y=x^2-3x+2$ at $(3,2)$ is",
  r"$y=3x-7$", [r"$y=3x+7$", r"$y=-3x+11$", r"$3y=x+3$"],
  [r"$\dfrac{dy}{dx}=2x-3=3$ at $x=3$.",
   r"$y-2=3(x-3)\Rightarrow y=3x-7$.",
   r"<b>Answer:</b> $y=3x-7$."]),
 (P, r"The points on $y=x^3-12x$ where the tangent is parallel to the X-axis are",
  r"$(2,-16)$ and $(-2,16)$", [r"$(2,16)$ and $(-2,-16)$", r"$(0,0)$ only", r"$(4,16)$ and $(-4,-16)$"],
  [r"$\dfrac{dy}{dx}=3x^2-12=0\Rightarrow x=\pm2$.",
   r"$y(2)=8-24=-16$, $y(-2)=-8+24=16$.",
   r"<b>Answer:</b> $(2,-16)$ and $(-2,16)$."]),
 (P, r"The slope of the normal to $y=2x^2+3\sin x$ at $x=0$ is",
  r"$-\dfrac13$", [r"$3$", r"$\dfrac13$", r"$-3$"],
  [r"$\dfrac{dy}{dx}=4x+3\cos x=3$ at $x=0$.",
   r"Normal slope $=-\dfrac13$.",
   r"<b>Answer:</b> $-\dfrac13$."]),
], tip="Normal slope = −1 ÷ (tangent slope). Read carefully whether the question wants tangent or normal.")

topic(T, "rate", "Rate of Change",
r"""<p>$\dfrac{dy}{dt}=\dfrac{dy}{dx}\cdot\dfrac{dx}{dt}$. Write the formula connecting the quantities, differentiate w.r.t. $t$, then substitute the given instant.</p>
<ul><li>Circle: $A=\pi r^2\Rightarrow\dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}$. Sphere: $V=\dfrac43\pi r^3\Rightarrow\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}$.</li>
<li>Cube: $V=x^3$, $S=6x^2$.</li></ul>""",
[["Chain in time", r"\dfrac{dy}{dt}=\dfrac{dy}{dx}\cdot\dfrac{dx}{dt}"], ["Sphere volume", r"\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}"], ["Circle area", r"\dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}"]],
[
 (P, r"The radius of a circle increases at $0.5$ cm/s. The rate of increase of its area when $r=4$ cm is",
  r"$4\pi$ cm²/s", [r"$2\pi$ cm²/s", r"$8\pi$ cm²/s", r"$16\pi$ cm²/s"],
  [r"$\dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}=2\pi(4)(0.5)$.",
   r"<b>Answer:</b> $4\pi$ cm²/s."]),
 (P, r"Air is pumped into a spherical balloon at $100$ cm³/s. The rate at which its radius increases when $r=10$ cm is",
  r"$\dfrac{1}{4\pi}$ cm/s", [r"$\dfrac{1}{\pi}$ cm/s", r"$\dfrac{1}{40\pi}$ cm/s", r"$4\pi$ cm/s"],
  [r"$\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}\Rightarrow100=4\pi(100)\dfrac{dr}{dt}$.",
   r"<b>Answer:</b> $\dfrac{1}{4\pi}$ cm/s."]),
], tip="Differentiate the formula BEFORE substituting the instant’s values.")

topic(T, "approximation", "Approximations",
r"""<p>For a small change $h$: $f(a+h)\approx f(a)+h\,f'(a)$. Choose $a$ so that $f(a)$ is easy (a perfect square/cube, a standard angle).</p>
<ul><li>Percentage error in $y=x^n$ ≈ $n\times$ (percentage error in $x$).</li></ul>""",
[["Linear approximation", r"f(a+h)\approx f(a)+h\,f'(a)"], ["Small change", r"\delta y\approx\dfrac{dy}{dx}\,\delta x"]],
[
 (P, r"Using differentials, the approximate value of $\sqrt{25.2}$ is",
  r"$5.02$", [r"$5.2$", r"$5.002$", r"$5.04$"],
  [r"$f(x)=\sqrt x$, $a=25$, $h=0.2$, $f'(25)=\dfrac{1}{10}$.",
   r"$\sqrt{25.2}\approx5+0.2\times0.1$.",
   r"<b>Answer:</b> $5.02$."]),
 (P, r"If the radius of a sphere is measured with an error of $1\%$, the approximate percentage error in its volume is",
  r"$3\%$", [r"$1\%$", r"$2\%$", r"$4\%$"],
  [r"$V\propto r^3$, so the relative error in $V$ is $3\times$ that in $r$.",
   r"<b>Answer:</b> $3\%$."]),
], tip="Pick a near value a with an easy root/power; h is the small leftover.")

topic(T, "rolle-mvt", "Rolle’s Theorem & Lagrange’s Mean Value Theorem",
r"""<ul><li><b>Rolle:</b> $f$ continuous on $[a,b]$, differentiable on $(a,b)$ and $f(a)=f(b)$ ⇒ some $c\in(a,b)$ has $f'(c)=0$.</li>
<li><b>LMVT:</b> $f$ continuous on $[a,b]$, differentiable on $(a,b)$ ⇒ some $c\in(a,b)$ has $f'(c)=\dfrac{f(b)-f(a)}{b-a}$.</li>
<li>For a quadratic $px^2+qx+r$ on $[a,b]$, LMVT always gives $c=\dfrac{a+b}{2}$.</li></ul>""",
[["Rolle", r"f(a)=f(b)\Rightarrow f'(c)=0"], ["LMVT", r"f'(c)=\dfrac{f(b)-f(a)}{b-a}"], ["Quadratic shortcut", r"c=\dfrac{a+b}{2}"]],
[
 (P, r"The value of $c$ in Rolle’s theorem for $f(x)=x^2-4x+3$ on $[1,3]$ is",
  "2", ["1", r"$\dfrac52$", "3"],
  [r"$f(1)=0=f(3)$. $f'(c)=2c-4=0$.",
   "<b>Answer:</b> $c=2$."]),
 (P, r"The value of $c$ in LMVT for $f(x)=x^3$ on $[0,3]$ is",
  r"$\sqrt3$", [r"$\dfrac32$", r"$3$", r"$\sqrt2$"],
  [r"$\dfrac{f(3)-f(0)}{3}=9$. $f'(c)=3c^2=9\Rightarrow c=\sqrt3$ (in $(0,3)$).",
   r"<b>Answer:</b> $\sqrt3$."]),
 (P, r"Rolle’s theorem cannot be applied to $f(x)=|x|$ on $[-1,1]$ because",
  r"$f$ is not differentiable at $x=0$", [r"$f(-1)\ne f(1)$", r"$f$ is not continuous on $[-1,1]$", r"$f'(x)=0$ has no root"],
  [r"$f(-1)=f(1)=1$ and $|x|$ is continuous, but it has a corner at $x=0$.",
   r"<b>Answer:</b> not differentiable at $x=0$."]),
], tip="Check all three conditions of Rolle’s theorem — CET loves asking which one fails.")

topic(T, "monotonic", "Increasing & Decreasing Functions",
r"""<ul><li>$f'(x)>0$ on an interval ⇒ $f$ is strictly increasing there; $f'(x)<0$ ⇒ strictly decreasing.</li>
<li>Find critical points ($f'(x)=0$), split the number line and test the sign of $f'$ in each part.</li></ul>""",
[["Increasing", r"f'(x)>0"], ["Decreasing", r"f'(x)<0"]],
[
 (P, r"The function $f(x)=2x^3-9x^2+12x+5$ is decreasing in",
  r"$(1,2)$", [r"$(-\infty,1)$", r"$(2,\infty)$", r"$(0,1)$"],
  [r"$f'(x)=6x^2-18x+12=6(x-1)(x-2)$.",
   r"$f'<0$ between the roots.",
   r"<b>Answer:</b> $(1,2)$."]),
 (P, r"The function $f(x)=x+\dfrac1x$ is increasing for",
  r"$|x|>1$", [r"$|x|<1$", r"all $x\ne0$", r"$x>0$ only"],
  [r"$f'(x)=1-\dfrac{1}{x^2}>0\Rightarrow x^2>1$.",
   r"<b>Answer:</b> $|x|>1$."]),
], tip="Factorise f′(x) and use a sign chart — never guess from a single test point.")

topic(T, "maxima-minima", "Maxima & Minima",
r"""<ul><li>Critical points: $f'(x)=0$.</li>
<li><b>Second derivative test:</b> $f''(c)<0$ ⇒ local maximum; $f''(c)>0$ ⇒ local minimum.</li>
<li>For word problems, write the quantity in one variable, then use the test.</li>
<li>Useful results: for a fixed perimeter, the square has the largest area; $x+\dfrac{a}{x}$ is minimum $2\sqrt a$ at $x=\sqrt a$ ($x>0$).</li></ul>""",
[["Critical point", r"f'(c)=0"], ["Maximum", r"f''(c)<0"], ["Minimum", r"f''(c)>0"]],
[
 (P, r"The maximum value of $f(x)=x^3-6x^2+9x+1$ is",
  "5", ["1", "3", "9"],
  [r"$f'(x)=3x^2-12x+9=3(x-1)(x-3)$.",
   r"$f''(x)=6x-12$: $f''(1)=-6<0$ ⇒ maximum at $x=1$.",
   r"$f(1)=1-6+9+1=5$.",
   "<b>Answer:</b> 5."]),
 (P, r"Two positive numbers have sum $20$. The maximum value of their product is",
  "100", ["96", "75", "50"],
  [r"$P=x(20-x)$, $P'=20-2x=0\Rightarrow x=10$, $P''=-2<0$.",
   r"$P=10\times10$.",
   "<b>Answer:</b> 100."]),
 (P, r"The minimum value of $x\log x$ ($x>0$) is",
  r"$-\dfrac1e$", [r"$\dfrac1e$", r"$-e$", r"$0$"],
  [r"$f'(x)=\log x+1=0\Rightarrow x=\dfrac1e$; $f''(x)=\dfrac1x>0$.",
   r"$f\left(\dfrac1e\right)=\dfrac1e\log\dfrac1e=-\dfrac1e$.",
   r"<b>Answer:</b> $-\dfrac1e$."]),
], tip="Always confirm max vs min with f″ — the CET options often include the value at the other critical point.")

add_bank(T, ['Applications of Derivatives', 'Differentiation'],
         {"Rolle's theorem": 'rolle-mvt', 'Mean value theorem': 'rolle-mvt', 'Maxima and minima': 'maxima-minima', 'Tangents and normals': 'tangents',
          'Approximation': 'approximation', 'Derivative of inverse trigonometric functions': None, 'Derivative at a point': None, 'Implicit differentiation': None,
          'Higher order derivatives': None, 'Derivative of a quotient': None, 'Logarithmic differentiation': None, 'Parametric differentiation': None})
order(T)
write(T, "hsc-12-maths-2-ch2-applications-of-derivatives", "Applications of Derivatives")
