#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 4 – Determinants and Matrices. Run this file to rebuild its JSON.
Not a named MHT-CET Std XI chapter (its ideas are tested through Std XII Matrices), so cards are CET-pattern practice."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "value", "Value of a Determinant",
r"""<h4>Order 2</h4>
<p>$\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$ — “down-right minus up-right”.</p>
<h4>Order 3 (expand along the first row)</h4>
<p>$\begin{vmatrix}a_1&b_1&c_1\\a_2&b_2&c_2\\a_3&b_3&c_3\end{vmatrix}=a_1(b_2c_3-b_3c_2)-b_1(a_2c_3-a_3c_2)+c_1(a_2b_3-a_3b_2)$</p>
<p>Signs go $+\ -\ +$ along the row. Expand along the row or column with the most zeros — it saves time.</p>
<h4>Minor and cofactor</h4>
<p>Minor $M_{ij}$ = determinant left after deleting row $i$ and column $j$. Cofactor $C_{ij}=(-1)^{i+j}M_{ij}$.</p>""",
[["Order 2", r"\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc"], ["Cofactor", r"C_{ij}=(-1)^{i+j}M_{ij}"], ["Expansion", r"\Delta=a_{11}C_{11}+a_{12}C_{12}+a_{13}C_{13}"]],
[
 (P, r"The value of $\begin{vmatrix}2&-3\\5&4\end{vmatrix}$ is",
  r"$23$", [r"$-7$", r"$7$", r"$-23$"],
  [r"For order 2: $ad-bc$.",
   r"$a=2,\ b=-3,\ c=5,\ d=4$.",
   r"$2\times4-(-3)\times5=8+15$.",
   r"<b>Answer:</b> $23$."]),
 (P, r"The value of $\begin{vmatrix}1&2&3\\0&4&5\\0&0&6\end{vmatrix}$ is",
  r"$24$", [r"$11$", r"$0$", r"$6$"],
  [r"Expand along the first column — it has two zeros.",
   r"$\Delta=1\times\begin{vmatrix}4&5\\0&6\end{vmatrix}-0+0$.",
   r"$=1\times(24-0)$. (For a triangular determinant, just multiply the diagonal: $1\cdot4\cdot6$.)",
   r"<b>Answer:</b> $24$."]),
 (P, r"If $\begin{vmatrix}x&2\\8&x\end{vmatrix}=\begin{vmatrix}6&2\\8&6\end{vmatrix}$, then $x=$",
  r"$\pm6$", [r"$6$", r"$\pm4$", r"$\pm\sqrt{20}$"],
  [r"Left side: $x^2-16$. Right side: $36-16=20$.",
   r"So $x^2-16=20$.",
   r"$x^2=36$.",
   r"<b>Answer:</b> $x=\pm6$."]),
 (P, r"The cofactor of the element $4$ in $\begin{vmatrix}1&2&3\\4&5&6\\7&8&9\end{vmatrix}$ is",
  r"$6$", [r"$-6$", r"$-3$", r"$3$"],
  [r"The element 4 is in row 2, column 1. Delete that row and column.",
   r"Minor $M_{21}=\begin{vmatrix}2&3\\8&9\end{vmatrix}=18-24=-6$.",
   r"Cofactor $C_{21}=(-1)^{2+1}M_{21}=-(-6)$.",
   r"<b>Answer:</b> $6$."]),
], tip=r"Before expanding, look for the row or column with most zeros. Triangular determinant = product of the diagonal.")

topic(T, "properties", "Properties of Determinants",
r"""<ul><li>Interchanging two rows (or columns) changes the <b>sign</b>.</li>
<li>Two identical (or proportional) rows ⇒ value is <b>0</b>.</li>
<li>A common factor of a row can be taken out.</li>
<li>Adding a multiple of one row to another does <b>not</b> change the value — use $R_1\to R_1+R_2+R_3$ to create a common factor.</li>
<li>$|A^T|=|A|$; $\ |kA|=k^n|A|$ for an $n\times n$ matrix; $\ |AB|=|A||B|$.</li></ul>""",
[["Swap rows", r"R_i\leftrightarrow R_j\ \Rightarrow\ \Delta\to-\Delta"], ["Scalar multiple", r"|kA|=k^n|A|"], ["Product", r"|AB|=|A|\,|B|"], ["Transpose", r"|A^{T}|=|A|"]],
[
 (P, r"The value of $\begin{vmatrix}1&a&b+c\\1&b&c+a\\1&c&a+b\end{vmatrix}$ is",
  r"$0$", [r"$a+b+c$", r"$abc$", r"$1$"],
  [r"Apply $C_3\to C_3+C_2$: the third column becomes $a+b+c$ in every row.",
   r"Take $(a+b+c)$ out: the third column is now all 1's.",
   r"Columns 1 and 3 are now identical, so the determinant is 0.",
   r"<b>Answer:</b> $0$."]),
 (P, r"If $A$ is a $3\times3$ matrix with $|A|=4$, then $|2A|=$",
  r"$32$", [r"$8$", r"$16$", r"$64$"],
  [r"For an $n\times n$ matrix, $|kA|=k^n|A|$.",
   r"Here $n=3$, $k=2$.",
   r"$|2A|=2^3\times4=8\times4$.",
   r"<b>Answer:</b> $32$."]),
 (P, r"$\begin{vmatrix}x+1&x+2&x+3\\x+2&x+3&x+4\\x+3&x+4&x+5\end{vmatrix}=$",
  r"$0$", [r"$1$", r"$x$", r"$-2$"],
  [r"Apply $R_2\to R_2-R_1$ and $R_3\to R_3-R_1$.",
   r"$R_2$ becomes $(1,1,1)$ and $R_3$ becomes $(2,2,2)$.",
   r"$R_3=2R_2$ — two proportional rows.",
   r"<b>Answer:</b> $0$."]),
], tip=r"Columns with sums like $b+c,\ c+a,\ a+b$? Add them to another column to create $a+b+c$ — the answer is often $0$.")

topic(T, "cramer", "Cramer's Rule and Consistency",
r"""<h4>Solving 3 equations</h4>
<p>For $a_1x+b_1y+c_1z=d_1$ etc., let $D$ be the determinant of coefficients and $D_x,D_y,D_z$ the determinants with the $d$-column put in place of the $x$-, $y$-, $z$-column. Then
$x=\dfrac{D_x}{D},\ y=\dfrac{D_y}{D},\ z=\dfrac{D_z}{D}$ (when $D\ne0$).</p>
<h4>Consistency</h4>
<ul><li>$D\ne0$: unique solution.</li><li>Three lines $a_ix+b_iy+c_i=0$ are <b>concurrent</b> if $\begin{vmatrix}a_1&b_1&c_1\\a_2&b_2&c_2\\a_3&b_3&c_3\end{vmatrix}=0$.</li></ul>""",
[["Cramer's rule", r"x=\dfrac{D_x}{D},\ y=\dfrac{D_y}{D},\ z=\dfrac{D_z}{D}"], ["Concurrency", r"\begin{vmatrix}a_1&b_1&c_1\\a_2&b_2&c_2\\a_3&b_3&c_3\end{vmatrix}=0"]],
[
 (P, r"For the system $x-y+z=4,\ 2x+y-3z=0,\ x+y+z=2$, the value of $x$ is",
  r"$2$", [r"$1$", r"$-1$", r"$3$"],
  [r"Subtract the first equation from the third: $2y=-2\Rightarrow y=-1$.",
   r"Then $x+z=3$ and $2x-1-3z=0\Rightarrow2x-3z=1$.",
   r"From $x=3-z$: $6-2z-3z=1\Rightarrow z=1$, so $x=2$.",
   r"<b>Answer:</b> $x=2$ (with $y=-1,\ z=1$)."]),
 ("MHT-CET 2022 · 7 Aug (E)", r"The lines $4x+3y-1=0$, $x-y+5=0$ and $kx+5y-3=0$ are concurrent if $k=$",
  r"$6$", [r"$-6$", r"$4$", r"$5$"],
  [r"Concurrent lines: $\begin{vmatrix}4&3&-1\\1&-1&5\\k&5&-3\end{vmatrix}=0$.",
   r"Expand: $4(3-25)-3(-3-5k)+(-1)(5+k)=0$.",
   r"$-88+9+15k-5-k=0\Rightarrow14k=84$.",
   r"<b>Answer:</b> $k=6$."]),
 (P, r"If $D=0$ and $D_x\ne0$ for a system of three linear equations, the system has",
  r"no solution", [r"a unique solution", r"infinitely many solutions", r"exactly two solutions"],
  [r"Cramer's rule needs $x=\dfrac{D_x}{D}$.",
   r"With $D=0$ and $D_x\ne0$ this would mean dividing a non-zero number by 0.",
   r"No value of $x$ can satisfy it, so the equations are inconsistent.",
   r"<b>Answer:</b> no solution."]),
], tip=r"Concurrency of three lines and consistency of three equations are the same test: coefficient determinant $=0$.")

topic(T, "area", "Area of a Triangle and Collinearity",
r"""<p>Area of the triangle with vertices $(x_1,y_1),(x_2,y_2),(x_3,y_3)$ is
$\dfrac12\left|\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}\right|$.</p>
<p>The three points are <b>collinear</b> exactly when this determinant is $0$.</p>""",
[["Area", r"\Delta=\dfrac12\left|\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}\right|"], ["Collinear", r"\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}=0"]],
[
 (P, r"The area of the triangle with vertices $(2,3)$, $(-1,0)$ and $(2,-4)$ is",
  r"$\dfrac{21}{2}$ sq. units", [r"$21$ sq. units", r"$\dfrac{15}{2}$ sq. units", r"$7$ sq. units"],
  [r"$\Delta=\dfrac12\begin{vmatrix}2&3&1\\-1&0&1\\2&-4&1\end{vmatrix}$.",
   r"Expand: $2(0+4)-3(-1-2)+1(4-0)=8+9+4=21$.",
   r"Area $=\dfrac12|21|$.",
   r"<b>Answer:</b> $\dfrac{21}{2}$ sq. units."]),
 (P, r"If the points $(k,2)$, $(1,4)$ and $(3,8)$ are collinear, then $k=$",
  r"$0$", [r"$2$", r"$-1$", r"$1$"],
  [r"Collinear ⇒ $\begin{vmatrix}k&2&1\\1&4&1\\3&8&1\end{vmatrix}=0$.",
   r"Expand: $k(4-8)-2(1-3)+1(8-12)=-4k+4-4$.",
   r"So $-4k=0$.",
   r"<b>Answer:</b> $k=0$."]),
], tip=r"Area must be positive — take the absolute value. For an unknown vertex with given area, use $\pm$.")

topic(T, "matrices", "Matrices: Types and Algebra",
r"""<h4>Key words</h4>
<ul><li>Order $m\times n$: $m$ rows, $n$ columns. Square matrix: $m=n$.</li>
<li>Diagonal, scalar, identity ($I$), zero, upper/lower triangular matrices.</li>
<li>$AB$ exists only when columns of $A$ = rows of $B$. In general $AB\ne BA$.</li>
<li>Transpose $A^T$: rows become columns. $(AB)^T=B^TA^T$.</li>
<li><b>Symmetric:</b> $A^T=A$. <b>Skew-symmetric:</b> $A^T=-A$ (diagonal entries all 0).</li>
<li>Every square matrix $=\dfrac12(A+A^T)+\dfrac12(A-A^T)$ = symmetric + skew-symmetric.</li></ul>""",
[["Product order", r"(m\times n)(n\times p)=m\times p"], ["Transpose of product", r"(AB)^T=B^TA^T"], ["Symmetric / skew", r"A^T=A\quad/\quad A^T=-A"], ["Split", r"A=\dfrac12(A+A^T)+\dfrac12(A-A^T)"]],
[
 (P, r"If $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, then $A^2=$",
  r"$\begin{bmatrix}7&10\\15&22\end{bmatrix}$", [r"$\begin{bmatrix}1&4\\9&16\end{bmatrix}$", r"$\begin{bmatrix}7&15\\10&22\end{bmatrix}$", r"$\begin{bmatrix}5&10\\15&20\end{bmatrix}$"],
  [r"$A^2=A\cdot A$ — multiply row by column (not entry by entry).",
   r"Row 1: $(1\cdot1+2\cdot3,\ 1\cdot2+2\cdot4)=(7,10)$.",
   r"Row 2: $(3\cdot1+4\cdot3,\ 3\cdot2+4\cdot4)=(15,22)$.",
   r"<b>Answer:</b> $\begin{bmatrix}7&10\\15&22\end{bmatrix}$."]),
 (P, r"If $A=\begin{bmatrix}0&a&-3\\2&0&-1\\b&1&0\end{bmatrix}$ is skew-symmetric, then $a+b=$",
  r"$1$", [r"$-1$", r"$5$", r"$0$"],
  [r"Skew-symmetric means $a_{ij}=-a_{ji}$.",
   r"$a_{12}=-a_{21}\Rightarrow a=-2$.",
   r"$a_{31}=-a_{13}\Rightarrow b=-(-3)=3$.",
   r"<b>Answer:</b> $a+b=-2+3=1$."]),
 (P, r"If $A$ is of order $2\times3$ and $B$ is of order $3\times4$, then the order of $AB$ is",
  r"$2\times4$", [r"$3\times3$", r"$4\times2$", r"$AB$ is not defined"],
  [r"$AB$ exists when columns of $A$ (3) = rows of $B$ (3). ✔",
   r"The result takes the rows of $A$ and the columns of $B$.",
   r"So the order is $2\times4$.",
   r"<b>Answer:</b> $2\times4$."]),
 (P, r"If $A=\begin{bmatrix}2&3\\-1&4\end{bmatrix}$ and $A+B=\begin{bmatrix}5&0\\2&6\end{bmatrix}$, then $B=$",
  r"$\begin{bmatrix}3&-3\\3&2\end{bmatrix}$", [r"$\begin{bmatrix}3&3\\1&2\end{bmatrix}$", r"$\begin{bmatrix}7&3\\1&10\end{bmatrix}$", r"$\begin{bmatrix}-3&3\\-3&-2\end{bmatrix}$"],
  [r"$B=(A+B)-A$; subtract entry by entry.",
   r"Row 1: $(5-2,\ 0-3)=(3,-3)$.",
   r"Row 2: $(2-(-1),\ 6-4)=(3,2)$.",
   r"<b>Answer:</b> $\begin{bmatrix}3&-3\\3&2\end{bmatrix}$."]),
], tip=r"Matrix multiplication is row × column, and $AB\ne BA$ in general. Check orders first.")

write(T, "hsc-11-maths-1-ch4-determinants-and-matrices", "Determinants and Matrices")
