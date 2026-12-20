#!/usr/bin/env python3
"""HSC Class 12 Maths Part 1 Ch 7 – Linear Programming (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part1.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

# ─────────────── 1. Formulation ───────────────
topic(T, "formulation", "LPP – Terms & Formulation",
r"""<ul><li><b>Decision variables</b> $x,y$ — the quantities to be decided (always $x\ge0,\ y\ge0$).</li>
<li><b>Objective function</b> $Z=ax+by$ — to be maximised (profit) or minimised (cost).</li>
<li><b>Constraints</b> — linear inequalities from the limits on resources.</li>
<li><b>Feasible region</b> — the common region of all constraints. Every point in it is a <b>feasible solution</b>; the best one is the <b>optimal solution</b>.</li></ul>
<p>Word problems: make a small table (items × resources), then write one constraint per resource.</p>""",
[["Objective", r"Z=ax+by"], ["Non-negativity", r"x\ge0,\ y\ge0"]],
[
 (P, "A firm makes chairs ($x$) and tables ($y$). A chair needs 2 h of carpentry and a table 3 h; at most 60 h are available. The carpentry constraint is",
  r"$2x+3y\le60$", [r"$3x+2y\le60$", r"$2x+3y\ge60$", r"$x+y\le60$"],
  [r"Hours used $=2x+3y$; it cannot exceed 60.",
   r"<b>Answer:</b> $2x+3y\le60$."]),
 (P, "A diet must contain at least 8 units of vitamin A. Food P has 2 units/kg and food Q has 1 unit/kg. With $x$ kg of P and $y$ kg of Q, the constraint is",
  r"$2x+y\ge8$", [r"$2x+y\le8$", r"$x+2y\ge8$", r"$x+y\ge8$"],
  [r"Vitamin A obtained $=2x+y$, and it must be <b>at least</b> 8.",
   r"<b>Answer:</b> $2x+y\ge8$."]),
], tip="‘At most / not more than / available’ ⇒ ≤ ; ‘at least / minimum requirement’ ⇒ ≥.")

# ─────────────── 2. Feasible region ───────────────
topic(T, "feasible-region", "Graphical Solution of Inequations & Feasible Region",
r"""<ul><li>Draw each boundary line, then test the origin $(0,0)$: if it satisfies the inequality, shade the origin side.</li>
<li>For $\ge$ constraints (like $x+y\ge4$) the region is on the <b>non-origin side</b> and is often <b>unbounded</b>.</li>
<li>A <b>bounded</b> region can be enclosed in a circle; then both max and min exist at corners.</li>
<li>If no point satisfies all constraints, the LPP is <b>infeasible</b>.</li></ul>""",
[["Origin test", r"(0,0)\text{ satisfies } ax+by\le c \text{ if } c\ge0"]],
[
 (P, r"The feasible region of $x+y\le4,\ x\ge0,\ y\ge0$ is",
  "a bounded triangle with vertices $(0,0)$, $(4,0)$, $(0,4)$", ["unbounded", "a single point", "empty"],
  [r"The line $x+y=4$ cuts the axes at $(4,0)$ and $(0,4)$; the origin satisfies $x+y\le4$.",
   r"With $x,y\ge0$ we get the triangle in the first quadrant.",
   r"<b>Answer:</b> the bounded triangle $(0,0),(4,0),(0,4)$."]),
 (P, r"The constraints $x+y\le2$, $x+y\ge5$, $x,y\ge0$ give",
  "no feasible region (infeasible)", ["an unbounded region", "a bounded region", "only the origin"],
  [r"$x+y$ cannot be at most 2 and at least 5 at the same time.",
   "<b>Answer:</b> no feasible region."]),
 (P, r"Which point lies in the feasible region of $2x+y\le10$, $x+3y\le15$, $x,y\ge0$?",
  r"$(3,3)$", [r"$(5,2)$", r"$(0,6)$", r"$(4,4)$"],
  [r"$(3,3)$: $9\le10$ ✓, $12\le15$ ✓.",
   r"$(5,2)$: $12>10$ ✗; $(0,6)$: $18>15$ ✗; $(4,4)$: $12>10$ ✗.",
   r"<b>Answer:</b> $(3,3)$."]),
], tip="Origin test decides the side to shade. ≥ constraints push the region away from the origin.")

# ─────────────── 3. Corner point method ───────────────
topic(T, "corner-point", "Corner-Point Method – Maximum & Minimum",
r"""<p><b>Fundamental theorem:</b> if an optimal value exists, it occurs at a corner (vertex) of the feasible region.</p>
<ol><li>Draw the feasible region.</li><li>Find every corner point (solve pairs of boundary lines).</li><li>Evaluate $Z$ at each corner and pick the largest/smallest.</li></ol>
<p>For an <b>unbounded</b> region, a minimum (for $\ge$ constraints) usually exists but a maximum may not.</p>""",
[["Fundamental theorem", r"Z_{\max},\ Z_{\min}\ \text{occur at corner points}"]],
[
 ("MHT-CET 2026 · 14 May (M)", r"The minimum value of $z=5x+8y$ subject to $0\le x\le4$, $0\le y\le2$ and $x+y\ge5$ is",
  "28", ["31", "36", "25"],
  [r"Corners of the region: $(4,1)$, $(4,2)$ and $(3,2)$ (where $x+y=5$ meets $x=4$ and $y=2$).",
   r"$z(4,1)=20+8=28$, $z(4,2)=36$, $z(3,2)=15+16=31$.",
   "<b>Answer:</b> 28."]),
 ("MHT-CET 2026 · 18 Apr (E)", r"The maximum value of $z=4x+y$ subject to $x+y\le5$, $2x+y\le7$, $3x+2y\le11$, $x\ge0$, $y\ge0$ is",
  "14", ["13", "8", "20"],
  [r"Corners: $(0,0)$, $\left(\dfrac72,0\right)$, $(3,1)$ [from $2x+y=7$, $3x+2y=11$], $(1,4)$ [from $3x+2y=11$, $x+y=5$], $(0,5)$.",
   r"$z$: $0,\ 14,\ 13,\ 8,\ 5$.",
   "<b>Answer:</b> 14 (at $x=\\tfrac72,\\ y=0$)."]),
 ("MHT-CET 2026 · 15 Apr (M)", r"The minimum value of $Z=3x+y$ subject to $2x+3y\le6$, $x+y\ge1$, $x\ge0$, $y\ge0$ is",
  "1", ["3", "2", "0"],
  [r"Corners: $(1,0)$, $(3,0)$, $(0,2)$, $(0,1)$.",
   r"$Z$: $3,\ 9,\ 2,\ 1$.",
   "<b>Answer:</b> 1 (at $(0,1)$)."]),
 ("MHT-CET 2023 · 12 May (E)", r"The maximum value of $z=7x+8y$ subject to $x+y\le20$, $y\ge5$, $x\le10$, $x\ge0$, $y\ge0$ is",
  "160", ["150", "110", "180"],
  [r"Corners: $(0,5)$, $(10,5)$, $(10,10)$, $(0,20)$.",
   r"$z$: $40,\ 110,\ 150,\ 160$.",
   "<b>Answer:</b> 160 (at $(0,20)$)."]),
 ("MHT-CET 2023 · 11 May (E)", r"The maximum value of $z=3x+5y$ subject to $3x+2y\le18$, $x\le4$, $y\le6$, $x\ge0$, $y\ge0$ is",
  "36", ["27", "42", "30"],
  [r"Corners: $(0,0)$, $(4,0)$, $(4,3)$, $(2,6)$, $(0,6)$.",
   r"$z$: $0,\ 12,\ 27,\ 36,\ 30$.",
   "<b>Answer:</b> 36 (at $(2,6)$)."]),
 (P, r"The maximum value of $Z=3x+2y$ subject to $x+y\le4$, $x\le3$, $x,y\ge0$ is",
  "11", ["12", "8", "9"],
  [r"Corners: $(0,0)$, $(3,0)$, $(3,1)$, $(0,4)$.",
   r"$Z$: $0,\ 9,\ 11,\ 8$.",
   "<b>Answer:</b> 11."]),
], tip="Don’t miss a corner: list the intersections of every pair of boundary lines that lie in the region, then compare Z.")

# ─────────────── 4. Special cases ───────────────
topic(T, "special-cases", "Special Cases – Multiple Optima, Unbounded & Infeasible",
r"""<ul><li><b>Multiple (infinite) optimal solutions:</b> two adjacent corners give the same best value — every point on the edge joining them is optimal. Happens when $Z$ is parallel to a boundary line.</li>
<li><b>Unbounded solution:</b> the region is unbounded in the direction that improves $Z$ — no maximum.</li>
<li><b>Infeasible:</b> no common region.</li></ul>""",
[["Multiple optima", r"Z \parallel \text{a binding constraint}"]],
[
 (P, r"For $\max Z=x+2y$ subject to $x+2y\le8$, $x\le4$, $x,y\ge0$, the LPP has",
  "infinitely many optimal solutions", ["a unique optimal solution", "an unbounded solution", "no feasible solution"],
  [r"Corners: $(0,0)$, $(4,0)$, $(4,2)$, $(0,4)$ with $Z=0,\ 4,\ 8,\ 8$.",
   r"Two adjacent corners give $Z=8$ — every point on the segment joining $(4,2)$ and $(0,4)$ is optimal.",
   "<b>Answer:</b> infinitely many optimal solutions."]),
 (P, r"For $\max Z=x+y$ subject to $x-y\ge1$, $x,y\ge0$, the LPP has",
  "an unbounded solution", ["a unique optimal solution", "infinitely many optimal solutions", "no feasible solution"],
  [r"The region $x\ge y+1$ extends without limit (e.g. $x$ can grow as large as we like with $y=0$).",
   r"So $Z$ has no maximum.",
   "<b>Answer:</b> unbounded."]),
], tip="Same Z at two neighbouring corners ⇒ infinitely many solutions. Region open in the improving direction ⇒ unbounded.")

add_bank(T, 'Linear Programming', {'Feasible region': 'feasible-region', 'Maximum value': 'corner-point', 'Minimum value': 'corner-point'})
# the same minimisation (z = 4x + 6y, x + 2y ≥ 80, 3x + y ≥ 75) was asked again in 2026 — show both sessions on one card
for t in T:
    t["qs"] = [((("MHT-CET 2026 · 19 May (M) | " + q[0]) if "x+2y\\ge80" in q[1] else q[0]),) + tuple(q[1:]) for q in t["qs"]]
order(T)
write(T, "hsc-12-maths-1-ch7-linear-programming", "Linear Programming")
