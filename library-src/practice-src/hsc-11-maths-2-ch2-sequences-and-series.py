#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 2 – Sequences and Series. Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "ap-hp", "Arithmetic and Harmonic Progressions",
r"""<h4>A.P. — add the same number $d$ each time</h4>
<p>$t_n=a+(n-1)d$, $\quad S_n=\dfrac n2[2a+(n-1)d]=\dfrac n2(a+l)$.</p>
<ul><li>Three numbers in A.P.: take $a-d,\ a,\ a+d$. Arithmetic mean of $a,b$: $\dfrac{a+b}{2}$.</li>
<li>$t_n=S_n-S_{n-1}$ for any sequence.</li></ul>
<h4>H.P. — reciprocals are in A.P.</h4>
<p>To work with an H.P., flip every term, solve the A.P., then flip back. Harmonic mean of $a,b$: $\dfrac{2ab}{a+b}$.</p>""",
[["n-th term", r"t_n=a+(n-1)d"], ["Sum of n terms", r"S_n=\dfrac n2[2a+(n-1)d]"], ["Any sequence", r"t_n=S_n-S_{n-1}"], ["H.M.", r"H=\dfrac{2ab}{a+b}"]],
[
 ("MHT-CET 2020 · 13 Oct (E)", r"For a harmonic progression, if $t_7=\dfrac1{10}$ and $t_{12}=\dfrac1{25}$, then $t_{20}=$",
  r"$\dfrac1{49}$", [r"$\dfrac1{41}$", r"$\dfrac1{45}$", r"$49$"],
  [r"Reciprocals form an A.P.: $T_7=10$ and $T_{12}=25$.",
   r"$5d=25-10\Rightarrow d=3$; $a=10-6d=-8$.",
   r"$T_{20}=a+19d=-8+57=49$.",
   r"<b>Answer:</b> $t_{20}=\dfrac1{49}$."]),
 ("MHT-CET 2020 · 16 Oct (M)", r"For an arithmetic progression, $9$ times the $9^{\text{th}}$ term is equal to $13$ times the $13^{\text{th}}$ term. Then the $22^{\text{nd}}$ term is",
  r"$0$", [r"$22$", r"$1$", r"$-1$"],
  [r"$9(a+8d)=13(a+12d)$.",
   r"$9a+72d=13a+156d\Rightarrow4a=-84d\Rightarrow a=-21d$.",
   r"$t_{22}=a+21d=-21d+21d$.",
   r"<b>Answer:</b> $0$."]),
 ("MHT-CET 2019 · 2 May (E)", r"If $\displaystyle\sum_{r=1}^{n}(2r+1)=440$, then $n=$",
  r"$20$", [r"$21$", r"$22$", r"$19$"],
  [r"$\sum(2r+1)=2\sum r+\sum1=2\cdot\dfrac{n(n+1)}{2}+n$.",
   r"$=n^2+n+n=n^2+2n$.",
   r"$n^2+2n-440=0\Rightarrow(n+22)(n-20)=0$.",
   r"<b>Answer:</b> $n=20$."]),
 ("MHT-CET 2020 · 15 Oct (M)", r"If $\dfrac14,\ a,\ b,\ \dfrac1{19}$ are in H.P., then $a$ and $b$ are",
  r"$\dfrac19$ and $\dfrac1{14}$", [r"$\dfrac1{14}$ and $\dfrac19$", r"$\dfrac18$ and $\dfrac1{12}$", r"$9$ and $14$"],
  [r"Reciprocals $4,\ \dfrac1a,\ \dfrac1b,\ 19$ are in A.P.",
   r"$4+3d=19\Rightarrow d=5$.",
   r"$\dfrac1a=9$ and $\dfrac1b=14$.",
   r"<b>Answer:</b> $a=\dfrac19$, $b=\dfrac1{14}$."]),
 (P, r"The sum of all two-digit numbers divisible by $7$ is",
  r"$728$", [r"$700$", r"$742$", r"$686$"],
  [r"The numbers: $14,21,\ldots,98$ — an A.P. with $a=14$, $d=7$, $l=98$.",
   r"Number of terms: $n=\dfrac{98-14}{7}+1=13$.",
   r"$S=\dfrac n2(a+l)=\dfrac{13}{2}(14+98)=\dfrac{13\times112}{2}$.",
   r"<b>Answer:</b> $728$."]),
], tip=r"H.P. questions: flip everything into an A.P., solve, and flip back at the end.")

topic(T, "gp", "Geometric Progression and Sum to Infinity",
r"""<h4>G.P. — multiply by the same number $r$ each time</h4>
<p>$t_n=ar^{n-1}$, $\quad S_n=\dfrac{a(r^n-1)}{r-1}\ (r\ne1)$.</p>
<ul><li>If $|r|<1$: $\ S_\infty=\dfrac{a}{1-r}$.</li>
<li>Geometric mean of $a,b$: $\sqrt{ab}$. Always A.M. $\ge$ G.M. $\ge$ H.M. (positive numbers) and $G^2=AH$.</li>
<li>If $S_n=k(r^n-1)$ for every $n$, the sequence is a G.P. with ratio $r$.</li></ul>""",
[["n-th term", r"t_n=ar^{n-1}"], ["Sum of n terms", r"S_n=\dfrac{a(r^n-1)}{r-1}"], ["Sum to infinity", r"S_\infty=\dfrac a{1-r},\ |r|<1"], ["Means", r"A\ge G\ge H,\quad G^2=AH"]],
[
 ("MHT-CET 2020 · 19 Oct (M)", r"The sum of the first four terms of a G.P. is $160$ and the common ratio is $3$. Then the $4^{\text{th}}$ term is",
  r"$108$", [r"$118$", r"$100$", r"$102$"],
  [r"$S_4=a(1+3+9+27)=40a$.",
   r"$40a=160\Rightarrow a=4$.",
   r"$t_4=ar^3=4\times27$.",
   r"<b>Answer:</b> $108$."]),
 ("MHT-CET 2019 · 2 May (E)", r"If the sum of an infinite G.P. is $9$ and the sum of its first two terms is $5$, then the common ratio is",
  r"$\pm\dfrac23$", [r"$\pm\dfrac13$", r"$\dfrac23$ only", r"$\pm\dfrac{\sqrt5}{3}$"],
  [r"$\dfrac{a}{1-r}=9$ and $a+ar=a(1+r)=5$.",
   r"Put $a=9(1-r)$: $9(1-r)(1+r)=5\Rightarrow1-r^2=\dfrac59$.",
   r"$r^2=\dfrac49$.",
   r"<b>Answer:</b> $r=\pm\dfrac23$ (both have $|r|<1$)."]),
 ("MHT-CET 2019 · 2 May (M)", r"For a G.P., if $S_n=\dfrac{4^n-3^n}{3^n}$, then $t_2=$",
  r"$\dfrac49$", [r"$\dfrac13$", r"$\dfrac79$", r"$\dfrac{16}{9}$"],
  [r"$S_n=\left(\dfrac43\right)^n-1$.",
   r"$S_1=\dfrac43-1=\dfrac13$ and $S_2=\dfrac{16}{9}-1=\dfrac79$.",
   r"$t_2=S_2-S_1=\dfrac79-\dfrac39$.",
   r"<b>Answer:</b> $\dfrac49$."]),
 ("MHT-CET 2020 · 14 Oct (M)", r"For a sequence $(t_n)$, if $S_n=7(3^n-1)$, then the sequence is",
  r"a G.P. with common ratio $3$", [r"an A.P. with common difference $3$", r"a G.P. with common ratio $7$", r"neither an A.P. nor a G.P."],
  [r"$t_n=S_n-S_{n-1}=7(3^n-3^{n-1})=7\cdot3^{n-1}(3-1)$.",
   r"$t_n=14\cdot3^{n-1}$.",
   r"Each term is 3 times the previous one; $t_1=S_1=14$ fits too.",
   r"<b>Answer:</b> a G.P. with first term 14 and ratio 3."]),
 (P, r"The value of $0.\overline{36}$ as a fraction is",
  r"$\dfrac{4}{11}$", [r"$\dfrac{9}{25}$", r"$\dfrac{36}{100}$", r"$\dfrac{3}{11}$"],
  [r"$0.\overline{36}=0.36+0.0036+\cdots$, a G.P. with $a=0.36$, $r=0.01$.",
   r"$S_\infty=\dfrac{0.36}{1-0.01}=\dfrac{0.36}{0.99}$.",
   r"$=\dfrac{36}{99}$.",
   r"<b>Answer:</b> $\dfrac{4}{11}$."]),
], tip=r"Given $S_n$ instead of terms? Use $t_n=S_n-S_{n-1}$ — it works for every kind of sequence.")

topic(T, "special", "Special Series and the Exponential Series",
r"""<h4>Sums of powers of natural numbers</h4>
<p>$\sum n=\dfrac{n(n+1)}{2},\quad\sum n^2=\dfrac{n(n+1)(2n+1)}{6},\quad\sum n^3=\left[\dfrac{n(n+1)}{2}\right]^2$.</p>
<p>For a series like $\sum t_r$, write $t_r$ as a polynomial in $r$ and use these three results.</p>
<h4>Exponential series</h4>
<p>$e^x=1+x+\dfrac{x^2}{2!}+\dfrac{x^3}{3!}+\cdots$, so the coefficient of $x^n$ in $e^{kx}$ is $\dfrac{k^n}{n!}$.</p>""",
[["Σn", r"\dfrac{n(n+1)}{2}"], ["Σn²", r"\dfrac{n(n+1)(2n+1)}{6}"], ["Σn³", r"\left[\dfrac{n(n+1)}{2}\right]^2"], ["Exponential series", r"e^x=\sum_{n\ge0}\dfrac{x^n}{n!}"]],
[
 ("MHT-CET 2020 · 12 Oct (E)", r"$5^2+6^2+7^2+\cdots+20^2=$",
  r"$2840$", [r"$2870$", r"$2830$", r"$2780$"],
  [r"Write it as $(1^2+\cdots+20^2)-(1^2+\cdots+4^2)$.",
   r"$\sum_{1}^{20}n^2=\dfrac{20\cdot21\cdot41}{6}=2870$.",
   r"$1^2+2^2+3^2+4^2=30$.",
   r"<b>Answer:</b> $2870-30=2840$."]),
 ("MHT-CET 2020 · 20 Oct (E)", r"The coefficient of $x^6$ in the series of $e^{2x}$ is",
  r"$\dfrac{4}{45}$", [r"$\dfrac{2}{45}$", r"$\dfrac{64}{45}$", r"$\dfrac{1}{720}$"],
  [r"$e^{2x}=\sum\dfrac{(2x)^n}{n!}$, so the coefficient of $x^6$ is $\dfrac{2^6}{6!}$.",
   r"$2^6=64$ and $6!=720$.",
   r"$\dfrac{64}{720}=\dfrac{4}{45}$.",
   r"<b>Answer:</b> $\dfrac{4}{45}$."]),
 (P, r"The sum $1\cdot2+2\cdot3+3\cdot4+\cdots$ up to $10$ terms is",
  r"$440$", [r"$385$", r"$330$", r"$495$"],
  [r"$t_r=r(r+1)=r^2+r$.",
   r"$\sum_{1}^{10}r^2=385$ and $\sum_{1}^{10}r=55$.",
   r"$S=385+55$.",
   r"<b>Answer:</b> $440$ (also $=\dfrac{n(n+1)(n+2)}{3}=\dfrac{10\cdot11\cdot12}{3}$)."]),
 (P, r"$1^3+2^3+\cdots+10^3=$",
  r"$3025$", [r"$385$", r"$2025$", r"$3045$"],
  [r"$\sum n^3=\left[\dfrac{n(n+1)}{2}\right]^2$.",
   r"$\dfrac{10\times11}{2}=55$.",
   r"$55^2=3025$.",
   r"<b>Answer:</b> $3025$."]),
], tip=r"Sum of cubes = (sum of numbers)$^2$. For a part sum like $5^2+\cdots+20^2$, subtract the missing start.")

write(T, "hsc-11-maths-2-ch2-sequences-and-series", "Sequences and Series")
