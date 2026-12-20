#!/usr/bin/env python3
"""HSC Class 12 Maths Part 2 Ch 1 – Differentiation (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part2.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

topic(T, "chain-rule", "Derivatives of Composite Functions (Chain Rule)",
r"""<p>If $y=f(u)$ and $u=g(x)$, then $\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}$ — differentiate from the <b>outside in</b>.</p>
<ul><li>$\dfrac{d}{dx}[f(x)]^n=n[f(x)]^{n-1}f'(x)$, $\ \dfrac{d}{dx}e^{f(x)}=e^{f(x)}f'(x)$, $\ \dfrac{d}{dx}\log f(x)=\dfrac{f'(x)}{f(x)}$.</li>
<li>Product: $(uv)'=u'v+uv'$. Quotient: $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$.</li>
<li>Simplify first whenever you can — many CET questions collapse to something easy.</li></ul>""",
[["Chain rule", r"\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}"], ["Power of a function", r"\dfrac{d}{dx}[f(x)]^n=n[f(x)]^{n-1}f'(x)"], ["Log", r"\dfrac{d}{dx}\log f(x)=\dfrac{f'(x)}{f(x)}"], ["Quotient", r"\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}"]],
[
 (P, r"If $y=\sin^3(2x)$, then $\dfrac{dy}{dx}=$",
  r"$6\sin^2(2x)\cos(2x)$", [r"$3\sin^2(2x)\cos(2x)$", r"$6\sin^2(2x)$", r"$3\sin^2(2x)$"],
  [r"Outer: $3\sin^2(2x)$; middle: $\cos(2x)$; inner: $2$.",
   r"$\dfrac{dy}{dx}=3\sin^2(2x)\cdot\cos(2x)\cdot2$.",
   r"<b>Answer:</b> $6\sin^2(2x)\cos(2x)$."]),
 (P, r"If $y=\log(\sec x+\tan x)$, then $\dfrac{dy}{dx}=$",
  r"$\sec x$", [r"$\tan x$", r"$\sec x\tan x$", r"$\sec^2x$"],
  [r"$\dfrac{dy}{dx}=\dfrac{\sec x\tan x+\sec^2x}{\sec x+\tan x}=\dfrac{\sec x(\tan x+\sec x)}{\sec x+\tan x}$.",
   r"<b>Answer:</b> $\sec x$."]),
 (P, r"If $y=e^{\sqrt{x}}$, then $\dfrac{dy}{dx}$ at $x=1$ is",
  r"$\dfrac{e}{2}$", [r"$e$", r"$2e$", r"$\dfrac{1}{2}$"],
  [r"$\dfrac{dy}{dx}=e^{\sqrt x}\cdot\dfrac{1}{2\sqrt x}$.",
   r"At $x=1$: $\dfrac{e}{2}$.",
   r"<b>Answer:</b> $\dfrac{e}{2}$."]),
], tip="Peel the function like an onion — differentiate the outermost layer, then multiply by the derivative of what’s inside.")

topic(T, "inverse-trig", "Derivatives of Inverse & Inverse Trigonometric Functions",
r"""<ul><li>If $y=f(x)$ and $x=f^{-1}(y)$, then $\dfrac{dx}{dy}=\dfrac{1}{dy/dx}$.</li>
<li>$\dfrac{d}{dx}\sin^{-1}x=\dfrac{1}{\sqrt{1-x^2}}$, $\ \dfrac{d}{dx}\cos^{-1}x=-\dfrac{1}{\sqrt{1-x^2}}$, $\ \dfrac{d}{dx}\tan^{-1}x=\dfrac{1}{1+x^2}$, $\ \dfrac{d}{dx}\sec^{-1}x=\dfrac{1}{|x|\sqrt{x^2-1}}$.</li>
<li><b>Substitution trick:</b> $\dfrac{2x}{1-x^2}$ → put $x=\tan\theta$; $\dfrac{1-x^2}{1+x^2}$ → $x=\tan\theta$; $3x-4x^3$ → $x=\sin\theta$; $\dfrac{3x-x^3}{1-3x^2}$ → $x=\tan\theta$. The expression becomes a multiple of $\theta$.</li></ul>""",
[["sin⁻¹x", r"\dfrac{1}{\sqrt{1-x^2}}"], ["tan⁻¹x", r"\dfrac{1}{1+x^2}"], ["sec⁻¹x", r"\dfrac{1}{|x|\sqrt{x^2-1}}"], ["Inverse function", r"\dfrac{dx}{dy}=\dfrac{1}{dy/dx}"]],
[
 (P, r"If $y=\tan^{-1}\left(\dfrac{2x}{1-x^2}\right)$, $|x|<1$, then $\dfrac{dy}{dx}=$",
  r"$\dfrac{2}{1+x^2}$", [r"$\dfrac{1}{1+x^2}$", r"$\dfrac{2}{1-x^2}$", r"$\dfrac{-2}{1+x^2}$"],
  [r"Put $x=\tan\theta$: $\dfrac{2\tan\theta}{1-\tan^2\theta}=\tan2\theta$, so $y=2\theta=2\tan^{-1}x$.",
   r"<b>Answer:</b> $\dfrac{2}{1+x^2}$."]),
 (P, r"If $y=\cos^{-1}\left(\dfrac{1-x^2}{1+x^2}\right)$, $x>0$, then $\dfrac{dy}{dx}=$",
  r"$\dfrac{2}{1+x^2}$", [r"$-\dfrac{2}{1+x^2}$", r"$\dfrac{1}{1+x^2}$", r"$\dfrac{2x}{1+x^2}$"],
  [r"Put $x=\tan\theta$: $\dfrac{1-\tan^2\theta}{1+\tan^2\theta}=\cos2\theta$, so $y=2\theta$ (for $x>0$).",
   r"<b>Answer:</b> $\dfrac{2}{1+x^2}$."]),
 (P, r"If $y=\sin^{-1}(3x-4x^3)$, $|x|<\dfrac12$, then $\dfrac{dy}{dx}=$",
  r"$\dfrac{3}{\sqrt{1-x^2}}$", [r"$\dfrac{1}{\sqrt{1-x^2}}$", r"$\dfrac{-3}{\sqrt{1-x^2}}$", r"$\dfrac{3}{1+x^2}$"],
  [r"Put $x=\sin\theta$: $3\sin\theta-4\sin^3\theta=\sin3\theta$, so $y=3\sin^{-1}x$.",
   r"<b>Answer:</b> $\dfrac{3}{\sqrt{1-x^2}}$."]),
 (P, r"If $f(x)=x^3+x$ and $g$ is the inverse of $f$, then $g'(2)=$",
  r"$\dfrac14$", [r"$4$", r"$\dfrac{1}{13}$", r"$13$"],
  [r"$f(1)=2$, so $g(2)=1$.",
   r"$g'(2)=\dfrac{1}{f'(1)}=\dfrac{1}{3+1}$.",
   r"<b>Answer:</b> $\dfrac14$."]),
], tip="Inside an inverse-trig function, look for a double/triple-angle pattern and substitute — the derivative becomes one line.")

topic(T, "implicit-log", "Implicit & Logarithmic Differentiation",
r"""<ul><li><b>Implicit:</b> differentiate both sides w.r.t. $x$, treating $y$ as a function of $x$ (so $\dfrac{d}{dx}y^2=2y\dfrac{dy}{dx}$), then solve for $\dfrac{dy}{dx}$.</li>
<li><b>Logarithmic:</b> for $[f(x)]^{g(x)}$ or long products/quotients, take $\log$ first: $\log y=g(x)\log f(x)$.</li>
<li>$\dfrac{d}{dx}x^x=x^x(1+\log x)$.</li>
<li>If $x^my^n=(x+y)^{m+n}$ then $\dfrac{dy}{dx}=\dfrac yx$.</li></ul>""",
[["xˣ", r"\dfrac{d}{dx}x^x=x^x(1+\log x)"], ["General power", r"\dfrac{d}{dx}f^g=f^g\left(g'\log f+\dfrac{g f'}{f}\right)"], ["Circle-type implicit", r"x^2+y^2=a^2\Rightarrow\dfrac{dy}{dx}=-\dfrac xy"]],
[
 (P, r"If $x^2+xy+y^2=7$, then $\dfrac{dy}{dx}$ at $(1,2)$ is",
  r"$-\dfrac45$", [r"$\dfrac45$", r"$-\dfrac54$", r"$-1$"],
  [r"$2x+y+x\dfrac{dy}{dx}+2y\dfrac{dy}{dx}=0\Rightarrow\dfrac{dy}{dx}=-\dfrac{2x+y}{x+2y}$.",
   r"At $(1,2)$: $-\dfrac{4}{5}$.",
   r"<b>Answer:</b> $-\dfrac45$."]),
 (P, r"If $y=x^{\sin x}$, then $\dfrac{dy}{dx}=$",
  r"$x^{\sin x}\left(\cos x\log x+\dfrac{\sin x}{x}\right)$", [r"$\sin x\cdot x^{\sin x-1}$", r"$x^{\sin x}\cos x\log x$", r"$x^{\sin x}\left(\sin x\log x+\dfrac{\cos x}{x}\right)$"],
  [r"$\log y=\sin x\log x$.",
   r"$\dfrac1y\dfrac{dy}{dx}=\cos x\log x+\dfrac{\sin x}{x}$.",
   r"<b>Answer:</b> $x^{\sin x}\left(\cos x\log x+\dfrac{\sin x}{x}\right)$."]),
 (P, r"If $x^y=e^{x-y}$, then $\dfrac{dy}{dx}=$",
  r"$\dfrac{\log x}{(1+\log x)^2}$", [r"$\dfrac{1}{(1+\log x)^2}$", r"$\dfrac{\log x}{1+\log x}$", r"$\dfrac{x}{(1+\log x)^2}$"],
  [r"Take log: $y\log x=x-y\Rightarrow y=\dfrac{x}{1+\log x}$.",
   r"$\dfrac{dy}{dx}=\dfrac{(1+\log x)-x\cdot\frac1x}{(1+\log x)^2}=\dfrac{\log x}{(1+\log x)^2}$.",
   r"<b>Answer:</b> $\dfrac{\log x}{(1+\log x)^2}$."]),
], tip="Variable in both base and power? Take log before you differentiate.")

topic(T, "parametric", "Parametric Differentiation & Derivative of One Function w.r.t. Another",
r"""<ul><li>If $x=f(t)$, $y=g(t)$: $\dfrac{dy}{dx}=\dfrac{dy/dt}{dx/dt}$.</li>
<li>Second derivative: $\dfrac{d^2y}{dx^2}=\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)\cdot\dfrac{dt}{dx}$ — do <b>not</b> just divide second derivatives.</li>
<li>Derivative of $u(x)$ w.r.t. $v(x)$: $\dfrac{du}{dv}=\dfrac{du/dx}{dv/dx}$.</li></ul>""",
[["Parametric", r"\dfrac{dy}{dx}=\dfrac{dy/dt}{dx/dt}"], ["Second derivative", r"\dfrac{d^2y}{dx^2}=\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)\dfrac{dt}{dx}"], ["u w.r.t. v", r"\dfrac{du}{dv}=\dfrac{u'(x)}{v'(x)}"]],
[
 (P, r"If $x=a\cos^3t$, $y=a\sin^3t$, then $\dfrac{dy}{dx}=$",
  r"$-\tan t$", [r"$\tan t$", r"$-\cot t$", r"$\cot t$"],
  [r"$\dfrac{dx}{dt}=-3a\cos^2t\sin t$, $\dfrac{dy}{dt}=3a\sin^2t\cos t$.",
   r"$\dfrac{dy}{dx}=\dfrac{3a\sin^2t\cos t}{-3a\cos^2t\sin t}=-\tan t$.",
   r"<b>Answer:</b> $-\tan t$."]),
 (P, r"If $x=at^2$, $y=2at$, then $\dfrac{d^2y}{dx^2}=$",
  r"$-\dfrac{1}{2at^3}$", [r"$\dfrac{1}{2at^3}$", r"$-\dfrac{1}{t^2}$", r"$-\dfrac{1}{2at^2}$"],
  [r"$\dfrac{dy}{dx}=\dfrac{2a}{2at}=\dfrac1t$.",
   r"$\dfrac{d^2y}{dx^2}=-\dfrac{1}{t^2}\cdot\dfrac{dt}{dx}=-\dfrac{1}{t^2}\cdot\dfrac{1}{2at}$.",
   r"<b>Answer:</b> $-\dfrac{1}{2at^3}$."]),
 (P, r"The derivative of $\sin^2x$ with respect to $\cos^2x$ is",
  r"$-1$", [r"$1$", r"$\tan^2x$", r"$-\tan^2x$"],
  [r"$\dfrac{d}{dx}\sin^2x=\sin2x$ and $\dfrac{d}{dx}\cos^2x=-\sin2x$.",
   r"Ratio $=-1$. (Indeed $\sin^2x=1-\cos^2x$.)",
   r"<b>Answer:</b> $-1$."]),
], tip="For d²y/dx² in parametric form, multiply by dt/dx at the end — the most common slip in CET.")

topic(T, "higher-order", "Higher Order Derivatives",
r"""<ul><li>$y_2=\dfrac{d^2y}{dx^2}$ is the derivative of $\dfrac{dy}{dx}$.</li>
<li>Typical CET task: show a relation like $y_2+y=0$ or $x^2y_2+xy_1=\dots$ — differentiate once, rearrange, differentiate again.</li>
<li>$\dfrac{d^n}{dx^n}e^{ax}=a^ne^{ax}$, $\ \dfrac{d^n}{dx^n}\sin(ax+b)=a^n\sin\left(ax+b+\dfrac{n\pi}{2}\right)$.</li></ul>""",
[["n-th derivative of eᵃˣ", r"a^ne^{ax}"], ["n-th derivative of sin", r"a^n\sin\left(ax+b+\dfrac{n\pi}{2}\right)"]],
[
 (P, r"If $y=a\cos(\log x)+b\sin(\log x)$, then $x^2\dfrac{d^2y}{dx^2}+x\dfrac{dy}{dx}=$",
  r"$-y$", [r"$y$", r"$0$", r"$2y$"],
  [r"$xy_1=-a\sin(\log x)+b\cos(\log x)$.",
   r"Differentiate again: $xy_2+y_1=\dfrac{-a\cos(\log x)-b\sin(\log x)}{x}=-\dfrac yx$.",
   r"Multiply by $x$: $x^2y_2+xy_1=-y$.",
   r"<b>Answer:</b> $-y$."]),
 (P, r"If $y=e^{2x}$, then $\dfrac{d^4y}{dx^4}=$",
  r"$16e^{2x}$", [r"$8e^{2x}$", r"$4e^{2x}$", r"$2e^{2x}$"],
  [r"Each differentiation multiplies by 2: $2^4e^{2x}$.",
   r"<b>Answer:</b> $16e^{2x}$."]),
], tip="For ‘prove that x²y₂ + xy₁ = …’, first get xy₁ in a clean form, then differentiate again.")

add_bank(T, 'Differentiation', {'Derivative of inverse trigonometric functions': 'inverse-trig', 'Approximation': None, 'Derivative at a point': 'chain-rule',
                                 'Implicit differentiation': 'implicit-log', 'Higher order derivatives': 'higher-order', 'Derivative of a quotient': 'chain-rule',
                                 'Logarithmic differentiation': 'implicit-log', 'Parametric differentiation': 'parametric'})
order(T)
write(T, "hsc-12-maths-2-ch1-differentiation", "Differentiation")
