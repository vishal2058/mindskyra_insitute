#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 9 – Probability (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "basics", "Sample Space, Events and Odds",
r"""<h4>Classical probability</h4>
<p>$P(A)=\dfrac{\text{favourable outcomes}}{\text{total outcomes}}$, always $0\le P(A)\le1$, and $P(A')=1-P(A)$.</p>
<ul><li>One die: 6 outcomes. Two dice: $6\times6=36$. $n$ coins: $2^n$.</li>
<li>A pack has 52 cards: 4 suits × 13; 12 face cards (J, Q, K).</li></ul>
<h4>Odds</h4>
<p>Odds <b>in favour</b> of $A$ $=a:b$ means $P(A)=\dfrac{a}{a+b}$. Odds <b>against</b> $A$ $=b:a$.</p>""",
[["Probability", r"P(A)=\dfrac{n(A)}{n(S)}"], ["Complement", r"P(A')=1-P(A)"], ["Odds in favour a : b", r"P(A)=\dfrac{a}{a+b}"]],
[
 ("MHT-CET 2025 · 26 Apr (E)", r"The probability that a non-leap year selected at random will contain $53$ Sundays is",
  r"$\dfrac17$", [r"$\dfrac27$", r"$\dfrac{53}{365}$", r"$\dfrac{1}{53}$"],
  [r"A non-leap year has $365=52\times7+1$ days: 52 full weeks and 1 extra day.",
   r"52 full weeks already give 52 Sundays.",
   r"A 53rd Sunday needs the extra day to be a Sunday — 1 chance out of 7 days.",
   r"<b>Answer:</b> $\dfrac17$."]),
 ("MHT-CET 2023 · 9 May (M)", r"$A$, $B$, $C$ are three events, one of which must and only one can happen. The odds in favour of $A$ are $4:6$ and the odds against $B$ are $7:3$. The odds against $C$ are",
  r"$7:3$", [r"$4:6$", r"$6:4$", r"$3:7$"],
  [r"$P(A)=\dfrac{4}{4+6}=0.4$; odds against $B$ $7:3$ ⇒ $P(B)=\dfrac{3}{10}=0.3$.",
   r"Exactly one happens: $P(A)+P(B)+P(C)=1$, so $P(C)=0.3$.",
   r"Odds against $C=P(C'):P(C)=0.7:0.3$.",
   r"<b>Answer:</b> $7:3$."]),
 (P, r"Two fair dice are thrown. The probability that the sum of the numbers is $8$ is",
  r"$\dfrac{5}{36}$", [r"$\dfrac16$", r"$\dfrac{1}{9}$", r"$\dfrac{7}{36}$"],
  [r"Total outcomes $=36$.",
   r"Sum 8: $(2,6),(3,5),(4,4),(5,3),(6,2)$ — 5 outcomes.",
   r"$P=\dfrac{5}{36}$.",
   r"<b>Answer:</b> $\dfrac{5}{36}$."]),
 (P, r"Two cards are drawn at random from a pack of 52. The probability that both are kings is",
  r"$\dfrac{1}{221}$", [r"$\dfrac{1}{169}$", r"$\dfrac{2}{13}$", r"$\dfrac{1}{26}$"],
  [r"Total ways $={}^{52}C_2=\dfrac{52\times51}{2}=1326$.",
   r"Ways to pick 2 kings from 4: ${}^4C_2=6$.",
   r"$P=\dfrac{6}{1326}$.",
   r"<b>Answer:</b> $\dfrac{1}{221}$."]),
], tip=r"Odds $a:b$ in favour ⇒ probability $\dfrac{a}{a+b}$. Always add the two parts of the ratio to get the denominator.")

topic(T, "addition", "Addition Theorem",
r"""<ul><li>$P(A\cup B)=P(A)+P(B)-P(A\cap B)$.</li>
<li>Mutually exclusive ($A\cap B=\varnothing$): $P(A\cup B)=P(A)+P(B)$.</li>
<li>Three events: $P(A\cup B\cup C)=\sum P(A)-\sum P(A\cap B)+P(A\cap B\cap C)$.</li>
<li>Exactly one of $A,B$: $P(A)+P(B)-2P(A\cap B)$.</li></ul>""",
[["Addition theorem", r"P(A\cup B)=P(A)+P(B)-P(A\cap B)"], ["Exactly one", r"P(A)+P(B)-2P(A\cap B)"], ["Neither", r"1-P(A\cup B)"]],
[
 (P, r"If $P(A)=0.5$, $P(B)=0.4$ and $P(A\cap B)=0.2$, then $P(A\cup B)=$",
  r"$0.7$", [r"$0.9$", r"$0.5$", r"$0.2$"],
  [r"Use $P(A\cup B)=P(A)+P(B)-P(A\cap B)$.",
   r"$=0.5+0.4-0.2$.",
   r"$=0.7$.",
   r"<b>Answer:</b> $0.7$."]),
 (P, r"A number is chosen from $1$ to $20$. The probability that it is divisible by $3$ or $5$ is",
  r"$\dfrac{9}{20}$", [r"$\dfrac{1}{2}$", r"$\dfrac{2}{5}$", r"$\dfrac{11}{20}$"],
  [r"Divisible by 3: $3,6,\ldots,18$ → 6 numbers. By 5: $5,10,15,20$ → 4 numbers.",
   r"By both (by 15): just $15$ → 1 number.",
   r"$n(A\cup B)=6+4-1=9$.",
   r"<b>Answer:</b> $\dfrac{9}{20}$."]),
], tip=r"“A or B” means $A\cup B$ — never forget to subtract the overlap $A\cap B$.")

topic(T, "conditional", "Conditional Probability and Independent Events",
r"""<ul><li>$P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}$ — the chance of $A$ when we know $B$ has happened.</li>
<li>Multiplication theorem: $P(A\cap B)=P(A)\,P(B\mid A)$.</li>
<li><b>Independent</b> events: $P(A\cap B)=P(A)P(B)$. Then $A',B'$ are independent too.</li>
<li>“At least one” $=1-P(\text{none})$ — the fastest route.</li></ul>""",
[["Conditional", r"P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}"], ["Independent", r"P(A\cap B)=P(A)P(B)"], ["At least one", r"1-P(A')P(B')P(C')\cdots"]],
[
 ("MHT-CET 2026 · 15 May (E)", r"A husband and wife appear in an interview for two vacancies. The probability of the husband's selection is $\dfrac15$ and that of the wife's selection is $\dfrac17$. The probability that only one of them is selected is",
  r"$\dfrac27$", [r"$\dfrac{1}{35}$", r"$\dfrac{11}{35}$", r"$\dfrac17$"],
  [r"The selections are independent. $P(H)=\dfrac15,\ P(H')=\dfrac45,\ P(W)=\dfrac17,\ P(W')=\dfrac67$.",
   r"Only husband: $\dfrac15\cdot\dfrac67=\dfrac6{35}$. Only wife: $\dfrac45\cdot\dfrac17=\dfrac4{35}$.",
   r"Add: $\dfrac{6+4}{35}=\dfrac{10}{35}$.",
   r"<b>Answer:</b> $\dfrac27$."]),
 ("MHT-CET 2026 · 16 Apr (M)", r"Three ships $A$, $B$, $C$ sail from England to India. The odds in favour of their arriving safely are $2:5$, $3:7$ and $6:11$ respectively. The probability that exactly two of them arrive safely is",
  r"$\dfrac{24}{119}$", [r"$\dfrac{18}{595}$", r"$\dfrac{12}{119}$", r"$\dfrac{36}{119}$"],
  [r"$P(A)=\dfrac27,\ P(B)=\dfrac3{10},\ P(C)=\dfrac6{17}$; complements $\dfrac57,\ \dfrac7{10},\ \dfrac{11}{17}$.",
   r"Exactly two $=\dfrac27\cdot\dfrac3{10}\cdot\dfrac{11}{17}+\dfrac27\cdot\dfrac7{10}\cdot\dfrac6{17}+\dfrac57\cdot\dfrac3{10}\cdot\dfrac6{17}$.",
   r"$=\dfrac{66+84+90}{1190}=\dfrac{240}{1190}$.",
   r"<b>Answer:</b> $\dfrac{24}{119}$."]),
 ("MHT-CET 2023 · 10 May (E)", r"Three ships A, B and C sail from India to Africa. If the odds in favour of the ships reaching safely are $2:5$, $3:7$ and $6:11$ respectively, then the probability of all of them arriving safely is",
  r"$\dfrac{18}{595}$", [r"$\dfrac{11}{34}$", r"$\dfrac{196}{217}$", r"$\dfrac{1}{595}$"],
  [r"Probabilities: $\dfrac27$, $\dfrac3{10}$, $\dfrac6{17}$.",
   r"The ships sail independently, so multiply.",
   r"$\dfrac27\cdot\dfrac3{10}\cdot\dfrac6{17}=\dfrac{36}{1190}$.",
   r"<b>Answer:</b> $\dfrac{18}{595}$."]),
 ("MHT-CET 2024 · 9 May (E)", r"Four persons can hit a target with probabilities $\dfrac12,\ \dfrac13,\ \dfrac14$ and $\dfrac15$ respectively. If all shoot independently, the probability that the target is hit is",
  r"$\dfrac45$", [r"$\dfrac15$", r"$\dfrac35$", r"$\dfrac25$"],
  [r"Target is hit if at least one hits: use $1-P(\text{all miss})$.",
   r"$P(\text{all miss})=\dfrac12\cdot\dfrac23\cdot\dfrac34\cdot\dfrac45=\dfrac15$ (it telescopes).",
   r"$1-\dfrac15$.",
   r"<b>Answer:</b> $\dfrac45$."]),
 (P, r"If $P(A)=0.6$, $P(B)=0.5$ and $P(A\cap B)=0.3$, then $P(A\mid B)$ is",
  r"$0.6$", [r"$0.5$", r"$0.3$", r"$0.8$"],
  [r"$P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}$.",
   r"$=\dfrac{0.3}{0.5}$.",
   r"$=0.6$ — equal to $P(A)$, so $A$ and $B$ are independent.",
   r"<b>Answer:</b> $0.6$."]),
], tip=r"“At least one” → $1-P(\text{none})$. “Exactly one/two” → list each case and add.")

topic(T, "bayes", "Total Probability and Bayes' Theorem",
r"""<p>If $E_1,E_2,\ldots$ are mutually exclusive cases that cover everything, and $A$ is an event:</p>
<ul><li><b>Total probability:</b> $P(A)=\sum P(E_i)P(A\mid E_i)$.</li>
<li><b>Bayes:</b> $P(E_i\mid A)=\dfrac{P(E_i)P(A\mid E_i)}{\sum_j P(E_j)P(A\mid E_j)}$ — “this path ÷ all paths”.</li></ul>
<p>Draw a small tree: first the cases, then the event on each branch.</p>""",
[["Total probability", r"P(A)=\sum_i P(E_i)P(A\mid E_i)"], ["Bayes' theorem", r"P(E_i\mid A)=\dfrac{P(E_i)P(A\mid E_i)}{\sum_j P(E_j)P(A\mid E_j)}"]],
[
 ("MHT-CET 2026 · 19 Apr (E)", r"Bag A contains $3$ white and $5$ black balls, while bag B contains $4$ white and $3$ black balls. One ball is drawn at random from A and put into B; then a ball is drawn from B. The probability that it is white is",
  r"$\dfrac{35}{64}$", [r"$\dfrac{20}{64}$", r"$\dfrac{31}{64}$", r"$\dfrac{32}{64}$"],
  [r"Case 1: white moved (prob $\dfrac38$) ⇒ B has 5 W, 3 B ⇒ P(white) $=\dfrac58$.",
   r"Case 2: black moved (prob $\dfrac58$) ⇒ B has 4 W, 4 B ⇒ P(white) $=\dfrac48$.",
   r"Total: $\dfrac38\cdot\dfrac58+\dfrac58\cdot\dfrac48=\dfrac{15+20}{64}$.",
   r"<b>Answer:</b> $\dfrac{35}{64}$."]),
 ("MHT-CET 2026 · 12 May (E)", r"A man is known to speak the truth in $75\%$ of cases. He throws an unbiased die and reports that it is a six. (When he lies, he still reports a six.) The probability that it is actually a six is",
  r"$\dfrac38$", [r"$\dfrac34$", r"$\dfrac18$", r"$\dfrac58$"],
  [r"Path 1 — six and he tells the truth: $\dfrac16\times\dfrac34=\dfrac18$.",
   r"Path 2 — not six and he lies (reports six): $\dfrac56\times\dfrac14=\dfrac5{24}$.",
   r"Bayes: $\dfrac{1/8}{1/8+5/24}=\dfrac{3/24}{8/24}$.",
   r"<b>Answer:</b> $\dfrac38$."]),
 (P, r"Factory A makes $60\%$ of the bulbs and factory B $40\%$. $2\%$ of A's and $3\%$ of B's bulbs are defective. A bulb picked at random is defective. The probability that it came from A is",
  r"$\dfrac12$", [r"$\dfrac35$", r"$\dfrac25$", r"$\dfrac{1}{3}$"],
  [r"Path A: $0.6\times0.02=0.012$.",
   r"Path B: $0.4\times0.03=0.012$.",
   r"$P(A\mid\text{defective})=\dfrac{0.012}{0.012+0.012}$.",
   r"<b>Answer:</b> $\dfrac12$."]),
], tip=r"Bayes in one line: (probability of the path you want) ÷ (sum of all paths that give the observed result).")

write(T, "hsc-11-maths-1-ch9-probability", "Probability")
