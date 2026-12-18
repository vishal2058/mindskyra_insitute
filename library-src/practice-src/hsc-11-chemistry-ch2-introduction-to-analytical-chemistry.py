#!/usr/bin/env python3
"""HSC Class 11 Chemistry Ch 2 – Introduction to Analytical Chemistry (MHT-CET pattern practice). Run this file to rebuild its JSON."""
from _chem import topic, write, q
T = []

topic(T, "analysis", "Qualitative & Quantitative Analysis, Significant Figures",
r"""<p><b>Analytical chemistry</b> finds what is present (<b>qualitative</b> analysis) and how much is present (<b>quantitative</b> analysis: gravimetric, volumetric/titrimetric, instrumental).</p>
<p><b>Significant figures</b> = all certain digits + the first uncertain digit. Rules:</p>
<ul><li>All non-zero digits count: 285 → 3.</li><li>Zeros between non-zero digits count: 2005 → 4.</li>
<li>Leading zeros never count: 0.0052 → 2.</li><li>Trailing zeros after a decimal point count: 2.500 → 4; in a whole number without a decimal point they are ambiguous (use scientific notation).</li>
<li>Exact numbers (counted objects, defined values) have infinite significant figures.</li></ul>
<p><b>Calculations</b>: in × and ÷, the answer has as many significant figures as the <b>least precise</b> number; in + and −, as many <b>decimal places</b> as the number with fewest decimal places. Rounding: if the dropped digit is &gt; 5 round up, &lt; 5 leave it; if exactly 5, make the preceding digit even.</p>""",
[["Scientific notation", r"N\times10^n,\ \ 1\le N<10"], ["Multiplication/division", r"\text{sig. figs of answer}=\min(\text{sig. figs of data})"]],
[
 q("P", r"How many significant figures are there in 0.00520?",
   r"3", [r"5", r"2", r"6"],
   [r"Leading zeros (0.00) are not significant.", r"5, 2 and the trailing zero after the decimal point are significant → 3."]),
 q("P", r"The number of significant figures in 2.0050 is",
   r"5", [r"4", r"3", r"2"],
   [r"Zeros between non-zero digits count and the final zero after the decimal point counts: 2, 0, 0, 5, 0 → 5."]),
 q("P", r"The number of significant figures in 6.022 × 10<sup>23</sup> is",
   r"4", [r"23", r"3", r"27"],
   [r"Only the digits of the coefficient (6.022) are significant; the power of ten only sets the size."]),
 q("P", r"The result of 4.2 × 2.316 expressed to the correct significant figures is",
   r"9.7", [r"9.7272", r"9.73", r"10"],
   [r"4.2 has 2 significant figures (the least), so the product 9.7272 is rounded to 2 → 9.7."]),
 q("P", r"12.11 + 18.0 + 1.012 expressed to the correct significant figures is",
   r"31.1", [r"31.122", r"31.12", r"31"],
   [r"Sum = 31.122. In addition keep the fewest decimal places (18.0 has one) → 31.1."]),
 q("P", r"Rounding 2.735 to three significant figures (using the even rule) gives",
   r"2.74", [r"2.73", r"2.7", r"2.735"],
   [r"Dropped digit is exactly 5 → make the preceding digit even: 3 → 4 → 2.74."]),
 q("P", r"Rounding 2.745 to three significant figures (using the even rule) gives",
   r"2.74", [r"2.75", r"2.7", r"2.745"],
   [r"Dropped digit is 5; the preceding digit 4 is already even, so it stays → 2.74."]),
 q("P", r"Finding which ions are present in a salt sample is",
   r"qualitative analysis", [r"quantitative analysis", r"gravimetric analysis", r"titrimetric analysis"],
   [r"Qualitative = what is present; quantitative = how much."]),
 q("P", r"Determining the amount of chloride in a sample by precipitating and weighing AgCl is",
   r"gravimetric analysis", [r"volumetric analysis", r"qualitative analysis", r"chromatography"],
   [r"Gravimetric analysis measures the mass of a pure, stable precipitate."]),
 q("P", r"Express 0.000 4508 in scientific notation.",
   r"4.508 × 10<sup>−4</sup>", [r"4.508 × 10<sup>4</sup>", r"45.08 × 10<sup>−5</sup>", r"0.4508 × 10<sup>−3</sup>"],
   [r"Move the decimal 4 places right so that 1 ≤ N < 10 → 4.508 × 10⁻⁴."]),
], tip=r"Leading zeros never count; trailing zeros after a decimal point always count.")

topic(T, "errors", "Accuracy, Precision & Errors",
r"""<ul><li><b>Accuracy</b> = closeness of a measurement to the <b>true</b> value. <b>Precision</b> = closeness of repeated measurements to <b>each other</b>. Results can be precise without being accurate.</li>
<li><b>Determinate (systematic) errors</b>: have a definite cause and direction — faulty instrument, impure reagent, wrong method, personal bias; can be corrected.</li>
<li><b>Indeterminate (random) errors</b>: unpredictable small variations; reduced by taking the mean of many readings.</li></ul>""",
[["Absolute error", r"E=x_{\text{observed}}-x_{\text{true}}"], ["Percent (relative) error", r"\%\ \text{error}=\dfrac{|x_o-x_t|}{x_t}\times100"],
 ["Mean of n readings", r"\bar x=\dfrac{x_1+x_2+\cdots+x_n}{n}"]],
[
 q("P", r"Three students measure a 2.00 g sample: A gets 1.95, 1.93, 1.94 g; B gets 2.01, 1.99, 2.00 g. Which statement is correct?",
   r"B’s results are both accurate and precise; A’s are precise but not accurate", [r"A’s results are accurate and precise", r"Both are inaccurate", r"B’s results are precise but not accurate"],
   [r"A’s values agree with each other (precise) but are far from 2.00 (inaccurate).", r"B’s values agree and average exactly 2.00 → accurate and precise."]),
 q("P", r"The true value of a measurement is 25.0 mL and the observed value is 24.5 mL. The percent error is",
   r"2 %", [r"0.5 %", r"20 %", r"4 %"],
   [r"$\dfrac{|24.5-25.0|}{25.0}\times100=\dfrac{0.5}{25}\times100=2\ \%$"]),
 q("P", r"An error caused by a wrongly calibrated burette is a",
   r"determinate (systematic) error", [r"random error", r"indeterminate error", r"gross accidental error that cannot be corrected"],
   [r"It always shifts the result in the same direction and can be found and corrected (recalibration)."]),
 q("P", r"Random (indeterminate) errors can be reduced by",
   r"taking the mean of a large number of readings", [r"using an impure reagent", r"changing the method once", r"ignoring all readings"],
   [r"Random errors are equally likely to be positive or negative, so averaging cancels them out."]),
 q("P", r"The mean of the readings 10.2, 10.4 and 10.3 mL is",
   r"10.3 mL", [r"10.4 mL", r"30.9 mL", r"10.2 mL"],
   [r"(10.2 + 10.4 + 10.3)/3 = 30.9/3 = 10.3 mL."]),
 q("P", r"Precision refers to",
   r"the agreement among repeated measurements", [r"the agreement with the true value", r"the number of instruments used", r"the size of the sample"],
   [r"Precision is about reproducibility; accuracy is about correctness."]),
], tip=r"Accuracy → true value. Precision → repeat readings agree. Systematic errors can be corrected; random errors are averaged out.")

topic(T, "titrimetry", "Mole Concept in Analysis: Titrimetric (Volumetric) Analysis",
r"""<p>In a <b>titration</b> a solution of known concentration (the <b>standard</b> solution, in the burette) reacts with a measured volume of the unknown. The <b>end point</b> is shown by an indicator.</p>
<ul><li><b>Primary standards</b> (pure, stable, non-hygroscopic, high molar mass): oxalic acid H<sub>2</sub>C<sub>2</sub>O<sub>4</sub>·2H<sub>2</sub>O, anhydrous Na<sub>2</sub>CO<sub>3</sub>, K<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>. NaOH and KMnO<sub>4</sub> are secondary standards (NaOH absorbs moisture and CO<sub>2</sub>).</li>
<li>Indicators: <b>phenolphthalein</b> (colourless in acid, pink in base; strong base vs any acid), <b>methyl orange</b> (red in acid, yellow in base; strong acid vs weak base). KMnO<sub>4</sub> titrations need no indicator (self-indicator).</li>
<li>Use the balanced equation: moles of acid and base react in the stoichiometric ratio.</li></ul>""",
[["Titration formula (a, b = stoichiometric coefficients)", r"\dfrac{M_1V_1}{a}=\dfrac{M_2V_2}{b}"],
 ["Moles in a solution", r"n=M\times V\ (\text{L})"], ["Mass of solute for a standard solution", r"m=M\times V\ (\text{L})\times M_{\text{molar}}"]],
[
 q("P", r"25.0 mL of NaOH is neutralised by 20.0 mL of 0.10 M HCl. The molarity of NaOH is",
   r"0.080 M", [r"0.125 M", r"0.10 M", r"0.20 M"],
   [r"NaOH + HCl → NaCl + H₂O (1 : 1).", r"$M=\dfrac{0.10\times20.0}{25.0}=0.080$ M"]),
 q("P", r"20 mL of 0.1 M H<sub>2</sub>SO<sub>4</sub> is neutralised by how many mL of 0.1 M NaOH?",
   r"40 mL", [r"20 mL", r"10 mL", r"80 mL"],
   [r"H₂SO₄ + 2NaOH: moles of NaOH = 2 × (0.1 × 0.020) = 0.004.", r"V = 0.004/0.1 = 0.040 L = 40 mL."]),
 q("P", r"The mass of oxalic acid dihydrate (M = 126) needed to make 250 mL of 0.1 M solution is",
   r"3.15 g", [r"12.6 g", r"31.5 g", r"1.26 g"],
   [r"$m=0.1\times0.250\times126=3.15$ g"]),
 q("P", r"Which of the following is a primary standard?",
   r"Anhydrous sodium carbonate", [r"Sodium hydroxide", r"Potassium permanganate", r"Hydrochloric acid"],
   [r"Na₂CO₃ is pure, stable and non-hygroscopic. NaOH absorbs H₂O and CO₂; KMnO₄ decomposes slowly; HCl is volatile."]),
 q("P", r"Which indicator is suitable for titrating a weak acid (acetic acid) with a strong base (NaOH)?",
   r"Phenolphthalein", [r"Methyl orange", r"Starch", r"No indicator works"],
   [r"The end point lies in the basic range (pH 8–10), where phenolphthalein changes from colourless to pink."]),
 q("P", r"In titrations with KMnO<sub>4</sub>, no separate indicator is needed because",
   r"KMnO<sub>4</sub> acts as a self-indicator (its pink colour persists at the end point)", [r"KMnO<sub>4</sub> is colourless", r"the reaction is not a redox reaction", r"starch is formed automatically"],
   [r"Purple MnO₄⁻ is decolourised (→ Mn²⁺) until all reductant is used; one extra drop gives a permanent pink."]),
 q("P", r"Methyl orange shows which colours in acidic and basic solutions?",
   r"red in acid, yellow in base", [r"colourless in acid, pink in base", r"yellow in acid, red in base", r"blue in acid, red in base"],
   [r"Methyl orange changes in the range pH 3.1–4.4: red below, yellow above."]),
 q("P", r"0.53 g of Na<sub>2</sub>CO<sub>3</sub> (M = 106) is dissolved to make 100 mL of solution. Its molarity is",
   r"0.05 M", [r"0.5 M", r"0.005 M", r"5.3 M"],
   [r"n = 0.53/106 = 0.005 mol; M = 0.005/0.100 = 0.05 M."]),
], tip=r"Titration: M₁V₁/a = M₂V₂/b, using the coefficients from the balanced equation.")

write(T, "hsc-11-chemistry-ch2-introduction-to-analytical-chemistry", "Introduction to Analytical Chemistry")
