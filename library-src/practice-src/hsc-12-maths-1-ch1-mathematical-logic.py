#!/usr/bin/env python3
"""HSC Class 12 Maths Part 1 Ch 1 – Mathematical Logic (MHT-CET PYQs + CET-pattern practice).
Cards tagged with a year are MHT-CET questions; dated bank PYQs come from mhtcet-src (already SymPy/truth-table checked).
Every answer here is re-checked by truth tables in verify_maths_part1.py.  Run this file to rebuild its JSON."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

# ─────────────── 1. Statements ───────────────
topic(T, "statements", "Statements, Truth Values & Quantifiers",
r"""<p>A <b>statement</b> is a sentence that is either true (T) or false (F), but not both. Its truth value must be fixed.</p>
<ul><li><b>Not statements:</b> questions (“Where are you going?”), commands/requests (“Close the door.”), exclamations (“What a view!”), opinions (“Maths is interesting.”) and <b>open sentences</b> with a variable (“$x+3=7$”).</li>
<li>A sentence like “$x+3=7$” becomes a statement once $x$ is fixed or a quantifier is added: “there exists $x\in\mathbb N$ such that $x+3=7$” (true).</li></ul>
<h4>Quantifiers</h4>
<ul><li>$\forall$ — “for all / for every” (universal). One counter-example makes it false.</li>
<li>$\exists$ — “there exists / for some” (existential). One example makes it true.</li></ul>""",
[["Universal quantifier", r"\forall x\in A,\ P(x)"], ["Existential quantifier", r"\exists x\in A \text{ such that } P(x)"], ["Negation of ∀", r"\sim(\forall x,\ P(x))\equiv \exists x,\ \sim P(x)"], ["Negation of ∃", r"\sim(\exists x,\ P(x))\equiv \forall x,\ \sim P(x)"]],
[
 (P, "Which of the following is a statement?",
  r"$\sqrt{2}$ is a rational number.", ["Please open the window.", "How beautiful the sunset is!", r"$x^2-5x+6=0$"],
  ["A statement must have a definite truth value.",
   r"“$\sqrt2$ is a rational number” is false — but it is definitely false, so it is a statement.",
   "A request, an exclamation and an open sentence (value depends on $x$) are not statements.",
   r"<b>Answer:</b> “$\sqrt2$ is a rational number.”"]),
 (P, r"The truth value of “$\forall x\in\mathbb N,\ x^2+x$ is an even number” is",
  "T", ["F", "cannot be decided", "T only for even $x$"],
  [r"$x^2+x=x(x+1)$ is a product of two consecutive natural numbers.",
   "One of two consecutive numbers is always even, so the product is even for every $x$.",
   "<b>Answer:</b> T."]),
 (P, r"The negation of “$\exists x\in\mathbb R$ such that $x^2+1=0$” is",
  r"$\forall x\in\mathbb R,\ x^2+1\ne0$", [r"$\exists x\in\mathbb R$ such that $x^2+1\ne0$", r"$\forall x\in\mathbb R,\ x^2+1=0$", r"$\exists x\notin\mathbb R$ such that $x^2+1=0$"],
  [r"Rule: $\sim(\exists x,\ P(x))\equiv\forall x,\ \sim P(x)$.",
   r"So change $\exists$ to $\forall$ and negate $x^2+1=0$ to $x^2+1\ne0$.",
   r"<b>Answer:</b> $\forall x\in\mathbb R,\ x^2+1\ne0$ (which is true)."]),
 (P, r"If $A=\{2,3,4,5,6\}$, which of the following statements is false?",
  r"$\forall x\in A,\ x+3<9$", [r"$\exists x\in A$ such that $x+3=5$", r"$\forall x\in A,\ x+2\le8$", r"$\exists x\in A$ such that $x+4>9$"],
  [r"$\forall x\in A,\ x+3<9$: for $x=6$, $6+3=9$, not $<9$. One counter-example ⇒ false.",
   r"$x=2$ gives $2+3=5$ (true); $6+2=8\le8$ (true for all); $6+4=10>9$ (true).",
   r"<b>Answer:</b> $\forall x\in A,\ x+3<9$."]),
], tip="“∀” needs every element to work (find one counter-example to kill it); “∃” needs just one example.")

# ─────────────── 2. Connectives ───────────────
topic(T, "connectives", "Logical Connectives & Truth Tables",
r"""<table class="tt"><tr><th>Connective</th><th>Symbol</th><th>False only when / true only when</th></tr>
<tr><td>Conjunction (and)</td><td>$p\wedge q$</td><td>T only when both are T</td></tr>
<tr><td>Disjunction (or)</td><td>$p\vee q$</td><td>F only when both are F</td></tr>
<tr><td>Conditional (if…then)</td><td>$p\rightarrow q$</td><td>F only when $p$ = T, $q$ = F</td></tr>
<tr><td>Biconditional (iff)</td><td>$p\leftrightarrow q$</td><td>T when both have the same truth value</td></tr></table>
<h4>Ways of writing $p\rightarrow q$</h4>
<p>“If $p$ then $q$”, “$q$ if $p$”, “$p$ only if $q$”, “$p$ is sufficient for $q$”, “$q$ is necessary for $p$”.</p>
<h4>Converse, inverse, contrapositive of $p\rightarrow q$</h4>
<ul><li>Converse: $q\rightarrow p$ &nbsp; • &nbsp;Inverse: $\sim p\rightarrow\sim q$ &nbsp; • &nbsp;Contrapositive: $\sim q\rightarrow\sim p$</li>
<li>$p\rightarrow q\equiv\ \sim q\rightarrow\sim p$ (contrapositive), and converse $\equiv$ inverse.</li></ul>""",
[["Conditional", r"p\rightarrow q\equiv\ \sim p\vee q"], ["Biconditional", r"p\leftrightarrow q\equiv(p\rightarrow q)\wedge(q\rightarrow p)"], ["Contrapositive", r"p\rightarrow q\equiv\ \sim q\rightarrow\sim p"], ["Converse ≡ Inverse", r"q\rightarrow p\equiv\ \sim p\rightarrow\sim q"], ["Rows in a truth table", r"2^n \text{ rows for } n \text{ statements}"]],
[
 ("MHT-CET 2026 · 15 May (M)", r"If $p\rightarrow(\sim p\vee q)$ is false, then the truth values of $p$ and $q$ are respectively",
  "T, F", ["F, T", "T, T", "F, F"],
  [r"A conditional is false only when the antecedent is T and the consequent is F.",
   r"So $p$ = T and $\sim p\vee q$ = F.",
   r"With $p$ = T, $\sim p$ = F, so we need $q$ = F.",
   r"<b>Answer:</b> $p$ = T, $q$ = F."]),
 ("MHT-CET 2026 · 14 May (E)", "The negation of the converse of “I can travel by train if I get my ticket reserved” is",
  "I can travel by train and I get my ticket not reserved.",
  ["I get my ticket reserved and I cannot travel by train.", "I get my ticket not reserved and I can travel by train only if reserved.", "I cannot travel by train and I get my ticket reserved."],
  [r"“$q$ if $p$” means $p\rightarrow q$. Here $p$: I get my ticket reserved, $q$: I can travel by train.",
   r"Converse: $q\rightarrow p$ (if I can travel by train, then I get my ticket reserved).",
   r"$\sim(q\rightarrow p)\equiv q\wedge\sim p$.",
   r"<b>Answer:</b> I can travel by train and I get my ticket not reserved."]),
 ("MHT-CET 2026 · 12 May (E)", r"The inverse of the statement $(p\vee q)\rightarrow r$ is",
  r"$(\sim p\wedge\sim q)\rightarrow\sim r$", [r"$\sim r\rightarrow(\sim p\wedge\sim q)$", r"$r\rightarrow(p\vee q)$", r"$(\sim p\vee\sim q)\rightarrow\sim r$"],
  [r"Inverse of $a\rightarrow b$ is $\sim a\rightarrow\sim b$.",
   r"Here $a=p\vee q$, so $\sim a=\sim p\wedge\sim q$ (De Morgan).",
   r"<b>Answer:</b> $(\sim p\wedge\sim q)\rightarrow\sim r$."]),
 ("MHT-CET 2026 · 19 May (M)", r"The negation of the inverse of $\sim p\rightarrow q$ is equivalent to",
  r"$p\wedge q$", [r"$\sim p\wedge\sim q$", r"$p\vee q$", r"$\sim p\vee q$"],
  [r"Inverse of $a\rightarrow b$ is $\sim a\rightarrow\sim b$. For $\sim p\rightarrow q$ the inverse is $p\rightarrow\sim q$.",
   r"Negation of a conditional: $\sim(a\rightarrow b)\equiv a\wedge\sim b$.",
   r"$\sim(p\rightarrow\sim q)\equiv p\wedge q$.",
   r"<b>Answer:</b> $p\wedge q$."]),
 (P, r"If $p$: 2 is a prime number (T) and $q$: 4 is odd (F), then the truth value of $(p\rightarrow q)\leftrightarrow(\sim q\rightarrow\sim p)$ is",
  "T", ["F", "same as $p$", r"same as $p\wedge q$"],
  [r"$p\rightarrow q$ = T → F = F.",
   r"$\sim q\rightarrow\sim p$ = T → F = F (it is the contrapositive, so it always has the same value).",
   r"F $\leftrightarrow$ F = T.",
   "<b>Answer:</b> T."]),
 (P, r"The contrapositive of “If a triangle is equilateral, then it is isosceles” is",
  "If a triangle is not isosceles, then it is not equilateral.",
  ["If a triangle is isosceles, then it is equilateral.", "If a triangle is not equilateral, then it is not isosceles.", "A triangle is equilateral and not isosceles."],
  [r"Contrapositive of $p\rightarrow q$ is $\sim q\rightarrow\sim p$.",
   r"$\sim q$: not isosceles, $\sim p$: not equilateral.",
   "<b>Answer:</b> If a triangle is not isosceles, then it is not equilateral."]),
 (P, r"If $p\wedge q$ is F and $p\rightarrow q$ is F, then the truth values of $p$ and $q$ are",
  "T, F", ["F, T", "F, F", "T, T"],
  [r"$p\rightarrow q$ is F only when $p$ = T, $q$ = F.",
   r"Check: $p\wedge q$ = T $\wedge$ F = F ✓.",
   "<b>Answer:</b> $p$ = T, $q$ = F."]),
], tip="Remember the single “odd” row of each connective: ∧ is T only at TT, ∨ is F only at FF, → is F only at TF.")

# ─────────────── 3. Tautology ───────────────
topic(T, "tautology", "Tautology, Contradiction & Contingency",
r"""<ul><li><b>Tautology</b>: last column of the truth table is all T (e.g. $p\vee\sim p$).</li>
<li><b>Contradiction</b>: last column all F (e.g. $p\wedge\sim p$).</li>
<li><b>Contingency</b>: a mix of T and F.</li></ul>
<p><b>Shortcut for $\rightarrow$ patterns:</b> try to make the pattern false (antecedent T, consequent F). If that is impossible, it is a tautology.</p>
<p>The negation of a tautology is a contradiction and vice versa.</p>""",
[["Tautology", r"p\vee\sim p\equiv T"], ["Contradiction", r"p\wedge\sim p\equiv F"], ["Identity laws", r"p\wedge T\equiv p,\quad p\vee F\equiv p"], ["Domination", r"p\vee T\equiv T,\quad p\wedge F\equiv F"]],
[
 ("MHT-CET 2026 · 19 May (M)", r"The statement pattern $p\rightarrow(q\rightarrow p)$ is equivalent to",
  r"$\sim p\rightarrow(p\rightarrow q)$", [r"$p\rightarrow(p\wedge q)$", r"$p\wedge q$", r"$q\rightarrow(p\wedge q)$"],
  [r"$p\rightarrow(q\rightarrow p)\equiv\ \sim p\vee(\sim q\vee p)\equiv(\sim p\vee p)\vee\sim q\equiv T$ — a tautology.",
   r"$\sim p\rightarrow(p\rightarrow q)\equiv p\vee(\sim p\vee q)\equiv(p\vee\sim p)\vee q\equiv T$ — also a tautology.",
   r"The other three can be false (e.g. $p$ = T, $q$ = F makes $p\rightarrow(p\wedge q)$ false).",
   r"<b>Answer:</b> $\sim p\rightarrow(p\rightarrow q)$."]),
 (P, r"Which of the following is a tautology?",
  r"$(p\wedge q)\rightarrow p$", [r"$p\rightarrow(p\wedge q)$", r"$(p\vee q)\rightarrow p$", r"$p\wedge\sim(p\vee q)$"],
  [r"$(p\wedge q)\rightarrow p$ can be false only if $p\wedge q$ = T and $p$ = F — impossible.",
   r"$p\rightarrow(p\wedge q)$ is false at $p$ = T, $q$ = F; $(p\vee q)\rightarrow p$ is false at $p$ = F, $q$ = T; the last is always F.",
   r"<b>Answer:</b> $(p\wedge q)\rightarrow p$."]),
 (P, r"The statement pattern $(p\wedge\sim q)\wedge(\sim p\vee q)$ is a",
  "contradiction", ["tautology", "contingency", "equivalent to $p$"],
  [r"$\sim p\vee q\equiv\sim(p\wedge\sim q)$.",
   r"So the pattern is $X\wedge\sim X$ with $X=p\wedge\sim q$.",
   "<b>Answer:</b> a contradiction."]),
 (P, r"The statement $(p\rightarrow q)\leftrightarrow(\sim q\rightarrow\sim p)$ is a",
  "tautology", ["contradiction", "contingency", r"equivalent to $p\wedge q$"],
  [r"A conditional and its contrapositive are always equivalent, so both sides always have the same truth value.",
   r"A biconditional of two equal truth values is always T.",
   "<b>Answer:</b> tautology."]),
], tip="To test “is it a tautology?”, hunt for one row that makes it false. Can’t find one? It’s a tautology.")

# ─────────────── 4. Equivalence / algebra ───────────────
topic(T, "equivalence", "Logical Equivalence & Algebra of Statements",
r"""<p>Two patterns are <b>logically equivalent</b> ($\equiv$) when they have identical truth tables. Simplify with these laws:</p>
<ul><li>Idempotent: $p\wedge p\equiv p$, $p\vee p\equiv p$</li>
<li>Commutative, associative and distributive: $p\wedge(q\vee r)\equiv(p\wedge q)\vee(p\wedge r)$, $p\vee(q\wedge r)\equiv(p\vee q)\wedge(p\vee r)$</li>
<li>Absorption: $p\vee(p\wedge q)\equiv p$, $p\wedge(p\vee q)\equiv p$</li>
<li>Complement: $p\vee\sim p\equiv T$, $p\wedge\sim p\equiv F$, $\sim(\sim p)\equiv p$</li>
<li>Conditional: $p\rightarrow q\equiv\ \sim p\vee q$; Biconditional: $p\leftrightarrow q\equiv(\sim p\vee q)\wedge(\sim q\vee p)$</li></ul>
<h4>Duality</h4>
<p>The <b>dual</b> is obtained by swapping $\wedge\leftrightarrow\vee$ and $T\leftrightarrow F$ (first rewrite any $\rightarrow$, $\leftrightarrow$ using $\wedge,\vee,\sim$). The dual of a tautology is a contradiction.</p>""",
[["Distributive", r"p\wedge(q\vee r)\equiv(p\wedge q)\vee(p\wedge r)"], ["Absorption", r"p\vee(p\wedge q)\equiv p"], ["Conditional", r"p\rightarrow q\equiv\ \sim p\vee q"], ["Dual", r"\wedge\leftrightarrow\vee,\quad T\leftrightarrow F"]],
[
 (P, r"The dual of $p\wedge(q\vee\sim r)$ is",
  r"$p\vee(q\wedge\sim r)$", [r"$\sim p\vee(\sim q\wedge r)$", r"$p\wedge(q\wedge\sim r)$", r"$\sim p\wedge(\sim q\vee r)$"],
  [r"Swap $\wedge$ and $\vee$; do <b>not</b> change $\sim$.",
   r"<b>Answer:</b> $p\vee(q\wedge\sim r)$."]),
 (P, r"$(p\wedge q)\vee(p\wedge\sim q)$ is equivalent to",
  "$p$", ["$q$", r"$\sim p$", r"$p\wedge q$"],
  [r"Take $p$ common: $p\wedge(q\vee\sim q)$.",
   r"$q\vee\sim q\equiv T$, and $p\wedge T\equiv p$.",
   "<b>Answer:</b> $p$."]),
 (P, r"$\sim(p\rightarrow q)\vee(\sim p\wedge q)$ is equivalent to",
  r"$\sim(p\leftrightarrow q)$", [r"$p\leftrightarrow q$", r"$p\vee q$", r"$\sim p\wedge\sim q$"],
  [r"$\sim(p\rightarrow q)\equiv p\wedge\sim q$.",
   r"So the pattern is $(p\wedge\sim q)\vee(\sim p\wedge q)$ — true exactly when $p$ and $q$ differ.",
   r"<b>Answer:</b> $\sim(p\leftrightarrow q)$."]),
 (P, r"The statement $q\rightarrow(p\vee q)$ is equivalent to",
  "T (tautology)", ["$p$", r"$\sim q$", "F (contradiction)"],
  [r"$q\rightarrow(p\vee q)\equiv\ \sim q\vee p\vee q\equiv(q\vee\sim q)\vee p\equiv T$.",
   "<b>Answer:</b> a tautology."]),
], tip="Rewrite every → as ∼p ∨ q first; then the laws (distributive, absorption, De Morgan) do the rest.")

# ─────────────── 5. Negation ───────────────
topic(T, "negation", "Negation of Compound Statements",
r"""<ul><li>De Morgan: $\sim(p\wedge q)\equiv\ \sim p\vee\sim q$ and $\sim(p\vee q)\equiv\ \sim p\wedge\sim q$</li>
<li>$\sim(p\rightarrow q)\equiv p\wedge\sim q$ — “the condition holds but the result doesn’t”.</li>
<li>$\sim(p\leftrightarrow q)\equiv(p\wedge\sim q)\vee(q\wedge\sim p)$</li>
<li>Quantifiers: $\forall\leftrightarrow\exists$ and negate the inside.</li></ul>""",
[["De Morgan (and)", r"\sim(p\wedge q)\equiv\ \sim p\vee\sim q"], ["De Morgan (or)", r"\sim(p\vee q)\equiv\ \sim p\wedge\sim q"], ["Negation of →", r"\sim(p\rightarrow q)\equiv p\wedge\sim q"], ["Negation of ↔", r"\sim(p\leftrightarrow q)\equiv(p\wedge\sim q)\vee(q\wedge\sim p)"]],
[
 (P, "The negation of “If it rains, then the match is cancelled” is",
  "It rains and the match is not cancelled.", ["It does not rain and the match is cancelled.", "If it does not rain, the match is not cancelled.", "It does not rain or the match is cancelled."],
  [r"$\sim(p\rightarrow q)\equiv p\wedge\sim q$.",
   "<b>Answer:</b> It rains and the match is not cancelled."]),
 (P, r"The negation of $p\wedge(q\rightarrow r)$ is",
  r"$\sim p\vee(q\wedge\sim r)$", [r"$\sim p\wedge(q\wedge\sim r)$", r"$p\vee(\sim q\vee r)$", r"$\sim p\vee(\sim q\vee r)$"],
  [r"De Morgan: $\sim[p\wedge X]\equiv\ \sim p\vee\sim X$ with $X=q\rightarrow r$.",
   r"$\sim(q\rightarrow r)\equiv q\wedge\sim r$.",
   r"<b>Answer:</b> $\sim p\vee(q\wedge\sim r)$."]),
 (P, "The negation of “Every natural number is greater than zero” is",
  "There exists a natural number which is not greater than zero.", ["No natural number is greater than zero.", "Every natural number is less than zero.", "There exists a natural number which is greater than zero."],
  [r"$\sim(\forall x,\ P(x))\equiv\exists x,\ \sim P(x)$.",
   "<b>Answer:</b> There exists a natural number which is not greater than zero."]),
], tip="Negating “if p then q” never gives another “if…then”: the answer is always “p and not q”.")

# ─────────────── 6. Switching circuits ───────────────
topic(T, "switching", "Application to Switching Circuits",
r"""<ul><li>A closed switch = T (1), an open switch = F (0). Current flows ⇔ the statement is T.</li>
<li>Switches in <b>series</b> ⇔ $\wedge$ (both must be closed). Switches in <b>parallel</b> ⇔ $\vee$ (at least one closed).</li>
<li>$S'$ (or $\sim S$) is a switch that is always in the opposite state of $S$.</li>
<li>To simplify a circuit: write its statement, simplify with the laws, then redraw.</li></ul>""",
[["Series", r"p\wedge q"], ["Parallel", r"p\vee q"], ["Complementary switches in parallel", r"p\vee\sim p\equiv T \text{ (always on)}"], ["Complementary switches in series", r"p\wedge\sim p\equiv F \text{ (always off)}"]],
[
 (P, r"The circuit for $(p\wedge q)\vee(p\wedge\sim q)$ is equivalent to a circuit with",
  "only the switch $S_1$ ($p$)", ["only the switch $S_2$ ($q$)", "$S_1$ and $S_2$ in series", "$S_1$ and $S_2$ in parallel"],
  [r"$(p\wedge q)\vee(p\wedge\sim q)\equiv p\wedge(q\vee\sim q)\equiv p$.",
   "So the lamp depends only on $S_1$.",
   "<b>Answer:</b> a single switch $S_1$."]),
 (P, r"Switches $S_1$ and $S_2$ are in series, and that combination is in parallel with $S_1'$. The symbolic form is",
  r"$(p\wedge q)\vee\sim p$", [r"$(p\vee q)\wedge\sim p$", r"$p\wedge(q\vee\sim p)$", r"$(p\wedge\sim q)\vee p$"],
  [r"Series ⇒ $\wedge$: $p\wedge q$. Parallel with $S_1'$ ⇒ $\vee\ \sim p$.",
   r"(It simplifies to $\sim p\vee q$.)",
   r"<b>Answer:</b> $(p\wedge q)\vee\sim p$."]),
 (P, r"The minimum number of switches needed for the circuit $(p\vee q)\wedge(p\vee\sim q)$ is",
  "1", ["2", "3", "4"],
  [r"$(p\vee q)\wedge(p\vee\sim q)\equiv p\vee(q\wedge\sim q)\equiv p\vee F\equiv p$.",
   "Only switch $S_1$ is needed.",
   "<b>Answer:</b> 1."]),
], tip="Series = AND, parallel = OR. Always simplify the logic first — the CET options usually show the simplest circuit.")

n = add_bank(T, 'Mathematical Logic', {'Tautology and contradiction': 'tautology', 'Negation': 'negation', 'Logical equivalence': 'equivalence',
                                     'Algebra of statements': 'equivalence', 'Truth values': 'connectives'})
order(T)
write(T, "hsc-12-maths-1-ch1-mathematical-logic", "Mathematical Logic")
