#!/usr/bin/env python3
"""HSC Class 11 Maths Part 2 Ch 5 – Sets and Relations. Run this file to rebuild its JSON.
Not a named MHT-CET Std XI chapter; year-tagged cards are real MHT-CET questions, the rest are CET-pattern practice."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "sets", "Sets, Subsets and Power Set",
r"""<h4>Ways to write a set</h4>
<p>Roster form $\{2,3,5,7\}$ or set-builder form $\{x\mid x\text{ is a prime},\ x<10\}$.</p>
<ul><li>Empty set $\varnothing$ has no element; a singleton has exactly one.</li>
<li>$A\subseteq B$ if every element of $A$ is in $B$.</li>
<li>If $n(A)=n$, then $A$ has $2^n$ subsets — this collection is the <b>power set</b> $P(A)$; proper subsets: $2^n-1$.</li>
<li>Intervals: $[a,b]$ includes both ends, $(a,b)$ excludes both.</li></ul>""",
[["Number of subsets", r"n\big(P(A)\big)=2^{n(A)}"], ["Proper subsets", r"2^{n}-1"]],
[
 ("MHT-CET 2020 · 13 Oct (E)", r"If $A=\{x\mid x\text{ is a prime number},\ 0\le x\le9\}$, then the number of elements of the power set of $A$ is",
  r"$16$", [r"$12$", r"$4$", r"$8$"],
  [r"Primes between 0 and 9: $2,3,5,7$. So $n(A)=4$.",
   r"The power set has $2^{n(A)}$ elements.",
   r"$2^4=16$.",
   r"<b>Answer:</b> $16$."]),
 (P, r"The number of proper subsets of $\{a,b,c,d,e\}$ is",
  r"$31$", [r"$32$", r"$25$", r"$30$"],
  [r"$n(A)=5$, so it has $2^5=32$ subsets.",
   r"A proper subset is any subset except $A$ itself.",
   r"$32-1=31$.",
   r"<b>Answer:</b> $31$."]),
 (P, r"Which of the following is the empty set?",
  r"$\{x\in\mathbb R\mid x^2+1=0\}$", [r"$\{x\in\mathbb R\mid x^2-1=0\}$", r"$\{0\}$", r"$\{x\in\mathbb N\mid x<2\}$"],
  [r"$x^2+1=0$ needs $x^2=-1$ — impossible for a real number.",
   r"$x^2-1=0$ gives $\pm1$; $\{0\}$ has the element 0; $\{x\in\mathbb N\mid x<2\}=\{1\}$.",
   r"Only the first set has no element.",
   r"<b>Answer:</b> $\{x\in\mathbb R\mid x^2+1=0\}$."]),
], tip=r"$\{0\}$ and $\{\varnothing\}$ are <b>not</b> empty — each has one element.")

topic(T, "operations", "Operations on Sets and Venn Diagrams",
r"""<ul><li>$A\cup B$ (in $A$ or $B$), $A\cap B$ (in both), $A-B$ (in $A$, not in $B$), $A'$ (complement, everything not in $A$).</li>
<li>De Morgan: $(A\cup B)'=A'\cap B'$ and $(A\cap B)'=A'\cup B'$.</li>
<li>$n(A\cup B)=n(A)+n(B)-n(A\cap B)$.</li>
<li>Three sets: $n(A\cup B\cup C)=\sum n(A)-\sum n(A\cap B)+n(A\cap B\cap C)$.</li></ul>""",
[["Union", r"n(A\cup B)=n(A)+n(B)-n(A\cap B)"], ["De Morgan", r"(A\cup B)'=A'\cap B'"], ["Neither", r"n(A'\cap B')=n(U)-n(A\cup B)"]],
[
 ("MHT-CET 2020 · 15 Oct (E)", r"If $n(X)=700$, $n(A)=200$, $n(B)=300$ and $n(A\cap B)=100$, where $A,B\subseteq X$, then $n(A'\cap B')=$",
  r"$300$", [r"$400$", r"$600$", r"$200$"],
  [r"De Morgan: $A'\cap B'=(A\cup B)'$.",
   r"$n(A\cup B)=200+300-100=400$.",
   r"$n\big((A\cup B)'\big)=700-400$.",
   r"<b>Answer:</b> $300$."]),
 (P, r"In a class of $60$, $35$ like cricket, $25$ like football and $10$ like both. How many like neither?",
  r"$10$", [r"$0$", r"$20$", r"$15$"],
  [r"Like at least one: $35+25-10=50$.",
   r"Neither $=$ total $-$ at least one.",
   r"$60-50=10$.",
   r"<b>Answer:</b> $10$."]),
 (P, r"If $A=\{1,2,3,4\}$ and $B=\{3,4,5,6\}$, then $(A-B)\cup(B-A)$ is",
  r"$\{1,2,5,6\}$", [r"$\{3,4\}$", r"$\{1,2\}$", r"$\{1,2,3,4,5,6\}$"],
  [r"$A-B=\{1,2\}$ (in $A$ but not in $B$).",
   r"$B-A=\{5,6\}$.",
   r"Union: $\{1,2,5,6\}$ — this is the symmetric difference.",
   r"<b>Answer:</b> $\{1,2,5,6\}$."]),
], tip=r"“Neither” questions: find $n(A\cup B)$ first, then subtract from the total.")

topic(T, "relations", "Cartesian Product and Relations",
r"""<ul><li>$A\times B=\{(a,b)\mid a\in A,\ b\in B\}$ and $n(A\times B)=n(A)\cdot n(B)$.</li>
<li>A <b>relation</b> from $A$ to $B$ is any subset of $A\times B$, so there are $2^{n(A)\,n(B)}$ relations.</li>
<li>Domain = set of first elements; range = set of second elements.</li>
<li>On a set $A$, a relation is <b>reflexive</b> ($aRa$), <b>symmetric</b> ($aRb\Rightarrow bRa$), <b>transitive</b> ($aRb,\ bRc\Rightarrow aRc$); all three → <b>equivalence</b> relation.</li></ul>""",
[["Cartesian product", r"n(A\times B)=n(A)\,n(B)"], ["Number of relations", r"2^{\,n(A)\,n(B)}"]],
[
 ("MHT-CET 2024 · 15 May (M)", r"If $n(A)=4$ and $n(B)=2$, then the number of subsets of the set $A\times B$ is",
  r"$256$", [r"$64$", r"$16$", r"$8$"],
  [r"$n(A\times B)=4\times2=8$.",
   r"A set with 8 elements has $2^8$ subsets.",
   r"$2^8=256$.",
   r"<b>Answer:</b> $256$."]),
 ("MHT-CET 2020 · 16 Oct (M)", r"If $A=\{x,y,z\}$ and $B=\{1,2\}$, then the total number of relations from $A$ to $B$ is",
  r"$64$", [r"$6$", r"$32$", r"$8$"],
  [r"$n(A\times B)=3\times2=6$.",
   r"Every subset of $A\times B$ is a relation.",
   r"$2^6=64$.",
   r"<b>Answer:</b> $64$."]),
 ("MHT-CET 2020 · 19 Oct (E)", r"If $R=\{(a,b)\mid b=a-1,\ a\in\mathbb Z,\ 5<a<9\}$, then the range of $R$ is",
  r"$\{5,6,7\}$", [r"$\{6,7,8\}$", r"$\{4,5,6\}$", r"$\{5,6,7,8\}$"],
  [r"$a$ is an integer with $5<a<9$: $a=6,7,8$.",
   r"$b=a-1$: pairs $(6,5),(7,6),(8,7)$.",
   r"Range = set of second elements.",
   r"<b>Answer:</b> $\{5,6,7\}$."]),
 (P, r"The relation $R=\{(1,1),(2,2),(3,3),(1,2)\}$ on $A=\{1,2,3\}$ is",
  r"reflexive and transitive but not symmetric", [r"an equivalence relation", r"symmetric only", r"reflexive and symmetric but not transitive"],
  [r"Reflexive: $(1,1),(2,2),(3,3)$ are all present ✔.",
   r"Symmetric: $(1,2)$ is there but $(2,1)$ is not ✘.",
   r"Transitive: the only chains are like $(1,1),(1,2)\Rightarrow(1,2)$ — always present ✔.",
   r"<b>Answer:</b> reflexive and transitive, not symmetric."]),
], tip=r"Relations from $A$ to $B$: $2^{n(A)\cdot n(B)}$ — first multiply, then raise 2 to that power.")

write(T, "hsc-11-maths-2-ch5-sets-and-relations", "Sets and Relations")
