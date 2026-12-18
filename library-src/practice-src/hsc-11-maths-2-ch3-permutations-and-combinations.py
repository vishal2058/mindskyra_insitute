#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 3 – Permutations and Combinations (MHT-CET PYQ practice). Run this file to rebuild its JSON.
Year-tagged cards are real MHT-CET questions (stems from the shift-wise listings on questions.examside.com);
answers re-solved and options written by MindSkyra."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "fpc", "Counting Principle and Factorial",
r"""<h4>Fundamental principle of counting</h4>
<ul><li><b>AND</b> (one job after another) → <b>multiply</b> the number of ways.</li>
<li><b>OR</b> (either this case or that case) → <b>add</b> the number of ways.</li></ul>
<h4>Factorial</h4>
<p>$n!=1\cdot2\cdot3\cdots n$, $\ 0!=1$, and $n!=n\cdot(n-1)!$.</p>
<p>Every $n!$ with $n\ge5$ ends in $0$ — handy for unit-digit questions.</p>""",
[["Multiplication rule", r"\text{AND}\ \Rightarrow\ m\times n"], ["Addition rule", r"\text{OR}\ \Rightarrow\ m+n"], ["Factorial", r"n!=n(n-1)!,\quad0!=1"]],
[
 ("MHT-CET 2026 · 15 May (M)", r"How many numbers (without repetition) between $400$ and $1000$ can be made with the digits $2,\ 3,\ 4,\ 5,\ 6$ and $0$?",
  r"$60$", [r"$120$", r"$80$", r"$100$"],
  [r"The numbers are 3-digit; the hundreds digit must be $4,\ 5$ or $6$ → 3 ways.",
   r"Tens digit: any of the 5 remaining digits (0 allowed) → 5 ways.",
   r"Units digit: 4 digits left → 4 ways.",
   r"<b>Answer:</b> $3\times5\times4=60$."]),
 ("MHT-CET 2026 · 20 May (M)", r"The digit at the unit place of the sum $1!+2!+3!+\cdots+50!$ is",
  r"$3$", [r"$0$", r"$1$", r"$9$"],
  [r"From $5!$ onwards every factorial contains $2\times5=10$, so it ends in 0.",
   r"Only $1!+2!+3!+4!=1+2+6+24=33$ affects the unit digit.",
   r"Unit digit of 33 is 3.",
   r"<b>Answer:</b> $3$."]),
 ("MHT-CET 2021 · 21 Sep (E)", r"For a set of five true-or-false questions, no student has written all correct answers and no two students have given the same sequence of answers. The maximum number of students in the class is",
  r"$31$", [r"$32$", r"$30$", r"$25$"],
  [r"Each question has 2 possible answers, so there are $2^5=32$ different answer sequences.",
   r"One of them is the all-correct sequence — nobody wrote it.",
   r"Each student has a different sequence, so at most $32-1$ students.",
   r"<b>Answer:</b> $31$."]),
], tip=r"Fill the most restricted place first (like the first digit), then the others.")

topic(T, "perm", "Permutations — Arrangements",
r"""<ul><li>Arrangements of $r$ out of $n$ different things: ${}^nP_r=\dfrac{n!}{(n-r)!}$; all $n$: $n!$.</li>
<li>With repeated things ($p$ alike, $q$ alike…): $\dfrac{n!}{p!\,q!\cdots}$.</li>
<li><b>Together</b>: tie them into one block, arrange, then arrange inside the block.</li>
<li><b>Not together / alternating</b>: place the others first, then put these in the gaps.</li></ul>""",
[["nPr", r"{}^nP_r=\dfrac{n!}{(n-r)!}"], ["With repetition of objects", r"\dfrac{n!}{p!\,q!\,r!}"], ["Gap method", r"\text{arrange others, then choose gaps}"]],
[
 ("MHT-CET 2021 · 20 Sep (M)", r"All the letters of the word ABRACADABRA are arranged in different possible ways. The number of arrangements in which the vowels are together is",
  r"$1260$", [r"$1200$", r"$1240$", r"$1220$"],
  [r"Vowels: A, A, A, A, A (five A's). Consonants: B, B, R, R, C, D.",
   r"Tie the five A's into one block: now 7 objects, with B twice and R twice.",
   r"Arrangements $=\dfrac{7!}{2!\,2!}=\dfrac{5040}{4}$; inside the block the A's are identical (1 way).",
   r"<b>Answer:</b> $1260$."]),
 ("MHT-CET 2026 · 17 Apr (M)", r"The number of arrangements of the letters of the word SOLAPUR in which consonants and vowels are alternate is",
  r"$144$", [r"$72$", r"$288$", r"$5040$"],
  [r"Vowels: O, A, U (3). Consonants: S, L, P, R (4). Total 7 letters.",
   r"Alternating with 4 C's and 3 V's is possible only as C V C V C V C.",
   r"Consonants in their 4 places: $4!=24$; vowels in their 3 places: $3!=6$.",
   r"<b>Answer:</b> $24\times6=144$."]),
 ("MHT-CET 2021 · 23 Sep (M)", r"Out of $7$ consonants and $4$ vowels, the number of words (not necessarily meaningful) that can be made, each containing $3$ consonants and $2$ vowels, is",
  r"$25200$", [r"$210$", r"$24400$", r"$2520$"],
  [r"Choose the letters: ${}^7C_3\times{}^4C_2=35\times6=210$ ways.",
   r"Each choice has 5 different letters, which can be arranged in $5!=120$ ways.",
   r"Total $=210\times120$.",
   r"<b>Answer:</b> $25200$."]),
 (P, r"In how many ways can the letters of the word PENCIL be arranged so that the vowels are never together?",
  r"$480$", [r"$240$", r"$600$", r"$720$"],
  [r"Total arrangements of 6 different letters: $6!=720$.",
   r"Vowels E, I together: block + 4 consonants = 5 objects → $5!\times2!=240$.",
   r"Never together $=720-240$.",
   r"<b>Answer:</b> $480$."]),
], tip=r"“Together” → make a block. “Never together” → total minus together, or use the gap method.")

topic(T, "circular", "Circular Permutations",
r"""<ul><li>$n$ different things round a table: $(n-1)!$ (fix one person, arrange the rest).</li>
<li>Necklace or garland (clockwise = anticlockwise): $\dfrac{(n-1)!}{2}$.</li>
<li>No two of a group together at a round table: seat the others first, then fill the gaps between them.</li></ul>""",
[["Round table", r"(n-1)!"], ["Necklace / garland", r"\dfrac{(n-1)!}{2}"]],
[
 ("MHT-CET 2022 · 10 Aug (M)", r"The number of ways in which $6$ men and $5$ women can sit at a round table if no two women sit together is",
  r"$86400$", [r"$43200$", r"$14400$", r"$720$"],
  [r"Seat the 6 men first round the table: $(6-1)!=120$ ways.",
   r"This makes 6 gaps between the men.",
   r"Put the 5 women in 5 of these 6 gaps: ${}^6P_5=720$ ways.",
   r"<b>Answer:</b> $120\times720=86400$."]),
 ("MHT-CET 2026 · 11 Apr (E)", r"The number of ways in which $8$ beads of different colours can be strung into a necklace is",
  r"$2520$", [r"$5040$", r"$40320$", r"$1260$"],
  [r"Circular arrangement of 8 different beads: $(8-1)!=7!=5040$.",
   r"A necklace can be turned over, so clockwise and anticlockwise are the same.",
   r"Divide by 2.",
   r"<b>Answer:</b> $2520$."]),
 (P, r"In how many ways can $5$ boys and $5$ girls sit at a round table so that no two girls are together?",
  r"$2880$", [r"$14400$", r"$1440$", r"$576$"],
  [r"Seat the 5 boys: $(5-1)!=24$ ways.",
   r"There are 5 gaps between them.",
   r"Arrange the 5 girls in the 5 gaps: $5!=120$ ways.",
   r"<b>Answer:</b> $24\times120=2880$."]),
], tip=r"Round table: fix one person to kill the rotations → $(n-1)!$. Necklace: also divide by 2.")

topic(T, "comb", "Combinations — Selections",
r"""<ul><li>${}^nC_r=\dfrac{n!}{r!\,(n-r)!}$; $\ {}^nC_r={}^nC_{n-r}$; $\ {}^nC_r+{}^nC_{r-1}={}^{n+1}C_r$.</li>
<li>If ${}^nC_x={}^nC_y$, then $x=y$ or $x+y=n$.</li>
<li>${}^nC_r$ is greatest at $r=\dfrac n2$ ($n$ even) or $r=\dfrac{n\pm1}{2}$ ($n$ odd).</li>
<li>Diagonals of an $n$-gon: ${}^nC_2-n=\dfrac{n(n-3)}{2}$. Handshakes among $n$ people: ${}^nC_2$.</li></ul>""",
[["nCr", r"{}^nC_r=\dfrac{n!}{r!(n-r)!}"], ["Pascal's rule", r"{}^nC_r+{}^nC_{r-1}={}^{n+1}C_r"], ["Symmetry", r"{}^nC_r={}^nC_{n-r}"], ["Diagonals", r"\dfrac{n(n-3)}{2}"]],
[
 ("MHT-CET 2026 · 14 May (M)", r"In a polygon the number of diagonals is $54$. Then the number of sides of the polygon is",
  r"$12$", [r"$10$", r"$9$", r"$11$"],
  [r"Diagonals of an $n$-gon $=\dfrac{n(n-3)}{2}$.",
   r"$\dfrac{n(n-3)}{2}=54\Rightarrow n^2-3n-108=0$.",
   r"$(n-12)(n+9)=0$, and $n$ must be positive.",
   r"<b>Answer:</b> $12$."]),
 ("MHT-CET 2021 · 22 Sep (M)", r"A polygon has $44$ diagonals. Then the number of its sides is",
  r"$11$", [r"$12$", r"$10$", r"$9$"],
  [r"$\dfrac{n(n-3)}{2}=44\Rightarrow n^2-3n-88=0$.",
   r"$(n-11)(n+8)=0$.",
   r"Take the positive root.",
   r"<b>Answer:</b> $11$."]),
 ("MHT-CET 2023 · 9 May (M)", r"At the end of a meeting everyone shook hands with everyone else, and $45$ handshakes were exchanged. The number of members present was",
  r"$10$", [r"$15$", r"$20$", r"$21$"],
  [r"Each handshake is a pair of members: ${}^nC_2=45$.",
   r"$\dfrac{n(n-1)}{2}=45\Rightarrow n(n-1)=90$.",
   r"$10\times9=90$.",
   r"<b>Answer:</b> $10$."]),
 ("MHT-CET 2026 · 19 Apr (E)", r"If ${}^nC_4$, ${}^nC_5$ and ${}^nC_6$ are in arithmetic progression, then $n=$",
  r"$7$ or $14$", [r"$7$ only", r"$14$ only", r"$8$ or $12$"],
  [r"A.P. ⇒ $2\,{}^nC_5={}^nC_4+{}^nC_6$. Divide by ${}^nC_5$: $2=\dfrac{5}{n-4}+\dfrac{n-5}{6}$.",
   r"Multiply by $6(n-4)$: $12(n-4)=30+(n-5)(n-4)$.",
   r"$n^2-21n+98=0\Rightarrow(n-7)(n-14)=0$.",
   r"<b>Answer:</b> $n=7$ or $14$."]),
 ("MHT-CET 2026 · 13 May (E)", r"The sum of the greatest values of ${}^{15}C_r$ and ${}^{12}C_r$ is",
  r"$7359$", [r"$6435$", r"$7371$", r"$6930$"],
  [r"${}^{15}C_r$ is greatest at $r=7$ (or 8): ${}^{15}C_7=6435$.",
   r"${}^{12}C_r$ is greatest at $r=6$: ${}^{12}C_6=924$.",
   r"Add them.",
   r"<b>Answer:</b> $6435+924=7359$."]),
 ("MHT-CET 2025 · 23 Apr (E)", r"If ${}^{15}C_4+{}^{15}C_5={}^{16}C_r$, then $r=$",
  r"$5$ or $11$", [r"$4$ or $12$", r"$5$ only", r"$9$"],
  [r"Pascal's rule: ${}^nC_r+{}^nC_{r-1}={}^{n+1}C_r$.",
   r"So ${}^{15}C_5+{}^{15}C_4={}^{16}C_5$.",
   r"${}^{16}C_5={}^{16}C_r$ ⇒ $r=5$ or $r=16-5$.",
   r"<b>Answer:</b> $r=5$ or $11$."]),
 ("MHT-CET 2023 · 13 May (E)", r"Five students are selected from $n$ students such that the ratio of the number of ways in which $2$ particular students are selected to the number of ways in which they are not selected is $2:3$. Then $n=$",
  r"$11$", [r"$5$", r"$6$", r"not possible"],
  [r"Both selected: choose 3 more from $n-2$: ${}^{n-2}C_3$. Both not selected: ${}^{n-2}C_5$.",
   r"$\dfrac{{}^{n-2}C_3}{{}^{n-2}C_5}=\dfrac{5!}{3!}\cdot\dfrac{(n-7)!}{(n-5)!}=\dfrac{20}{(n-5)(n-6)}$, and this must equal $\dfrac23$.",
   r"$(n-5)(n-6)=30\Rightarrow n-5=6$.",
   r"<b>Answer:</b> $n=11$."]),
 ("MHT-CET 2022 · 10 Aug (E)", r"The total number of ways of dividing $52$ cards equally amongst $4$ players is",
  r"$\dfrac{52!}{(13!)^4}$", [r"$\dfrac{52!}{(13!)^4\,4!}$", r"$\dfrac{52!}{13!\,4!}$", r"$\dfrac{52!}{4!}$"],
  [r"Player 1 gets 13 of 52: ${}^{52}C_{13}$; player 2 gets 13 of the rest: ${}^{39}C_{13}$; then ${}^{26}C_{13}$ and ${}^{13}C_{13}$.",
   r"Multiply: $\dfrac{52!}{13!\,39!}\cdot\dfrac{39!}{13!\,26!}\cdot\dfrac{26!}{13!\,13!}\cdot1$.",
   r"Everything cancels except $\dfrac{52!}{(13!)^4}$. (Players are different people, so no division by $4!$.)",
   r"<b>Answer:</b> $\dfrac{52!}{(13!)^4}$."]),
], tip=r"${}^nC_x={}^nC_y$ gives two answers: $x=y$ or $x+y=n$ — CET options often list both.")

topic(T, "conditions", "Selections with Conditions",
r"""<ul><li>“At least” / “at most”: split into cases and <b>add</b>; or use total minus the unwanted cases.</li>
<li>Selection then arrangement (choose a team, then a leader/order): <b>multiply</b> by the arrangements.</li>
<li>Write each case as a row: (how many from group A, how many from group B).</li></ul>""",
[["Case method", r"\text{total}=\sum_{\text{cases}}{}^{a}C_{i}\cdot{}^{b}C_{j}"], ["Complement", r"\text{at least one}=\text{all}-\text{none}"]],
[
 ("MHT-CET 2026 · 14 May (E)", r"A man has $7$ relatives: $4$ ladies and $3$ gentlemen. His wife also has $7$ relatives: $3$ ladies and $4$ gentlemen. In how many ways can they invite a dinner party of $3$ ladies and $3$ gentlemen so that there are $3$ of the man's relatives and $3$ of the wife's relatives?",
  r"$485$", [r"$500$", r"$324$", r"$468$"],
  [r"Cases (man's L, man's G) and the wife then gives the rest: (3,0), (2,1), (1,2), (0,3).",
   r"(3,0): ${}^4C_3\cdot{}^4C_3=16$. (2,1): ${}^4C_2\,{}^3C_1\cdot{}^3C_1\,{}^4C_2=6\cdot3\cdot3\cdot6=324$.",
   r"(1,2): ${}^4C_1\,{}^3C_2\cdot{}^3C_2\,{}^4C_1=4\cdot3\cdot3\cdot4=144$. (0,3): ${}^3C_3\cdot{}^3C_3=1$.",
   r"<b>Answer:</b> $16+324+144+1=485$."]),
 ("MHT-CET 2024 · 15 May (E)", r"There are $3$ sections in a question paper and each section contains $5$ questions. A candidate has to answer $5$ questions, choosing at least one from each section. The number of ways of choosing is",
  r"$2250$", [r"$750$", r"$1500$", r"$2255$"],
  [r"Possible splits of 5 over 3 sections (each ≥ 1): $(3,1,1)$ and $(2,2,1)$ in some order.",
   r"$(3,1,1)$: 3 orders × ${}^5C_3\cdot5\cdot5=3\times250=750$.",
   r"$(2,2,1)$: 3 orders × ${}^5C_2\cdot{}^5C_2\cdot5=3\times500=1500$.",
   r"<b>Answer:</b> $750+1500=2250$."]),
 ("MHT-CET 2024 · 3 May (E)", r"A committee of $11$ members is to be formed from $8$ males and $5$ females. If $m$ is the number of ways with at least $6$ males and $n$ the number of ways with at least $3$ females, then",
  r"$m=n=78$", [r"$m+n=68$", r"$m=n=68$", r"$n=m-8$"],
  [r"At least 6 males: $(6M,5F)+(7M,4F)+(8M,3F)={}^8C_6+{}^8C_7\,{}^5C_4+{}^5C_3=28+40+10=78$.",
   r"At least 3 females with 11 members means at most 8 males — always true here.",
   r"So $n$ counts the same committees: $n=78$.",
   r"<b>Answer:</b> $m=n=78$."]),
 ("MHT-CET 2023 · 14 May (M)", r"A linguistic club has $6$ girls and $4$ boys. A team of $4$ members including a leader (chosen from these 4) is to be selected. If the team has at most one boy, the number of ways is",
  r"$380$", [r"$140$", r"$320$", r"$76$"],
  [r"No boy: ${}^6C_4=15$. One boy: ${}^6C_3\cdot{}^4C_1=20\times4=80$.",
   r"Teams $=15+80=95$.",
   r"Choose the leader from the 4 members: 4 ways.",
   r"<b>Answer:</b> $95\times4=380$."]),
 ("MHT-CET 2022 · 11 Aug (E)", r"A question paper has $11$ questions in two sections: section I has $6$ and section II has $5$. In how many ways can a student select $6$ questions taking at least $2$ from each section?",
  r"$425$", [r"$275$", r"$350$", r"$225$"],
  [r"Cases (I, II): (2,4), (3,3), (4,2).",
   r"(2,4): ${}^6C_2\,{}^5C_4=15\times5=75$; (3,3): ${}^6C_3\,{}^5C_3=20\times10=200$.",
   r"(4,2): ${}^6C_4\,{}^5C_2=15\times10=150$.",
   r"<b>Answer:</b> $75+200+150=425$."]),
], tip=r"Make a small table of cases before calculating — it prevents missed or double-counted cases.")

write(T, "hsc-11-maths-2-ch3-permutations-and-combinations", "Permutations and Combinations")
