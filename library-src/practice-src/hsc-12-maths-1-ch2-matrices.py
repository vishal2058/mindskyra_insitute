#!/usr/bin/env python3
"""HSC Class 12 Maths Part 1 Ch 2 – Matrices (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part1.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

# ─────────────── 1. Determinant review ───────────────
topic(T, "det-review", "Determinants – Quick Review for Std XII",
r"""<p>Std XII Matrices uses determinants all the time, so keep these ready:</p>
<ul><li>$|A^T|=|A|$, $\ |AB|=|A||B|$, $\ |kA|=k^n|A|$ for an $n\times n$ matrix, $\ |A^{-1}|=\dfrac1{|A|}$.</li>
<li>A matrix is <b>singular</b> if $|A|=0$ and <b>non-singular</b> if $|A|\ne0$. Only non-singular matrices have an inverse.</li>
<li>Determinant of a triangular / diagonal matrix = product of the diagonal elements.</li></ul>""",
[["Scalar multiple", r"|kA|=k^n|A|"], ["Product", r"|AB|=|A|\,|B|"], ["Inverse", r"|A^{-1}|=\dfrac{1}{|A|}"], ["Singular", r"|A|=0"]],
[
 (P, r"If $A=\begin{bmatrix}2&\lambda&-3\\0&2&5\\1&1&3\end{bmatrix}$ is singular, then $\lambda=$",
  r"$-\dfrac{8}{5}$", [r"$\dfrac{8}{5}$", r"$\dfrac{5}{8}$", r"$-8$"],
  [r"Singular ⇒ $|A|=0$. Expand along row 1:",
   r"$2(6-5)-\lambda(0-5)+(-3)(0-2)=2+5\lambda+6$.",
   r"$5\lambda+8=0\Rightarrow\lambda=-\dfrac85$.",
   r"<b>Answer:</b> $-\dfrac85$."]),
 (P, r"If $A$ is a $3\times3$ matrix with $|A|=5$, then $|3A^{-1}|=$",
  r"$\dfrac{27}{5}$", [r"$\dfrac{3}{5}$", r"$15$", r"$\dfrac{5}{27}$"],
  [r"$|kB|=k^3|B|$ for a $3\times3$ matrix, and $|A^{-1}|=\dfrac15$.",
   r"$|3A^{-1}|=27\times\dfrac15$.",
   r"<b>Answer:</b> $\dfrac{27}{5}$."]),
], tip="|kA| = kⁿ|A| — the power is the ORDER of the matrix, a classic CET trap.")

# ─────────────── 2. Elementary transformations ───────────────
topic(T, "elementary", "Elementary Transformations & Inverse by them",
r"""<p>Three row (or column) operations: interchange $R_i\leftrightarrow R_j$; multiply $R_i\to kR_i\ (k\ne0)$; add a multiple $R_i\to R_i+kR_j$.</p>
<h4>Inverse by row transformations</h4>
<p>Write $A=IA$. Apply <b>only row</b> operations on $A$ (left) and on $I$ (right) together until the left side becomes $I$. Then $I=BA$, so $A^{-1}=B$.</p>
<p>For column operations write $A=AI$ and use only column operations.</p>""",
[["Row method", r"A=IA\ \longrightarrow\ I=A^{-1}A"], ["Column method", r"A=AI\ \longrightarrow\ I=AA^{-1}"], ["Order 2 inverse", r"\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1}=\dfrac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}"]],
[
 (P, r"If $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$ and $R_2\to R_2-3R_1$ is applied, the new matrix is",
  r"$\begin{bmatrix}1&2\\0&-2\end{bmatrix}$", [r"$\begin{bmatrix}1&2\\0&2\end{bmatrix}$", r"$\begin{bmatrix}-2&-2\\3&4\end{bmatrix}$", r"$\begin{bmatrix}1&2\\6&10\end{bmatrix}$"],
  [r"New $R_2=(3,4)-3(1,2)=(0,-2)$; $R_1$ is unchanged.",
   r"<b>Answer:</b> $\begin{bmatrix}1&2\\0&-2\end{bmatrix}$."]),
 (P, r"The inverse of $\begin{bmatrix}2&5\\1&3\end{bmatrix}$ is",
  r"$\begin{bmatrix}3&-5\\-1&2\end{bmatrix}$", [r"$\begin{bmatrix}-3&5\\1&-2\end{bmatrix}$", r"$\begin{bmatrix}3&5\\1&2\end{bmatrix}$", r"$\begin{bmatrix}2&-1\\-5&3\end{bmatrix}$"],
  [r"$|A|=6-5=1$.",
   r"Swap the diagonal, change signs of the other two: $\begin{bmatrix}3&-5\\-1&2\end{bmatrix}$, divided by $1$.",
   r"<b>Answer:</b> $\begin{bmatrix}3&-5\\-1&2\end{bmatrix}$."]),
 (P, r"While finding $A^{-1}$ by row transformations from $A=IA$, which operation is NOT allowed?",
  r"$C_1\to C_1+C_2$", [r"$R_1\leftrightarrow R_2$", r"$R_2\to 3R_2$", r"$R_3\to R_3-2R_1$"],
  ["In the row method only row operations may be used, on both sides together.",
   r"<b>Answer:</b> the column operation $C_1\to C_1+C_2$."]),
], tip="Never mix row and column operations in one inverse problem.")

# ─────────────── 3. Adjoint ───────────────
topic(T, "adjoint", "Minors, Cofactors & Adjoint",
r"""<ul><li>Cofactor $A_{ij}=(-1)^{i+j}M_{ij}$.</li>
<li>$\operatorname{adj}A$ = <b>transpose</b> of the cofactor matrix.</li>
<li>Key result: $A(\operatorname{adj}A)=(\operatorname{adj}A)A=|A|\,I$.</li>
<li>For order $n$: $|\operatorname{adj}A|=|A|^{n-1}$, $\ \operatorname{adj}(\operatorname{adj}A)=|A|^{n-2}A$, $\ \operatorname{adj}(AB)=\operatorname{adj}B\cdot\operatorname{adj}A$, $\ \operatorname{adj}(kA)=k^{n-1}\operatorname{adj}A$.</li></ul>""",
[["Key identity", r"A(\operatorname{adj}A)=|A|\,I"], ["Determinant of adjoint", r"|\operatorname{adj}A|=|A|^{\,n-1}"], ["Adjoint of adjoint", r"\operatorname{adj}(\operatorname{adj}A)=|A|^{\,n-2}A"], ["Product", r"\operatorname{adj}(AB)=\operatorname{adj}B\ \operatorname{adj}A"]],
[
 (P, r"If $A$ is a $3\times3$ matrix with $|A|=4$, then $|\operatorname{adj}A|=$",
  "16", ["4", "64", "8"],
  [r"$|\operatorname{adj}A|=|A|^{n-1}=4^{2}$.",
   "<b>Answer:</b> 16."]),
 (P, r"If $A$ is a non-singular $3\times3$ matrix with $|A|=3$, then $|\operatorname{adj}(\operatorname{adj}A)|=$",
  "81", ["27", "9", "729"],
  [r"$|\operatorname{adj}(\operatorname{adj}A)|=|A|^{(n-1)^2}=3^{4}$.",
   r"(Or: $\operatorname{adj}(\operatorname{adj}A)=|A|A=3A$, so $|3A|=27\times3=81$.)",
   "<b>Answer:</b> 81."]),
 (P, r"The adjoint of $\begin{bmatrix}1&2\\3&4\end{bmatrix}$ is",
  r"$\begin{bmatrix}4&-2\\-3&1\end{bmatrix}$", [r"$\begin{bmatrix}4&-3\\-2&1\end{bmatrix}$", r"$\begin{bmatrix}-4&2\\3&-1\end{bmatrix}$", r"$\begin{bmatrix}1&-2\\-3&4\end{bmatrix}$"],
  [r"For order 2: swap the diagonal elements and change the sign of the off-diagonal ones.",
   r"<b>Answer:</b> $\begin{bmatrix}4&-2\\-3&1\end{bmatrix}$."]),
 (P, r"If $A=\begin{bmatrix}1&0&0\\0&2&0\\0&0&3\end{bmatrix}$, then $A(\operatorname{adj}A)=$",
  r"$6I$", [r"$I$", r"$36I$", r"$A^2$"],
  [r"$A(\operatorname{adj}A)=|A|I$ and $|A|=1\cdot2\cdot3=6$.",
   r"<b>Answer:</b> $6I$."]),
], tip="adj A = transpose of cofactors. Don't forget the transpose — CET options always include the untransposed version.")

# ─────────────── 4. Inverse ───────────────
topic(T, "inverse", "Inverse of a Matrix",
r"""<ul><li>$A^{-1}=\dfrac{1}{|A|}\operatorname{adj}A$, defined only when $|A|\ne0$.</li>
<li>$(AB)^{-1}=B^{-1}A^{-1}$, $\ (A^T)^{-1}=(A^{-1})^T$, $\ (A^{-1})^{-1}=A$, $\ (kA)^{-1}=\dfrac1kA^{-1}$.</li>
<li><b>Matrix equations:</b> if $A^2+aA+bI=0$ and $b\ne0$, multiply by $A^{-1}$: $A+aI+bA^{-1}=0\Rightarrow A^{-1}=-\dfrac1b(A+aI)$.</li></ul>""",
[["Inverse", r"A^{-1}=\dfrac{1}{|A|}\operatorname{adj}A"], ["Reversal law", r"(AB)^{-1}=B^{-1}A^{-1}"], ["Transpose", r"(A^{T})^{-1}=(A^{-1})^{T}"], ["From a matrix equation", r"A^2+aA+bI=0\Rightarrow A^{-1}=-\dfrac{1}{b}(A+aI)"]],
[
 (P, r"If $A=\begin{bmatrix}2&3\\5&-2\end{bmatrix}$, then $19A^{-1}=$",
  "$A$", ["$-A$", "$2A$", r"$A^T$"],
  [r"$|A|=-4-15=-19$, $\operatorname{adj}A=\begin{bmatrix}-2&-3\\-5&2\end{bmatrix}=-A$.",
   r"$A^{-1}=\dfrac{-A}{-19}=\dfrac{A}{19}$.",
   r"<b>Answer:</b> $19A^{-1}=A$."]),
 (P, r"If $A^2-5A+7I=0$, then $A^{-1}=$",
  r"$\dfrac17(5I-A)$", [r"$\dfrac17(A-5I)$", r"$7(5I-A)$", r"$\dfrac15(7I-A)$"],
  [r"Multiply by $A^{-1}$: $A-5I+7A^{-1}=0$.",
   r"$7A^{-1}=5I-A$.",
   r"<b>Answer:</b> $\dfrac17(5I-A)$."]),
 (P, r"The inverse of $\begin{bmatrix}1&0&0\\3&3&0\\5&2&-1\end{bmatrix}$ has the element in row 3, column 1 equal to",
  "$3$", ["$-3$", r"$\dfrac13$", "$1$"],
  [r"$|A|=1\cdot3\cdot(-1)=-3$ (lower triangular).",
   r"$(A^{-1})_{31}=\dfrac{A_{13}}{|A|}$ where $A_{13}=+\begin{vmatrix}3&3\\5&2\end{vmatrix}=6-15=-9$.",
   r"$\dfrac{-9}{-3}=3$.",
   r"<b>Answer:</b> $3$."]),
 (P, r"If $A=\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}$, then $A^{-1}=$",
  r"$A^T$", [r"$A$", r"$-A$", r"$2A$"],
  [r"$|A|=\cos^2\theta+\sin^2\theta=1$.",
   r"$\operatorname{adj}A=\begin{bmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{bmatrix}=A^T$.",
   r"<b>Answer:</b> $A^{-1}=A^T$ (a rotation matrix is orthogonal)."]),
], tip="Whenever the question gives a matrix equation like A² − 5A + 7I = 0, multiply by A⁻¹ — no need to find A.")

# ─────────────── 5. Linear equations ───────────────
topic(T, "linear-equations", "Solving Linear Equations (Inversion & Reduction)",
r"""<p>Write the system as $AX=B$.</p>
<ul><li><b>Inversion method:</b> if $|A|\ne0$, $X=A^{-1}B$ — a unique solution.</li>
<li><b>Reduction method:</b> use row operations to make $A$ upper triangular, then back-substitute.</li>
<li>If $|A|=0$, the system has either no solution or infinitely many.</li></ul>""",
[["Matrix form", r"AX=B"], ["Inversion method", r"X=A^{-1}B"], ["Unique solution", r"|A|\ne0"]],
[
 (P, r"Using the inversion method, the solution of $x+y=3,\ 2x-y=0$ is",
  r"$x=1,\ y=2$", [r"$x=2,\ y=1$", r"$x=-1,\ y=4$", r"$x=1,\ y=-2$"],
  [r"$A=\begin{bmatrix}1&1\\2&-1\end{bmatrix}$, $|A|=-3$, $A^{-1}=-\dfrac13\begin{bmatrix}-1&-1\\-2&1\end{bmatrix}$.",
   r"$X=A^{-1}\begin{bmatrix}3\\0\end{bmatrix}=-\dfrac13\begin{bmatrix}-3\\-6\end{bmatrix}=\begin{bmatrix}1\\2\end{bmatrix}$.",
   r"<b>Answer:</b> $x=1,\ y=2$."]),
 (P, r"The system $x+y+z=6,\ x-y+z=2,\ 2x+y-z=1$ has the solution",
  r"$x=1,\ y=2,\ z=3$", [r"$x=2,\ y=1,\ z=3$", r"$x=3,\ y=2,\ z=1$", r"$x=1,\ y=3,\ z=2$"],
  [r"Subtract the 2nd from the 1st: $2y=4\Rightarrow y=2$.",
   r"Then $x+z=4$ and $2x-z=-1$. Adding: $3x=3\Rightarrow x=1$, so $z=3$.",
   r"<b>Answer:</b> $x=1,\ y=2,\ z=3$."]),
 (P, r"The equations $x+2y=3$ and $2x+4y=k$ have infinitely many solutions if $k=$",
  "6", ["3", "0", "any value"],
  [r"$|A|=\begin{vmatrix}1&2\\2&4\end{vmatrix}=0$, so there is no unique solution.",
   r"The second equation must be exactly twice the first: $k=2\times3$.",
   "<b>Answer:</b> 6."]),
], tip="If |A| = 0 the inversion method fails — check whether the equations are multiples (infinite) or contradict (none).")

add_bank(T, 'Matrices', {'Adjoint of a matrix': 'adjoint', 'Inverse of a matrix': 'inverse'})
order(T)
write(T, "hsc-12-maths-1-ch2-matrices", "Matrices")
