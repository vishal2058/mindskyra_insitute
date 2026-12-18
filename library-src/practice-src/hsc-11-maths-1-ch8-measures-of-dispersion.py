#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 8 – Measures of Dispersion (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "range-md", "Range and Mean Deviation",
r"""<h4>Range</h4>
<p>Range $=$ largest $-$ smallest value. Coefficient of range $=\dfrac{L-S}{L+S}$.</p>
<h4>Mean deviation (MD)</h4>
<p>Average distance of the values from a central value $A$ (mean or median): $\ \text{MD}=\dfrac{\sum|x_i-A|}{n}$; for a frequency table $\dfrac{\sum f_i|x_i-A|}{\sum f_i}$.</p>
<p>Mean deviation is <b>least</b> when taken about the median.</p>""",
[["Range", r"R=L-S"], ["Coefficient of range", r"\dfrac{L-S}{L+S}"], ["Mean deviation", r"\text{MD}=\dfrac{\sum|x_i-A|}{n}"]],
[
 (P, r"The coefficient of range of the data $14,\ 9,\ 21,\ 6,\ 18,\ 30$ is",
  r"$\dfrac23$", [r"$\dfrac12$", r"$24$", r"$\dfrac34$"],
  [r"Largest $L=30$, smallest $S=6$.",
   r"Coefficient of range $=\dfrac{L-S}{L+S}=\dfrac{30-6}{30+6}$.",
   r"$=\dfrac{24}{36}$.",
   r"<b>Answer:</b> $\dfrac23$."]),
 (P, r"The mean deviation about the mean of $3,\ 7,\ 8,\ 10,\ 12$ is",
  r"$2.4$", [r"$2.8$", r"$3.2$", r"$2$"],
  [r"Mean $=\dfrac{3+7+8+10+12}{5}=\dfrac{40}{5}=8$.",
   r"Distances from 8: $5,\ 1,\ 0,\ 2,\ 4$.",
   r"Sum $=12$, so MD $=\dfrac{12}{5}$.",
   r"<b>Answer:</b> $2.4$."]),
 (P, r"The mean deviation about the median of $2,\ 5,\ 6,\ 8,\ 14$ is",
  r"$3$", [r"$2.8$", r"$4$", r"$3.4$"],
  [r"The values are already in order; median (middle value) $=6$.",
   r"Distances from 6: $4,\ 1,\ 0,\ 2,\ 8$.",
   r"Sum $=15$, so MD $=\dfrac{15}{5}$.",
   r"<b>Answer:</b> $3$."]),
], tip=r"Mean deviation uses $|x-A|$ — never let a deviation be negative.")

topic(T, "variance", "Variance and Standard Deviation",
r"""<h4>Definitions</h4>
<p>Variance $\sigma^2=\dfrac{\sum(x_i-\bar x)^2}{n}=\dfrac{\sum x_i^2}{n}-\bar x^{\,2}$ (“mean of squares minus square of mean”). Standard deviation $\sigma=\sqrt{\text{variance}}$.</p>
<h4>Ready results</h4>
<ul><li>First $n$ natural numbers: mean $\dfrac{n+1}{2}$, variance $\dfrac{n^2-1}{12}$.</li>
<li>Any A.P. with common difference $d$ and $n$ terms: variance $=d^2\cdot\dfrac{n^2-1}{12}$.</li>
<li>For grouped data: $\sigma^2=\dfrac{\sum f_ix_i^2}{N}-\left(\dfrac{\sum f_ix_i}{N}\right)^2$.</li></ul>""",
[["Variance", r"\sigma^2=\dfrac{\sum x_i^2}{n}-\bar x^{\,2}"], ["First n naturals", r"\sigma^2=\dfrac{n^2-1}{12}"], ["A.P. with difference d", r"\sigma^2=d^2\cdot\dfrac{n^2-1}{12}"]],
[
 ("MHT-CET 2024 · 4 May (M)", r"The variance of the first $50$ even natural numbers is",
  r"$833$", [r"$\dfrac{833}{4}$", r"$437$", r"$\dfrac{437}{4}$"],
  [r"The numbers $2,4,\ldots,100$ are $2\times(1,2,\ldots,50)$ — an A.P. with $d=2$, $n=50$.",
   r"Variance of $1,\ldots,50$ $=\dfrac{50^2-1}{12}=\dfrac{2499}{12}$.",
   r"Multiplying every value by 2 multiplies the variance by $2^2=4$: $\dfrac{4\times2499}{12}=\dfrac{2499}{3}$.",
   r"<b>Answer:</b> $833$."]),
 ("MHT-CET 2022 · 7 Aug (E)", r"The variance of the first $10$ multiples of $3$ is",
  r"$74.25$", [r"$8.25$", r"$24.75$", r"$82.5$"],
  [r"$3,6,\ldots,30$ is $3\times(1,\ldots,10)$.",
   r"Variance of $1,\ldots,10$ $=\dfrac{10^2-1}{12}=\dfrac{99}{12}=8.25$.",
   r"Multiply by $3^2=9$: $9\times8.25$.",
   r"<b>Answer:</b> $74.25$."]),
 ("MHT-CET 2022 · 7 Aug (M)", r"If the standard deviation of the first $n$ natural numbers is $2$, then $n=$",
  r"$7$", [r"$5$", r"$6$", r"$8$"],
  [r"Variance of the first $n$ natural numbers $=\dfrac{n^2-1}{12}$.",
   r"SD $=2$ ⇒ variance $=4$: $\dfrac{n^2-1}{12}=4$.",
   r"$n^2-1=48\Rightarrow n^2=49$.",
   r"<b>Answer:</b> $n=7$."]),
 ("MHT-CET 2023 · 10 May (M)", r"The variance of the first six prime numbers greater than $5$ is",
  r"$28$", [r"$30$", r"$26$", r"$15$"],
  [r"The numbers: $7,\ 11,\ 13,\ 17,\ 19,\ 23$. Mean $=\dfrac{90}{6}=15$.",
   r"Deviations: $-8,-4,-2,2,4,8$; squares: $64,16,4,4,16,64$.",
   r"Sum of squares $=168$; variance $=\dfrac{168}{6}$.",
   r"<b>Answer:</b> $28$."]),
 ("MHT-CET 2022 · 10 Aug (M)", r"For a given data, $n=60$, $\sum x^2=18000$ and $\sum x=960$. Then the variance is",
  r"$44$", [r"$300$", r"$256$", r"$\sqrt{44}$"],
  [r"Mean $\bar x=\dfrac{960}{60}=16$.",
   r"Mean of squares $=\dfrac{18000}{60}=300$.",
   r"Variance $=300-16^2=300-256$.",
   r"<b>Answer:</b> $44$."]),
 ("MHT-CET 2021 · 20 Sep (E)", r"If the variance of the numbers $2,\ 3,\ 11$ and $x$ is $\dfrac{49}{4}$, then $x=$",
  r"$6$ or $\dfrac{14}{3}$", [r"$5$ or $\dfrac{14}{3}$", r"$6$ or $\dfrac{16}{3}$", r"$4$ or $6$"],
  [r"$\bar x=\dfrac{16+x}{4}$ and $\dfrac{\sum x^2}{4}=\dfrac{134+x^2}{4}$.",
   r"$\dfrac{134+x^2}{4}-\dfrac{(16+x)^2}{16}=\dfrac{49}{4}$; multiply by 16: $536+4x^2-256-32x-x^2=196$.",
   r"$3x^2-32x+84=0\Rightarrow x=\dfrac{32\pm4}{6}$.",
   r"<b>Answer:</b> $x=6$ or $\dfrac{14}{3}$."]),
], tip=r"For $1,2,\ldots,n$ the variance is $\dfrac{n^2-1}{12}$ — and for any A.P. multiply by $d^2$.")

topic(T, "change", "Effect of Change of Origin and Scale",
r"""<p>If every value is changed to $y=ax+b$:</p>
<ul><li>Mean: $\bar y=a\bar x+b$ (both $a$ and $b$ act).</li>
<li>Variance: $\sigma_y^2=a^2\sigma_x^2$; SD: $\sigma_y=|a|\sigma_x$ — <b>adding a constant does not change spread</b>.</li></ul>""",
[["Mean", r"\bar y=a\bar x+b"], ["Variance", r"\sigma_y^2=a^2\sigma_x^2"], ["SD", r"\sigma_y=|a|\,\sigma_x"]],
[
 ("MHT-CET 2022 · 6 Aug (E)", r"The variance and mean of $15$ observations are $6$ and $10$ respectively. If each observation is increased by $8$, then the new variance and new mean are respectively",
  r"$6,\ 18$", [r"$14,\ 10$", r"$14,\ 18$", r"$6,\ 10$"],
  [r"Adding a constant shifts every value — and the mean — by that constant.",
   r"New mean $=10+8=18$.",
   r"The distances between values do not change, so the variance stays $6$.",
   r"<b>Answer:</b> $6$ and $18$."]),
 ("MHT-CET 2023 · 14 May (M)", r"The variance of $20$ observations is $5$. If each observation is multiplied by $2$, then the new variance is",
  r"$20$", [r"$10$", r"$5$", r"$40$"],
  [r"If $y=ax$, then $\sigma_y^2=a^2\sigma_x^2$.",
   r"Here $a=2$, so the variance is multiplied by $4$.",
   r"$4\times5=20$.",
   r"<b>Answer:</b> $20$."]),
 ("MHT-CET 2021 · 20 Sep (M)", r"If $1$ is added to each of the first $10$ natural numbers, then the variance of the numbers so obtained is",
  r"$8.25$", [r"$9.25$", r"$6.5$", r"$2.87$"],
  [r"Adding 1 to every number does not change the variance.",
   r"Variance of $1,\ldots,10$ $=\dfrac{10^2-1}{12}$.",
   r"$=\dfrac{99}{12}$.",
   r"<b>Answer:</b> $8.25$."]),
 ("MHT-CET 2021 · 22 Sep (M)", r"If the variance of the data $2,\ 4,\ 5,\ 6,\ 8,\ 17$ is $23.33$, then the variance of $4,\ 8,\ 10,\ 12,\ 16,\ 34$ is",
  r"$93.32$", [r"$23.33$", r"$46.66$", r"$25.33$"],
  [r"Each new value is twice the old one: $y=2x$.",
   r"Variance is multiplied by $2^2=4$.",
   r"$4\times23.33=93.32$.",
   r"<b>Answer:</b> $93.32$ (about $93.33$)."]),
], tip=r"Adding/subtracting a constant changes the mean only. Multiplying by $a$ multiplies the SD by $|a|$ and the variance by $a^2$.")

topic(T, "corrected", "Missing, Combined and Corrected Values; Coefficient of Variation",
r"""<ul><li>From mean and variance you know $\sum x=n\bar x$ and $\sum x^2=n(\sigma^2+\bar x^{\,2})$ — use these to find missing values or correct wrong ones.</li>
<li>Coefficient of variation: $\text{C.V.}=\dfrac{\sigma}{\bar x}\times100$. The group with <b>smaller</b> C.V. is more consistent.</li></ul>""",
[["Sum of values", r"\sum x=n\bar x"], ["Sum of squares", r"\sum x^2=n(\sigma^2+\bar x^{\,2})"], ["Coefficient of variation", r"\text{C.V.}=\dfrac{\sigma}{\bar x}\times100"]],
[
 ("MHT-CET 2022 · 5 Aug (E)", r"The mean of $5$ observations is $4.4$ and their variance is $8.24$. If three of the observations are $1,\ 2$ and $6$, then the other two are",
  r"$4$ and $9$", [r"$5$ and $8$", r"$3$ and $10$", r"$6$ and $7$"],
  [r"$\sum x=5\times4.4=22$, so the other two add to $22-9=13$.",
   r"$\sum x^2=5(8.24+4.4^2)=5(8.24+19.36)=138$; the other two give $138-41=97$.",
   r"$a+b=13$, $a^2+b^2=97$ ⇒ $2ab=169-97=72$, $ab=36$.",
   r"<b>Answer:</b> roots of $t^2-13t+36=0$: $4$ and $9$."]),
 ("MHT-CET 2022 · 11 Aug (M)", r"In an experiment with $15$ observations on $x$, $\sum x^2=2830$ and $\sum x=170$. One observation that was $20$ was found to be wrong and was replaced by its correct value $30$. The corrected variance is",
  r"$78$", [r"$188.66$", r"$177.33$", r"$8.33$"],
  [r"Correct sums: $\sum x=170-20+30=180$ and $\sum x^2=2830-400+900=3330$.",
   r"Corrected mean $=\dfrac{180}{15}=12$.",
   r"Corrected variance $=\dfrac{3330}{15}-12^2=222-144$.",
   r"<b>Answer:</b> $78$."]),
 (P, r"Two groups have means $50$ and $40$ and standard deviations $10$ and $6$. Which is more consistent?",
  r"The second group (C.V. $15\%$)", [r"The first group (C.V. $20\%$)", r"Both are equally consistent", r"Cannot be decided"],
  [r"C.V. $=\dfrac{\sigma}{\bar x}\times100$.",
   r"Group 1: $\dfrac{10}{50}\times100=20\%$. Group 2: $\dfrac{6}{40}\times100=15\%$.",
   r"Smaller C.V. means more consistent.",
   r"<b>Answer:</b> the second group."]),
], tip=r"Missing or wrong values? Rebuild $\sum x$ and $\sum x^2$, fix them, then recompute $\dfrac{\sum x^2}{n}-\bar x^{\,2}$.")

write(T, "hsc-11-maths-1-ch8-measures-of-dispersion", "Measures of Dispersion")
