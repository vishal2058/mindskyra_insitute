#!/usr/bin/env python3
"""HSC Class 12 Maths Part 1 Ch 3 – Trigonometric Functions (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part1.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

# ─────────────── 1. Trigonometric equations ───────────────
topic(T, "equations", "Trigonometric Equations & General Solutions",
r"""<p>The <b>principal solutions</b> lie in $[0,2\pi)$; the <b>general solution</b> lists every solution using $n\in\mathbb Z$.</p>
<table class="tt"><tr><th>Equation</th><th>General solution</th></tr>
<tr><td>$\sin\theta=0$</td><td>$\theta=n\pi$</td></tr>
<tr><td>$\cos\theta=0$</td><td>$\theta=(2n+1)\dfrac{\pi}{2}$</td></tr>
<tr><td>$\tan\theta=0$</td><td>$\theta=n\pi$</td></tr>
<tr><td>$\sin\theta=\sin\alpha$</td><td>$\theta=n\pi+(-1)^n\alpha$</td></tr>
<tr><td>$\cos\theta=\cos\alpha$</td><td>$\theta=2n\pi\pm\alpha$</td></tr>
<tr><td>$\tan\theta=\tan\alpha$</td><td>$\theta=n\pi+\alpha$</td></tr>
<tr><td>$\sin^2\theta=\sin^2\alpha$ (also $\cos^2$, $\tan^2$)</td><td>$\theta=n\pi\pm\alpha$</td></tr></table>
<p>For $a\cos\theta+b\sin\theta=c$: divide by $\sqrt{a^2+b^2}$. A solution exists only if $|c|\le\sqrt{a^2+b^2}$.</p>""",
[["sin θ = sin α", r"\theta=n\pi+(-1)^n\alpha"], ["cos θ = cos α", r"\theta=2n\pi\pm\alpha"], ["tan θ = tan α", r"\theta=n\pi+\alpha"], ["Squared forms", r"\theta=n\pi\pm\alpha"], ["Solvability", r"|c|\le\sqrt{a^2+b^2}"]],
[
 (P, r"The general solution of $\tan\theta=-\sqrt3$ is",
  r"$\theta=n\pi-\dfrac{\pi}{3}$", [r"$\theta=n\pi+\dfrac{\pi}{3}$", r"$\theta=2n\pi-\dfrac{\pi}{3}$", r"$\theta=n\pi-\dfrac{\pi}{6}$"],
  [r"$\tan\left(-\dfrac{\pi}{3}\right)=-\sqrt3$, so $\alpha=-\dfrac\pi3$.",
   r"$\tan\theta=\tan\alpha\Rightarrow\theta=n\pi+\alpha$.",
   r"<b>Answer:</b> $\theta=n\pi-\dfrac{\pi}{3}$."]),
 (P, r"The principal solutions of $\sin\theta=-\dfrac12$ are",
  r"$\dfrac{7\pi}{6},\ \dfrac{11\pi}{6}$", [r"$\dfrac{5\pi}{6},\ \dfrac{7\pi}{6}$", r"$\dfrac{\pi}{6},\ \dfrac{5\pi}{6}$", r"$\dfrac{4\pi}{3},\ \dfrac{5\pi}{3}$"],
  [r"$\sin$ is negative in the 3rd and 4th quadrants; reference angle $\dfrac\pi6$.",
   r"$\pi+\dfrac\pi6=\dfrac{7\pi}{6}$ and $2\pi-\dfrac\pi6=\dfrac{11\pi}{6}$.",
   r"<b>Answer:</b> $\dfrac{7\pi}{6},\ \dfrac{11\pi}{6}$."]),
 (P, r"The general solution of $\sqrt3\cos\theta+\sin\theta=\sqrt2$ is",
  r"$\theta=2n\pi+\dfrac{\pi}{6}\pm\dfrac{\pi}{4}$", [r"$\theta=n\pi+\dfrac{\pi}{6}\pm\dfrac{\pi}{4}$", r"$\theta=2n\pi-\dfrac{\pi}{6}\pm\dfrac{\pi}{4}$", r"$\theta=2n\pi\pm\dfrac{\pi}{4}$"],
  [r"Divide by $\sqrt{3+1}=2$: $\dfrac{\sqrt3}{2}\cos\theta+\dfrac12\sin\theta=\dfrac{1}{\sqrt2}$.",
   r"So $\cos\left(\theta-\dfrac\pi6\right)=\cos\dfrac\pi4$.",
   r"$\theta-\dfrac\pi6=2n\pi\pm\dfrac\pi4$.",
   r"<b>Answer:</b> $\theta=2n\pi+\dfrac{\pi}{6}\pm\dfrac{\pi}{4}$."]),
 (P, r"The number of solutions of $\sin^2\theta-\sin\theta=0$ in $[0,2\pi]$ is",
  "4", ["3", "2", "5"],
  [r"$\sin\theta(\sin\theta-1)=0$.",
   r"$\sin\theta=0$: $\theta=0,\ \pi,\ 2\pi$ (three values). $\sin\theta=1$: $\theta=\dfrac\pi2$.",
   "<b>Answer:</b> 4."]),
], tip="Count solutions carefully at the end-points of the interval — [0, 2π] includes both 0 and 2π.")

# ─────────────── 2. Solution of a triangle ───────────────
topic(T, "triangle", "Solutions of a Triangle – Sine, Cosine & Projection Rules",
r"""<p>In $\triangle ABC$, $a,b,c$ are the sides opposite $A,B,C$ and $R$ is the circumradius.</p>
<ul><li><b>Sine rule:</b> $\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}=2R$.</li>
<li><b>Cosine rule:</b> $\cos A=\dfrac{b^2+c^2-a^2}{2bc}$ (similarly for $B$, $C$).</li>
<li><b>Projection rule:</b> $a=b\cos C+c\cos B$ (and cyclic).</li>
<li>Angles in ratio ⇒ find the angles first, then sides are in the ratio of their <b>sines</b>.</li></ul>""",
[["Sine rule", r"\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}=2R"], ["Cosine rule", r"\cos A=\dfrac{b^2+c^2-a^2}{2bc}"], ["Projection rule", r"a=b\cos C+c\cos B"]],
[
 (P, r"In $\triangle ABC$, if $a=2$, $b=3$ and $\sin A=\dfrac23$, then $\angle B=$",
  r"$\dfrac{\pi}{2}$", [r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{4}$", r"$\dfrac{\pi}{6}$"],
  [r"Sine rule: $\sin B=\dfrac{b\sin A}{a}=\dfrac{3\times\frac23}{2}=1$.",
   r"<b>Answer:</b> $B=\dfrac{\pi}{2}$."]),
 (P, r"In $\triangle ABC$, if $a=7$, $b=8$, $c=5$, then $\angle A=$",
  r"$60^\circ$", [r"$45^\circ$", r"$30^\circ$", r"$120^\circ$"],
  [r"$\cos A=\dfrac{b^2+c^2-a^2}{2bc}=\dfrac{64+25-49}{80}=\dfrac{40}{80}=\dfrac12$.",
   r"<b>Answer:</b> $A=60^\circ$."]),
 (P, r"In $\triangle ABC$, $(b+c)\cos A+(c+a)\cos B+(a+b)\cos C=$",
  r"$a+b+c$", [r"$2(a+b+c)$", r"$0$", r"$abc$"],
  [r"Regroup: $(b\cos C+c\cos B)+(c\cos A+a\cos C)+(a\cos B+b\cos A)$.",
   r"By the projection rule these are $a$, $b$ and $c$.",
   r"<b>Answer:</b> $a+b+c$."]),
 (P, r"In $\triangle ABC$, if $\angle A=45^\circ$, $\angle B=60^\circ$, then $a:b=$",
  r"$\sqrt2:\sqrt3$", [r"$1:\sqrt3$", r"$\sqrt3:\sqrt2$", r"$1:2$"],
  [r"$a:b=\sin45^\circ:\sin60^\circ=\dfrac{1}{\sqrt2}:\dfrac{\sqrt3}{2}$.",
   r"Multiply by $2$: $\sqrt2:\sqrt3$.",
   r"<b>Answer:</b> $\sqrt2:\sqrt3$."]),
], tip="If the question mentions R (circumradius), think sine rule; if it gives all three sides, think cosine rule.")

# ─────────────── 3. Half angles & area ───────────────
topic(T, "half-angle", "Half-angle Formulae & Area of a Triangle",
r"""<p>With $s=\dfrac{a+b+c}{2}$:</p>
<ul><li>$\sin\dfrac A2=\sqrt{\dfrac{(s-b)(s-c)}{bc}}$, $\ \cos\dfrac A2=\sqrt{\dfrac{s(s-a)}{bc}}$, $\ \tan\dfrac A2=\sqrt{\dfrac{(s-b)(s-c)}{s(s-a)}}$</li>
<li>Area: $\Delta=\dfrac12bc\sin A=\sqrt{s(s-a)(s-b)(s-c)}$ (Heron) $=\dfrac{abc}{4R}$.</li>
<li><b>Napier’s analogy:</b> $\tan\dfrac{B-C}{2}=\dfrac{b-c}{b+c}\cot\dfrac A2$.</li></ul>""",
[["sin(A/2)", r"\sin\dfrac{A}{2}=\sqrt{\dfrac{(s-b)(s-c)}{bc}}"], ["cos(A/2)", r"\cos\dfrac{A}{2}=\sqrt{\dfrac{s(s-a)}{bc}}"], ["Area", r"\Delta=\dfrac12bc\sin A=\sqrt{s(s-a)(s-b)(s-c)}"], ["Circumradius", r"R=\dfrac{abc}{4\Delta}"], ["Napier's analogy", r"\tan\dfrac{B-C}{2}=\dfrac{b-c}{b+c}\cot\dfrac{A}{2}"]],
[
 (P, r"The area of a triangle with sides $13,\ 14,\ 15$ is",
  "84 sq. units", ["42 sq. units", "168 sq. units", "96 sq. units"],
  [r"$s=\dfrac{13+14+15}{2}=21$.",
   r"$\Delta=\sqrt{21\cdot8\cdot7\cdot6}=\sqrt{7056}=84$.",
   "<b>Answer:</b> 84 sq. units."]),
 (P, r"In $\triangle ABC$, if $a=3$, $b=4$, $c=5$, then $\sin\dfrac A2=$",
  r"$\dfrac{1}{\sqrt{10}}$", [r"$\dfrac{3}{\sqrt{10}}$", r"$\dfrac{1}{\sqrt5}$", r"$\dfrac{2}{\sqrt5}$"],
  [r"$s=6$, so $\sin\dfrac A2=\sqrt{\dfrac{(s-b)(s-c)}{bc}}=\sqrt{\dfrac{2\cdot1}{20}}$.",
   r"$=\sqrt{\dfrac{1}{10}}$.",
   r"<b>Answer:</b> $\dfrac{1}{\sqrt{10}}$."]),
 (P, r"The circumradius of the triangle with sides $13,14,15$ is",
  r"$\dfrac{65}{8}$", [r"$\dfrac{65}{4}$", r"$8$", r"$\dfrac{13}{2}$"],
  [r"$R=\dfrac{abc}{4\Delta}=\dfrac{13\cdot14\cdot15}{4\times84}$.",
   r"$=\dfrac{2730}{336}=\dfrac{65}{8}$.",
   r"<b>Answer:</b> $\dfrac{65}{8}$."]),
], tip="Remember the 13-14-15 triangle: s = 21, area = 84. It appears again and again.")

# ─────────────── 4. Inverse trig: values ───────────────
topic(T, "inverse-values", "Inverse Trigonometric Functions – Principal Values",
r"""<table class="tt"><tr><th>Function</th><th>Domain</th><th>Principal value range</th></tr>
<tr><td>$\sin^{-1}x$</td><td>$[-1,1]$</td><td>$\left[-\dfrac\pi2,\dfrac\pi2\right]$</td></tr>
<tr><td>$\cos^{-1}x$</td><td>$[-1,1]$</td><td>$[0,\pi]$</td></tr>
<tr><td>$\tan^{-1}x$</td><td>$\mathbb R$</td><td>$\left(-\dfrac\pi2,\dfrac\pi2\right)$</td></tr>
<tr><td>$\cot^{-1}x$</td><td>$\mathbb R$</td><td>$(0,\pi)$</td></tr>
<tr><td>$\sec^{-1}x$</td><td>$|x|\ge1$</td><td>$[0,\pi]-\left\{\dfrac\pi2\right\}$</td></tr>
<tr><td>$\operatorname{cosec}^{-1}x$</td><td>$|x|\ge1$</td><td>$\left[-\dfrac\pi2,\dfrac\pi2\right]-\{0\}$</td></tr></table>
<ul><li>Negative arguments: $\sin^{-1}(-x)=-\sin^{-1}x$, $\tan^{-1}(-x)=-\tan^{-1}x$, but $\cos^{-1}(-x)=\pi-\cos^{-1}x$, $\cot^{-1}(-x)=\pi-\cot^{-1}x$, $\sec^{-1}(-x)=\pi-\sec^{-1}x$.</li>
<li>$\sin^{-1}(\sin\theta)=\theta$ <b>only</b> when $\theta$ is in the principal range — otherwise shift the angle into the range first.</li></ul>""",
[["Odd-type", r"\sin^{-1}(-x)=-\sin^{-1}x,\ \ \tan^{-1}(-x)=-\tan^{-1}x"], ["π-minus type", r"\cos^{-1}(-x)=\pi-\cos^{-1}x"], ["Range of sin⁻¹", r"\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]"], ["Range of cos⁻¹", r"[0,\pi]"]],
[
 ("MHT-CET 2026 · 13 Apr (M)", r"The value of $\tan^{-1}(\sqrt3)+\sec^{-1}(-2)-\sin^{-1}\left(-\dfrac12\right)$ is",
  r"$\dfrac{7\pi}{6}$", [r"$\dfrac{5\pi}{6}$", r"$\dfrac{\pi}{2}$", r"$\dfrac{3\pi}{2}$"],
  [r"$\tan^{-1}\sqrt3=\dfrac\pi3$.",
   r"$\sec^{-1}(-2)=\pi-\sec^{-1}2=\pi-\dfrac\pi3=\dfrac{2\pi}{3}$.",
   r"$\sin^{-1}\left(-\dfrac12\right)=-\dfrac\pi6$, so subtracting it adds $\dfrac\pi6$.",
   r"Total $=\dfrac\pi3+\dfrac{2\pi}3+\dfrac\pi6=\dfrac{7\pi}{6}$.",
   r"<b>Answer:</b> $\dfrac{7\pi}{6}$."]),
 ("MHT-CET 2026 · 11 Apr (M)", r"The minimum value of $(\sin^{-1}x)^2+(\cos^{-1}x)^2$ is",
  r"$\dfrac{\pi^2}{8}$", [r"$\dfrac{3\pi^2}{8}$", r"$\dfrac{5\pi^2}{8}$", r"$\dfrac{7\pi^2}{8}$"],
  [r"Let $u=\sin^{-1}x$; then $\cos^{-1}x=\dfrac\pi2-u$.",
   r"$u^2+\left(\dfrac\pi2-u\right)^2=2u^2-\pi u+\dfrac{\pi^2}{4}$, smallest at $u=\dfrac\pi4$.",
   r"Minimum $=2\cdot\dfrac{\pi^2}{16}-\dfrac{\pi^2}{4}+\dfrac{\pi^2}{4}=\dfrac{\pi^2}{8}$.",
   r"<b>Answer:</b> $\dfrac{\pi^2}{8}$."]),
 (P, r"The principal value of $\cos^{-1}\left(-\dfrac{\sqrt3}{2}\right)$ is",
  r"$\dfrac{5\pi}{6}$", [r"$-\dfrac{\pi}{6}$", r"$\dfrac{7\pi}{6}$", r"$\dfrac{\pi}{6}$"],
  [r"$\cos^{-1}(-x)=\pi-\cos^{-1}x=\pi-\dfrac\pi6$.",
   r"<b>Answer:</b> $\dfrac{5\pi}{6}$."]),
 (P, r"The value of $\cos^{-1}\left(\cos\dfrac{7\pi}{6}\right)$ is",
  r"$\dfrac{5\pi}{6}$", [r"$\dfrac{7\pi}{6}$", r"$\dfrac{\pi}{6}$", r"$-\dfrac{\pi}{6}$"],
  [r"$\dfrac{7\pi}6$ is not in $[0,\pi]$. Since $\cos\dfrac{7\pi}{6}=\cos\left(2\pi-\dfrac{7\pi}{6}\right)=\cos\dfrac{5\pi}{6}$,",
   r"and $\dfrac{5\pi}{6}\in[0,\pi]$.",
   r"<b>Answer:</b> $\dfrac{5\pi}{6}$."]),
 (P, r"The domain of $\sin^{-1}(2x-1)$ is",
  r"$[0,1]$", [r"$[-1,1]$", r"$\left[0,\dfrac12\right]$", r"$[-1,0]$"],
  [r"Need $-1\le2x-1\le1$.",
   r"$0\le2x\le2\Rightarrow0\le x\le1$.",
   r"<b>Answer:</b> $[0,1]$."]),
], tip="sin⁻¹(sin θ) = θ only inside [−π/2, π/2]; cos⁻¹(cos θ) = θ only inside [0, π]. Outside, shift first.")

# ─────────────── 5. Inverse trig: properties ───────────────
topic(T, "inverse-properties", "Properties of Inverse Trigonometric Functions",
r"""<ul><li>$\sin^{-1}x+\cos^{-1}x=\dfrac\pi2$, $\ \tan^{-1}x+\cot^{-1}x=\dfrac\pi2$, $\ \sec^{-1}x+\operatorname{cosec}^{-1}x=\dfrac\pi2$.</li>
<li>$\tan^{-1}x+\tan^{-1}y=\tan^{-1}\dfrac{x+y}{1-xy}$ if $xy<1$; add $\pi$ if $x,y>0$ and $xy>1$.</li>
<li>$\tan^{-1}x-\tan^{-1}y=\tan^{-1}\dfrac{x-y}{1+xy}$.</li>
<li>$2\tan^{-1}x=\sin^{-1}\dfrac{2x}{1+x^2}=\cos^{-1}\dfrac{1-x^2}{1+x^2}=\tan^{-1}\dfrac{2x}{1-x^2}$ (for $|x|<1$).</li>
<li>$\cot^{-1}x=\tan^{-1}\dfrac1x$ for $x>0$.</li></ul>""",
[["Complementary", r"\sin^{-1}x+\cos^{-1}x=\dfrac{\pi}{2}"], ["Sum of tan⁻¹", r"\tan^{-1}x+\tan^{-1}y=\tan^{-1}\dfrac{x+y}{1-xy}\ (xy<1)"], ["Difference", r"\tan^{-1}x-\tan^{-1}y=\tan^{-1}\dfrac{x-y}{1+xy}"], ["Double", r"2\tan^{-1}x=\tan^{-1}\dfrac{2x}{1-x^2}\ (|x|<1)"]],
[
 ("MHT-CET 2026 · 15 May (M)", r"If $\cos^{-1}x+\cos^{-1}y+\cos^{-1}z=3\pi$, then $xy+yz+zx$ is equal to",
  "$3$", ["$-3$", "$2$", "$-2$"],
  [r"Each $\cos^{-1}$ is at most $\pi$, so the sum can be $3\pi$ only if every term equals $\pi$.",
   r"$\cos^{-1}x=\pi\Rightarrow x=-1$; similarly $y=z=-1$.",
   r"$xy+yz+zx=1+1+1=3$.",
   r"<b>Answer:</b> $3$."]),
 ("MHT-CET 2026 · 16 Apr (M)", r"$\sin^{-1}\left(\dfrac{12}{13}\right)+\cos^{-1}\left(\dfrac45\right)+\tan^{-1}\left(\dfrac{63}{16}\right)=$",
  r"$\pi$", [r"$\dfrac{\pi}{2}$", r"$0$", r"$\dfrac{3\pi}{2}$"],
  [r"Convert to $\tan^{-1}$: $\sin^{-1}\dfrac{12}{13}=\tan^{-1}\dfrac{12}{5}$, $\cos^{-1}\dfrac45=\tan^{-1}\dfrac34$.",
   r"$\tan^{-1}\dfrac{12}5+\tan^{-1}\dfrac34$: product $>1$, so it equals $\pi+\tan^{-1}\dfrac{\frac{12}5+\frac34}{1-\frac{9}{5}}=\pi-\tan^{-1}\dfrac{63}{16}$.",
   r"Adding $\tan^{-1}\dfrac{63}{16}$ gives $\pi$.",
   r"<b>Answer:</b> $\pi$."]),
 ("MHT-CET 2026 · 12 May (E)", r"If $\cot^{-1}2$ and $\cot^{-1}3$ are two angles of a triangle, then the third angle is",
  r"$\dfrac{3\pi}{4}$", [r"$\dfrac{\pi}{4}$", r"$\dfrac{\pi}{2}$", r"$\dfrac{2\pi}{3}$"],
  [r"$\cot^{-1}2+\cot^{-1}3=\tan^{-1}\dfrac12+\tan^{-1}\dfrac13=\tan^{-1}\dfrac{\frac12+\frac13}{1-\frac16}=\tan^{-1}1=\dfrac\pi4$.",
   r"Third angle $=\pi-\dfrac\pi4$.",
   r"<b>Answer:</b> $\dfrac{3\pi}{4}$."]),
 ("MHT-CET 2025 · 19 Apr (M)", r"If $4\sin^{-1}x+\cos^{-1}x=\pi$, then $x=$",
  r"$\dfrac12$", [r"$\dfrac{1}{\sqrt2}$", r"$\dfrac{\sqrt3}{2}$", r"$0$"],
  [r"Write $\cos^{-1}x=\dfrac\pi2-\sin^{-1}x$.",
   r"$3\sin^{-1}x+\dfrac\pi2=\pi\Rightarrow\sin^{-1}x=\dfrac\pi6$.",
   r"<b>Answer:</b> $x=\dfrac12$."]),
 (P, r"If $\sin^{-1}x=\dfrac{\pi}{5}$, then $\cos^{-1}x=$",
  r"$\dfrac{3\pi}{10}$", [r"$\dfrac{4\pi}{5}$", r"$\dfrac{\pi}{10}$", r"$\dfrac{2\pi}{5}$"],
  [r"$\cos^{-1}x=\dfrac\pi2-\sin^{-1}x=\dfrac\pi2-\dfrac\pi5$.",
   r"<b>Answer:</b> $\dfrac{3\pi}{10}$."]),
 (P, r"$\tan^{-1}\dfrac{1}{2}+\tan^{-1}\dfrac{1}{3}=$",
  r"$\dfrac{\pi}{4}$", [r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{6}$", r"$\dfrac{\pi}{2}$"],
  [r"$xy=\dfrac16<1$: $\tan^{-1}\dfrac{\frac12+\frac13}{1-\frac16}=\tan^{-1}1$.",
   r"<b>Answer:</b> $\dfrac{\pi}{4}$."]),
 (P, r"The value of $\sin\left(\cos^{-1}\dfrac35\right)$ is",
  r"$\dfrac45$", [r"$\dfrac35$", r"$\dfrac34$", r"$\dfrac54$"],
  [r"Let $\theta=\cos^{-1}\dfrac35\in[0,\pi]$, so $\sin\theta\ge0$.",
   r"$\sin\theta=\sqrt{1-\dfrac{9}{25}}=\dfrac45$.",
   r"<b>Answer:</b> $\dfrac45$."]),
], tip="Most inverse-trig sums are solved by converting everything to tan⁻¹ and using the sum formula — watch for xy > 1 (add π).")

add_bank(T, 'Trigonometric Functions', {'Inverse trigonometric functions': 'inverse-properties', 'Solution of a triangle': 'triangle', 'Sine rule': 'triangle',
                                         'Area of a triangle': 'half-angle', 'General solution': 'equations', 'Number of solutions': 'equations',
                                         'Half-angle formulae': 'half-angle', 'Solution of trigonometric equations': 'equations'})
order(T)
write(T, "hsc-12-maths-1-ch3-trigonometric-functions", "Trigonometric Functions")
