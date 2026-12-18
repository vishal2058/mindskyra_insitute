#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 6 – Functions (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "domain-range", "Domain and Range",
r"""<h4>Domain — where the formula makes sense</h4>
<ul><li>$\sqrt{u}$ needs $u\ge0$; $\ \dfrac1{\sqrt u}$ needs $u>0$.</li>
<li>$\dfrac pq$ needs $q\ne0$.</li>
<li>$\log u$ needs $u>0$.</li>
<li>Several conditions together → take the <b>common</b> part (intersection).</li></ul>
<h4>Range — what values come out</h4>
<p>Solve $y=f(x)$ for $x$ and see which $y$ give an allowed $x$; or use known bounds like $a^x>0$, $-1\le\sin x\le1$.</p>""",
[["Square root", r"\sqrt u:\ u\ge0"], ["Log", r"\log u:\ u>0"], ["Fraction", r"\dfrac pq:\ q\ne0"]],
[
 ("MHT-CET 2021 · 22 Sep (M)", r"The domain of the function $f(x)=\sqrt{x-1}+\sqrt{6-x}$ is",
  r"$[1,6]$", [r"$[1,\infty)$", r"$(-\infty,6)$", r"$(1,6)$"],
  [r"First root: $x-1\ge0\Rightarrow x\ge1$.",
   r"Second root: $6-x\ge0\Rightarrow x\le6$.",
   r"Both must hold: $1\le x\le6$.",
   r"<b>Answer:</b> $[1,6]$."]),
 ("MHT-CET 2021 · 20 Sep (M)", r"The domain of the function $f(x)=\dfrac{1}{\sqrt{x+|x|}}$ is",
  r"$(0,\infty)$", [r"$(-\infty,0)$", r"$[0,\infty)$", r"$(-\infty,\infty)$"],
  [r"We need $x+|x|>0$ (inside a root in the denominator).",
   r"If $x\le0$: $|x|=-x$, so $x+|x|=0$ — not allowed.",
   r"If $x>0$: $x+|x|=2x>0$ ✔.",
   r"<b>Answer:</b> $(0,\infty)$."]),
 ("MHT-CET 2021 · 23 Sep (E)", r"The domain of the function $\log_{10}(x^2-5x+6)$ is",
  r"$(-\infty,2)\cup(3,\infty)$", [r"$(2,3)$", r"$[2,3]$", r"$\mathbb R-\{2,3\}$"],
  [r"Log needs $x^2-5x+6>0$.",
   r"Factor: $(x-2)(x-3)>0$.",
   r"A product of two factors is positive when both have the same sign: $x<2$ or $x>3$.",
   r"<b>Answer:</b> $(-\infty,2)\cup(3,\infty)$."]),
 ("MHT-CET 2021 · 23 Sep (M)", r"The range of the function $f(x)=3+2^x+4^x$ is",
  r"$(3,\infty)$", [r"$[3,\infty)$", r"$(-\infty,\infty)$", r"$(-\infty,3]$"],
  [r"$2^x>0$ and $4^x>0$ for every real $x$, so $f(x)>3$.",
   r"As $x\to-\infty$, both tend to 0, so $f(x)$ comes as close to 3 as we like but never equals it.",
   r"As $x\to\infty$, $f(x)\to\infty$.",
   r"<b>Answer:</b> $(3,\infty)$."]),
 (P, r"The range of $f(x)=\dfrac{x}{1+x^2}$, $x\in\mathbb R$, is",
  r"$\left[-\dfrac12,\dfrac12\right]$", [r"$[-1,1]$", r"$\left(-\dfrac12,\dfrac12\right)$", r"$[0,1]$"],
  [r"$y=\dfrac{x}{1+x^2}\Rightarrow yx^2-x+y=0$; for real $x$ the discriminant must be $\ge0$.",
   r"$1-4y^2\ge0\Rightarrow y^2\le\dfrac14$.",
   r"$y=\pm\dfrac12$ are reached at $x=\pm1$.",
   r"<b>Answer:</b> $\left[-\dfrac12,\dfrac12\right]$."]),
], tip=r"Write each restriction separately, then take the common part on a number line.")

topic(T, "composite", "Composite Functions",
r"""<p>$(f\circ g)(x)=f\big(g(x)\big)$ — do $g$ first, then $f$. In general $f\circ g\ne g\circ f$.</p>
<ul><li>To find $f$ from $f(g(x))$: put $t=g(x)$, write $x$ in terms of $t$, and substitute.</li>
<li>If $f(f(x))=x$, then $f$ is its own inverse, and $f(f(f(a)))=f(a)$.</li></ul>""",
[["Composite", r"(f\circ g)(x)=f\big(g(x)\big)"], ["Self-inverse", r"f\circ f=I\ \Rightarrow\ f^{-1}=f"]],
[
 ("MHT-CET 2019 · 2 May (M)", r"If $f(x)=3x-2$ and $g(x)=x^2$, then $(f\circ g)(x)=$",
  r"$3x^2-2$", [r"$(3x-2)^2$", r"$9x^2-2$", r"$3x^2+2$"],
  [r"$(f\circ g)(x)=f\big(g(x)\big)=f(x^2)$.",
   r"Replace $x$ by $x^2$ in $f(x)=3x-2$.",
   r"$f(x^2)=3x^2-2$.",
   r"<b>Answer:</b> $3x^2-2$."]),
 ("MHT-CET 2019 · 2 May (E)", r"If $f(x)=3x+6$, $g(x)=4x+k$ and $(f\circ g)(x)=(g\circ f)(x)$, then $k=$",
  r"$9$", [r"$6$", r"$3$", r"$18$"],
  [r"$f(g(x))=3(4x+k)+6=12x+3k+6$.",
   r"$g(f(x))=4(3x+6)+k=12x+24+k$.",
   r"Equal: $3k+6=24+k\Rightarrow2k=18$.",
   r"<b>Answer:</b> $k=9$."]),
 ("MHT-CET 2026 · 19 Apr (E)", r"If $g(x)=1-\sqrt x$ and $f\big(g(x)\big)=5+4\sqrt x+x$, then the value of $f(6)$ is",
  r"$10$", [r"$5$", r"$15$", r"$46$"],
  [r"Let $t=1-\sqrt x$, so $\sqrt x=1-t$ and $x=(1-t)^2$.",
   r"$f(t)=5+4(1-t)+(1-t)^2=t^2-6t+10$.",
   r"$f(6)=36-36+10$.",
   r"<b>Answer:</b> $10$."]),
 ("MHT-CET 2023 · 12 May (M)", r"If $g(x)=1+\sqrt x$ and $f\big(g(x)\big)=3+2\sqrt x+x$, then $f(x)=$",
  r"$2+x^2$", [r"$1+x^2$", r"$1+2x^2$", r"$x^2+2x$"],
  [r"Let $t=1+\sqrt x$, so $\sqrt x=t-1$ and $x=(t-1)^2$.",
   r"$f(t)=3+2(t-1)+(t-1)^2=3+2t-2+t^2-2t+1$.",
   r"The $2t$ terms cancel: $f(t)=t^2+2$.",
   r"<b>Answer:</b> $f(x)=2+x^2$."]),
 ("MHT-CET 2020 · 14 Oct (E)", r"If $f(x)=\dfrac{3x+4}{5x-7}$, $x\ne\dfrac75$ and $g(x)=\dfrac{7x+4}{5x-3}$, $x\ne\dfrac35$, then $(f\circ g)(x)=$",
  r"$x$", [r"$\dfrac1x$", r"$-x$", r"$\dfrac{41}{x}$"],
  [r"$f(g)=\dfrac{3\frac{7x+4}{5x-3}+4}{5\frac{7x+4}{5x-3}-7}$; multiply top and bottom by $(5x-3)$.",
   r"Top: $21x+12+20x-12=41x$.",
   r"Bottom: $35x+20-35x+21=41$.",
   r"<b>Answer:</b> $\dfrac{41x}{41}=x$ ($g$ is the inverse of $f$)."]),
 ("MHT-CET 2020 · 12 Oct (E)", r"If $f(x)=\dfrac{4x+7}{7x-4}$, $x\ne\dfrac47$, then $f\big(f(f(2))\big)=$",
  r"$\dfrac32$", [r"$2$", r"$\dfrac23$", r"$\dfrac{15}{4}$"],
  [r"Check $f(f(x))$: top $=\dfrac{4(4x+7)+7(7x-4)}{7x-4}=\dfrac{65x}{7x-4}$, bottom $=\dfrac{7(4x+7)-4(7x-4)}{7x-4}=\dfrac{65}{7x-4}$.",
   r"So $f(f(x))=x$, and $f(f(f(2)))=f(2)$.",
   r"$f(2)=\dfrac{8+7}{14-4}=\dfrac{15}{10}$.",
   r"<b>Answer:</b> $\dfrac32$."]),
 ("MHT-CET 2020 · 15 Oct (E)", r"If $f(x)=2x^2+bx+c$ with $f(0)=3$ and $f(2)=1$, then $(f\circ f)(1)=$",
  r"$3$", [r"$0$", r"$1$", r"$-2$"],
  [r"$f(0)=c=3$. $\ f(2)=8+2b+3=1\Rightarrow b=-5$.",
   r"$f(x)=2x^2-5x+3$, so $f(1)=2-5+3=0$.",
   r"$(f\circ f)(1)=f(0)=3$.",
   r"<b>Answer:</b> $3$."]),
], tip=r"To find $f$ from $f(g(x))$: call $g(x)=t$, express $x$ through $t$, substitute — then rename $t$ as $x$.")

topic(T, "inverse", "Inverse Functions and Functional Equations",
r"""<h4>Inverse</h4>
<p>$f^{-1}$ exists when $f$ is one-one and onto. To find it: write $y=f(x)$, solve for $x$, then swap the letters.</p>
<p>For $f(x)=\dfrac{ax+b}{cx+d}$: $\ f^{-1}(x)=\dfrac{dx-b}{a-cx}$ (swap $a,d$ and change signs of $b,c$). If $d=-a$, $f$ is its own inverse.</p>
<h4>Functional equations</h4>
<p>If the equation has $f(x)$ and $f(\text{something})$, replace $x$ by that something to get a second equation, then solve the two like simultaneous equations.</p>""",
[["Inverse of (ax+b)/(cx+d)", r"f^{-1}(x)=\dfrac{dx-b}{a-cx}"], ["Self-inverse test", r"d=-a"]],
[
 ("MHT-CET 2026 · 20 Apr (E)", r"If $f(x)=\dfrac{2x-1}{x+5}$, $x\ne-5$, then $f^{-1}(x)=$",
  r"$\dfrac{5x+1}{2-x}$", [r"$\dfrac{x+5}{2x-1}$", r"$\dfrac{5x-1}{2-x}$", r"$\dfrac{2-x}{5x+1}$"],
  [r"Let $y=\dfrac{2x-1}{x+5}$, so $xy+5y=2x-1$.",
   r"Collect $x$: $x(y-2)=-1-5y\Rightarrow x=\dfrac{5y+1}{2-y}$.",
   r"Swap $y$ to $x$.",
   r"<b>Answer:</b> $f^{-1}(x)=\dfrac{5x+1}{2-x}$."]),
 ("MHT-CET 2020 · 19 Oct (M)", r"If $f:\mathbb R\to\mathbb R$ is given by $f(x)=7x+8$, then $f^{-1}(x)=$",
  r"$\dfrac{x-8}{7}$", [r"$\dfrac{x+8}{7}$", r"$7x-8$", r"$\dfrac{1}{7x+8}$"],
  [r"$y=7x+8$.",
   r"$x=\dfrac{y-8}{7}$.",
   r"Swap letters.",
   r"<b>Answer:</b> $f^{-1}(x)=\dfrac{x-8}{7}$."]),
 ("MHT-CET 2020 · 16 Oct (M)", r"If $f(x)=\dfrac{2x+3}{3x-2}$, $x\ne\dfrac23$, then $(f\circ f)(x)=$",
  r"$x$", [r"$-x$", r"$\dfrac1x$", r"$\dfrac{2x+3}{3x-2}$"],
  [r"Here $a=2$, $d=-2$: $d=-a$, so $f$ should be its own inverse.",
   r"Check: $f(f(x))=\dfrac{2(2x+3)+3(3x-2)}{3(2x+3)-2(3x-2)}$ (after clearing $3x-2$).",
   r"$=\dfrac{13x}{13}$.",
   r"<b>Answer:</b> $x$."]),
 ("MHT-CET 2026 · 15 May (E)", r"If $f(x)+2f(1-x)=x^2+5$ for all real $x$, then $f(x)=$",
  r"$\dfrac{x^2-4x+7}{3}$", [r"$\dfrac{x^2+4x+7}{3}$", r"$x^2-4x+7$", r"$\dfrac{x^2-2x+5}{3}$"],
  [r"Replace $x$ by $1-x$: $f(1-x)+2f(x)=(1-x)^2+5$.",
   r"Multiply this by 2 and subtract the original: $3f(x)=2\big[(1-x)^2+5\big]-(x^2+5)$.",
   r"$=2-4x+2x^2+10-x^2-5=x^2-4x+7$.",
   r"<b>Answer:</b> $f(x)=\dfrac{x^2-4x+7}{3}$."]),
 ("MHT-CET 2024 · 4 May (M)", r"If $f(x)=\log_e\left(\dfrac{1-x}{1+x}\right)$, $|x|<1$, then $f(a)+f(b)=$",
  r"$f\left(\dfrac{a+b}{1+ab}\right)$", [r"$f(a+b)$", r"$f\left(\dfrac{a-b}{1-ab}\right)$", r"$f(ab)$"],
  [r"$f(a)+f(b)=\log\dfrac{(1-a)(1-b)}{(1+a)(1+b)}=\log\dfrac{1+ab-(a+b)}{1+ab+(a+b)}$.",
   r"Divide top and bottom by $1+ab$: $\log\dfrac{1-\frac{a+b}{1+ab}}{1+\frac{a+b}{1+ab}}$.",
   r"That is $f$ evaluated at $\dfrac{a+b}{1+ab}$.",
   r"<b>Answer:</b> $f\left(\dfrac{a+b}{1+ab}\right)$."]),
 ("MHT-CET 2020 · 15 Oct (M)", r"If $f(x)=x^2-3x+4$ and $f(x)=f(2x+1)$, then $x=$",
  r"$-1$ or $\dfrac23$", [r"$1$ or $-\dfrac23$", r"$2$ or $\dfrac13$", r"$0$ or $1$"],
  [r"$f(2x+1)=(2x+1)^2-3(2x+1)+4=4x^2-2x+2$.",
   r"Set equal: $x^2-3x+4=4x^2-2x+2\Rightarrow3x^2+x-2=0$.",
   r"$(3x-2)(x+1)=0$.",
   r"<b>Answer:</b> $x=\dfrac23$ or $-1$."]),
], tip=r"$f(x)$ and $f(1-x)$ (or $f(\dfrac1x)$) in one equation → substitute to get a second equation and eliminate.")

topic(T, "special", "Special Functions: Modulus, Greatest Integer, Fractional Part",
r"""<ul><li><b>Modulus</b> $|x|$: $x$ if $x\ge0$, $-x$ if $x<0$.</li>
<li><b>Greatest integer</b> $[x]$: largest integer $\le x$. $[2.7]=2$, $[-1.32]=-2$ (not $-1$!).</li>
<li><b>Fractional part</b> $\{x\}=x-[x]$, always $0\le\{x\}<1$. $\{-0.32\}=0.68$.</li>
<li><b>Signum</b> $\operatorname{sgn}x$: $1,\ 0,\ -1$ for $x>0,\ x=0,\ x<0$.</li></ul>""",
[["Greatest integer", r"[x]\le x<[x]+1"], ["Fractional part", r"\{x\}=x-[x],\ \ 0\le\{x\}<1"], ["[x + n]", r"[x+n]=[x]+n\ (n\in\mathbb Z)"]],
[
 ("MHT-CET 2021 · 21 Sep (M)", r"If $f(x)=3[x]+5\{x+1\}$, where $[x]$ is the greatest integer function and $\{x\}$ the fractional part function, then $f(-1.32)=$",
  r"$-2.6$", [r"$-4.6$", r"$-7.4$", r"$-1.6$"],
  [r"$[-1.32]=-2$ (the largest integer not more than $-1.32$).",
   r"$x+1=-0.32$, and $\{-0.32\}=-0.32-[-0.32]=-0.32-(-1)=0.68$.",
   r"$f=3(-2)+5(0.68)=-6+3.4$.",
   r"<b>Answer:</b> $-2.6$."]),
 (P, r"The solution set of $[x]^2-5[x]+6=0$, where $[\cdot]$ is the greatest integer function, is",
  r"$[2,4)$", [r"$\{2,3\}$", r"$[2,3]$", r"$(2,4)$"],
  [r"Treat $[x]$ as a variable: $([x]-2)([x]-3)=0$, so $[x]=2$ or $[x]=3$.",
   r"$[x]=2\Rightarrow2\le x<3$; $\ [x]=3\Rightarrow3\le x<4$.",
   r"Join them: $2\le x<4$.",
   r"<b>Answer:</b> $[2,4)$."]),
 (P, r"If $f(x)=|x-2|+|x+3|$, then $f(0)+f(-4)$ equals",
  r"$12$", [r"$10$", r"$5$", r"$7$"],
  [r"$f(0)=|-2|+|3|=2+3=5$.",
   r"$f(-4)=|-6|+|-1|=6+1=7$.",
   r"Add them.",
   r"<b>Answer:</b> $12$."]),
], tip=r"For negative numbers, $[x]$ goes to the <b>more negative</b> integer: $[-1.3]=-2$.")

write(T, "hsc-11-maths-2-ch6-functions", "Functions")
