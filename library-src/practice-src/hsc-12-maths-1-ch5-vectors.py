#!/usr/bin/env python3
"""HSC Class 12 Maths Part 1 Ch 5 – Vectors (MHT-CET PYQs + CET-pattern practice).
Dated bank PYQs come from mhtcet-src (SymPy-checked); every other answer is re-checked in verify_maths_part1.py."""
from _common import topic, write
from _pyqbank import add_bank, order
T = []
P = "Practice (CET pattern)"

# ─────────────── 1. Basics & section formula ───────────────
topic(T, "section-formula", "Position Vectors, Collinearity & Section Formula",
r"""<ul><li>$\overline{AB}=\bar b-\bar a$ (position vector of head − tail). $|x\hat i+y\hat j+z\hat k|=\sqrt{x^2+y^2+z^2}$; unit vector $\hat a=\dfrac{\bar a}{|\bar a|}$.</li>
<li><b>Section formula</b> (ratio $m:n$): internal $\bar r=\dfrac{m\bar b+n\bar a}{m+n}$, external $\bar r=\dfrac{m\bar b-n\bar a}{m-n}$. Midpoint $\dfrac{\bar a+\bar b}{2}$.</li>
<li>Centroid of a triangle $\dfrac{\bar a+\bar b+\bar c}{3}$; incentre $\dfrac{a\bar a+b\bar b+c\bar c}{a+b+c}$ ($a,b,c$ = side lengths).</li>
<li>$A,B,C$ are <b>collinear</b> ⇔ $\overline{AB}=\lambda\,\overline{AC}$.</li></ul>""",
[["Vector AB", r"\overline{AB}=\bar b-\bar a"], ["Internal division", r"\bar r=\dfrac{m\bar b+n\bar a}{m+n}"], ["External division", r"\bar r=\dfrac{m\bar b-n\bar a}{m-n}"], ["Centroid", r"\bar g=\dfrac{\bar a+\bar b+\bar c}{3}"], ["Incentre", r"\bar I=\dfrac{a\bar a+b\bar b+c\bar c}{a+b+c}"]],
[
 (P, r"The point dividing the join of $A(2,-1,3)$ and $B(4,3,1)$ internally in the ratio $3:1$ is",
  r"$\left(\dfrac72,\ 2,\ \dfrac32\right)$", [r"$\left(3,\ 1,\ 2\right)$", r"$\left(\dfrac52,\ 0,\ \dfrac52\right)$", r"$\left(\dfrac72,\ 2,\ \dfrac52\right)$"],
  [r"$\bar r=\dfrac{3\bar b+1\cdot\bar a}{4}=\dfrac{(12,9,3)+(2,-1,3)}{4}=\dfrac{(14,8,6)}{4}$.",
   r"<b>Answer:</b> $\left(\dfrac72,\ 2,\ \dfrac32\right)$."]),
 (P, r"If the points $A(1,2,3)$, $B(3,4,7)$ and $C(k,8,15)$ are collinear, then $k=$",
  "7", ["5", "9", "−7"],
  [r"$\overline{AB}=(2,2,4)$ and $\overline{AC}=(k-1,6,12)=3\,\overline{AB}$ from the $y$ and $z$ parts.",
   r"So $k-1=6$.",
   "<b>Answer:</b> 7."]),
 (P, r"The unit vector in the direction of $\bar a=2\hat i-\hat j+2\hat k$ is",
  r"$\dfrac13(2\hat i-\hat j+2\hat k)$", [r"$\dfrac19(2\hat i-\hat j+2\hat k)$", r"$\dfrac15(2\hat i-\hat j+2\hat k)$", r"$3(2\hat i-\hat j+2\hat k)$"],
  [r"$|\bar a|=\sqrt{4+1+4}=3$.",
   r"<b>Answer:</b> $\dfrac13(2\hat i-\hat j+2\hat k)$."]),
], tip="Section formula: the ratio’s FIRST number multiplies the SECOND point (m·b̄ + n·ā).")

# ─────────────── 2. Direction cosines ───────────────
topic(T, "direction-cosines", "Direction Cosines & Direction Ratios",
r"""<ul><li>If a line makes angles $\alpha,\beta,\gamma$ with the axes, $l=\cos\alpha,\ m=\cos\beta,\ n=\cos\gamma$ are its <b>direction cosines</b> and $l^2+m^2+n^2=1$.</li>
<li>Any numbers $a,b,c$ proportional to $l,m,n$ are <b>direction ratios</b>; $l=\dfrac{a}{\sqrt{a^2+b^2+c^2}}$ etc.</li>
<li>Equivalently $\sin^2\alpha+\sin^2\beta+\sin^2\gamma=2$ and $\cos2\alpha+\cos2\beta+\cos2\gamma=-1$.</li></ul>""",
[["Basic identity", r"l^2+m^2+n^2=1"], ["From d.r.s", r"l=\dfrac{a}{\sqrt{a^2+b^2+c^2}}"], ["Sines", r"\sin^2\alpha+\sin^2\beta+\sin^2\gamma=2"]],
[
 (P, r"A line makes angles $60^\circ$ and $45^\circ$ with the X- and Y-axes. The angle it makes with the Z-axis (acute) is",
  r"$60^\circ$", [r"$45^\circ$", r"$30^\circ$", r"$90^\circ$"],
  [r"$\cos^260^\circ+\cos^245^\circ+\cos^2\gamma=1\Rightarrow\dfrac14+\dfrac12+\cos^2\gamma=1$.",
   r"$\cos^2\gamma=\dfrac14\Rightarrow\cos\gamma=\dfrac12$.",
   r"<b>Answer:</b> $60^\circ$."]),
 (P, r"The direction cosines of the line joining $(1,2,-3)$ and $(-1,-2,1)$ are",
  r"$-\dfrac13,\ -\dfrac23,\ \dfrac23$", [r"$\dfrac13,\ \dfrac23,\ \dfrac23$", r"$-2,\ -4,\ 4$", r"$-\dfrac16,\ -\dfrac13,\ \dfrac13$"],
  [r"Direction ratios: $(-2,-4,4)$, magnitude $\sqrt{4+16+16}=6$.",
   r"<b>Answer:</b> $-\dfrac13,\ -\dfrac23,\ \dfrac23$."]),
 (P, r"If a line has direction cosines $\dfrac1{\sqrt3},\ \dfrac1{\sqrt3},\ n$, then $n=$",
  r"$\pm\dfrac{1}{\sqrt3}$", [r"$\dfrac13$", r"$\pm\dfrac{2}{\sqrt3}$", r"$1$"],
  [r"$\dfrac13+\dfrac13+n^2=1\Rightarrow n^2=\dfrac13$.",
   r"<b>Answer:</b> $n=\pm\dfrac{1}{\sqrt3}$."]),
], tip="l² + m² + n² = 1 is the whole topic. Direction ratios → divide by their magnitude to get cosines.")

# ─────────────── 3. Scalar product ───────────────
topic(T, "scalar-product", "Scalar (Dot) Product & Projection",
r"""<ul><li>$\bar a\cdot\bar b=|\bar a||\bar b|\cos\theta=a_1b_1+a_2b_2+a_3b_3$.</li>
<li>$\bar a\perp\bar b$ ⇔ $\bar a\cdot\bar b=0$; $\ \bar a\cdot\bar a=|\bar a|^2$.</li>
<li><b>Projection</b> of $\bar a$ on $\bar b$ $=\dfrac{\bar a\cdot\bar b}{|\bar b|}$.</li>
<li>$|\bar a\pm\bar b|^2=|\bar a|^2+|\bar b|^2\pm2\,\bar a\cdot\bar b$. Work done $=\bar F\cdot\bar d$.</li></ul>""",
[["Dot product", r"\bar a\cdot\bar b=|\bar a||\bar b|\cos\theta"], ["Angle", r"\cos\theta=\dfrac{\bar a\cdot\bar b}{|\bar a||\bar b|}"], ["Projection of ā on b̄", r"\dfrac{\bar a\cdot\bar b}{|\bar b|}"], ["Perpendicular", r"\bar a\cdot\bar b=0"]],
[
 (P, r"If $\bar a=2\hat i+\lambda\hat j+\hat k$ and $\bar b=\hat i-2\hat j+3\hat k$ are perpendicular, then $\lambda=$",
  r"$\dfrac52$", [r"$-\dfrac52$", r"$\dfrac32$", r"$5$"],
  [r"$\bar a\cdot\bar b=2-2\lambda+3=0$.",
   r"$\lambda=\dfrac52$.",
   r"<b>Answer:</b> $\dfrac52$."]),
 (P, r"The projection of $\bar a=\hat i+3\hat j+7\hat k$ on $\bar b=7\hat i-\hat j+8\hat k$ is",
  r"$\dfrac{60}{\sqrt{114}}$", [r"$\dfrac{60}{\sqrt{59}}$", r"$\dfrac{60}{114}$", r"$\sqrt{114}$"],
  [r"$\bar a\cdot\bar b=7-3+56=60$, $|\bar b|=\sqrt{49+1+64}=\sqrt{114}$.",
   r"<b>Answer:</b> $\dfrac{60}{\sqrt{114}}$."]),
 (P, r"If $|\bar a|=|\bar b|=1$ and $|\bar a+\bar b|=\sqrt3$, then the angle between $\bar a$ and $\bar b$ is",
  r"$\dfrac{\pi}{3}$", [r"$\dfrac{\pi}{6}$", r"$\dfrac{2\pi}{3}$", r"$\dfrac{\pi}{2}$"],
  [r"$|\bar a+\bar b|^2=1+1+2\cos\theta=3$.",
   r"$\cos\theta=\dfrac12$.",
   r"<b>Answer:</b> $\dfrac{\pi}{3}$."]),
 (P, r"A force $\bar F=2\hat i+\hat j-\hat k$ moves a particle from $A(1,2,3)$ to $B(3,5,2)$. The work done is",
  "8 units", ["6 units", "10 units", "4 units"],
  [r"$\bar d=\overline{AB}=(2,3,-1)$.",
   r"$W=\bar F\cdot\bar d=4+3+1=8$.",
   "<b>Answer:</b> 8 units."]),
], tip="‘Perpendicular’ ⇒ dot = 0. ‘Projection’ ⇒ divide the dot product by the length of the vector you project ON.")

# ─────────────── 4. Vector product ───────────────
topic(T, "vector-product", "Vector (Cross) Product & Area",
r"""<ul><li>$\bar a\times\bar b=|\bar a||\bar b|\sin\theta\,\hat n=\begin{vmatrix}\hat i&\hat j&\hat k\\a_1&a_2&a_3\\b_1&b_2&b_3\end{vmatrix}$; $\ \bar b\times\bar a=-\bar a\times\bar b$.</li>
<li>$\bar a\parallel\bar b$ ⇔ $\bar a\times\bar b=\bar0$. Unit vector ⊥ both: $\pm\dfrac{\bar a\times\bar b}{|\bar a\times\bar b|}$.</li>
<li>Area of parallelogram with sides $\bar a,\bar b$: $|\bar a\times\bar b|$; with diagonals $\bar d_1,\bar d_2$: $\dfrac12|\bar d_1\times\bar d_2|$.</li>
<li>Area of triangle $ABC$: $\dfrac12|\overline{AB}\times\overline{AC}|$.</li>
<li>Lagrange identity: $|\bar a\times\bar b|^2+(\bar a\cdot\bar b)^2=|\bar a|^2|\bar b|^2$.</li></ul>""",
[["Cross product", r"\bar a\times\bar b=\begin{vmatrix}\hat i&\hat j&\hat k\\a_1&a_2&a_3\\b_1&b_2&b_3\end{vmatrix}"], ["Parallelogram (sides)", r"|\bar a\times\bar b|"], ["Parallelogram (diagonals)", r"\dfrac12|\bar d_1\times\bar d_2|"], ["Triangle", r"\dfrac12|\overline{AB}\times\overline{AC}|"], ["Lagrange identity", r"|\bar a\times\bar b|^2+(\bar a\cdot\bar b)^2=|\bar a|^2|\bar b|^2"]],
[
 (P, r"The area of the triangle with vertices $A(1,1,1)$, $B(1,2,3)$ and $C(2,3,1)$ is",
  r"$\dfrac{\sqrt{21}}{2}$", [r"$\sqrt{21}$", r"$\dfrac{21}{2}$", r"$\dfrac{\sqrt{14}}{2}$"],
  [r"$\overline{AB}=(0,1,2)$, $\overline{AC}=(1,2,0)$.",
   r"$\overline{AB}\times\overline{AC}=(1\cdot0-2\cdot2,\ 2\cdot1-0\cdot0,\ 0\cdot2-1\cdot1)=(-4,2,-1)$.",
   r"Area $=\dfrac12\sqrt{16+4+1}=\dfrac{\sqrt{21}}{2}$.",
   r"<b>Answer:</b> $\dfrac{\sqrt{21}}{2}$."]),
 (P, r"If $|\bar a|=2$, $|\bar b|=5$ and $|\bar a\times\bar b|=8$, then $|\bar a\cdot\bar b|=$",
  "6", ["4", "3", "10"],
  [r"Lagrange: $(\bar a\cdot\bar b)^2=|\bar a|^2|\bar b|^2-|\bar a\times\bar b|^2=100-64=36$.",
   "<b>Answer:</b> 6."]),
 (P, r"A unit vector perpendicular to both $\hat i+\hat j$ and $\hat j+\hat k$ is",
  r"$\dfrac{\hat i-\hat j+\hat k}{\sqrt3}$", [r"$\dfrac{\hat i+\hat j+\hat k}{\sqrt3}$", r"$\hat i-\hat j+\hat k$", r"$\dfrac{\hat i+\hat j-\hat k}{\sqrt3}$"],
  [r"$(\hat i+\hat j)\times(\hat j+\hat k)=\hat i(1)-\hat j(1)+\hat k(1)=\hat i-\hat j+\hat k$.",
   r"Its magnitude is $\sqrt3$.",
   r"<b>Answer:</b> $\dfrac{\hat i-\hat j+\hat k}{\sqrt3}$."]),
], tip="Diagonals given? Area of the parallelogram is HALF the cross product of the diagonals.")

# ─────────────── 5. Scalar triple product ───────────────
topic(T, "triple-product", "Scalar Triple Product, Coplanarity & Volume",
r"""<ul><li>$[\bar a\ \bar b\ \bar c]=\bar a\cdot(\bar b\times\bar c)=\begin{vmatrix}a_1&a_2&a_3\\b_1&b_2&b_3\\c_1&c_2&c_3\end{vmatrix}$.</li>
<li>Cyclic order keeps the sign: $[\bar a\ \bar b\ \bar c]=[\bar b\ \bar c\ \bar a]$; swapping two vectors changes the sign. A repeated vector gives $0$.</li>
<li>$\bar a,\bar b,\bar c$ <b>coplanar</b> ⇔ $[\bar a\ \bar b\ \bar c]=0$. Four points $A,B,C,D$ coplanar ⇔ $[\overline{AB}\ \overline{AC}\ \overline{AD}]=0$.</li>
<li>Volume of parallelepiped $=|[\bar a\ \bar b\ \bar c]|$; tetrahedron $=\dfrac16|[\bar a\ \bar b\ \bar c]|$.</li>
<li>$[\bar a+\bar b\ \ \bar b+\bar c\ \ \bar c+\bar a]=2[\bar a\ \bar b\ \bar c]$; $\ [\bar a\times\bar b\ \ \bar b\times\bar c\ \ \bar c\times\bar a]=[\bar a\ \bar b\ \bar c]^2$.</li>
<li>Vector triple product: $\bar a\times(\bar b\times\bar c)=(\bar a\cdot\bar c)\bar b-(\bar a\cdot\bar b)\bar c$.</li></ul>""",
[["Box product", r"[\bar a\ \bar b\ \bar c]=\begin{vmatrix}a_1&a_2&a_3\\b_1&b_2&b_3\\c_1&c_2&c_3\end{vmatrix}"], ["Coplanar", r"[\bar a\ \bar b\ \bar c]=0"], ["Parallelepiped", r"V=|[\bar a\ \bar b\ \bar c]|"], ["Tetrahedron", r"V=\dfrac16|[\bar a\ \bar b\ \bar c]|"], ["Sums", r"[\bar a+\bar b\ \ \bar b+\bar c\ \ \bar c+\bar a]=2[\bar a\ \bar b\ \bar c]"], ["Vector triple product", r"\bar a\times(\bar b\times\bar c)=(\bar a\cdot\bar c)\bar b-(\bar a\cdot\bar b)\bar c"]],
[
 (P, r"If the vectors $2\hat i-\hat j+\hat k$, $\hat i+2\hat j-3\hat k$ and $3\hat i+\lambda\hat j+5\hat k$ are coplanar, then $\lambda=$",
  "−4", ["4", "2", "−2"],
  [r"$\begin{vmatrix}2&-1&1\\1&2&-3\\3&\lambda&5\end{vmatrix}=0$.",
   r"$2(10+3\lambda)+1(5+9)+1(\lambda-6)=20+6\lambda+14+\lambda-6=7\lambda+28$.",
   r"$7\lambda+28=0\Rightarrow\lambda=-4$.",
   "<b>Answer:</b> −4."]),
 (P, r"The volume of the parallelepiped with edges $\hat i+\hat j$, $\hat j+\hat k$ and $\hat k+\hat i$ is",
  "2 cu. units", ["1 cu. unit", "3 cu. units", "0"],
  [r"$\begin{vmatrix}1&1&0\\0&1&1\\1&0&1\end{vmatrix}=1(1-0)-1(0-1)+0=2$.",
   r"(Also $=2[\hat i\ \hat j\ \hat k]=2$.)",
   "<b>Answer:</b> 2 cu. units."]),
 (P, r"The volume of the tetrahedron with vertices $(0,0,0)$, $(1,0,0)$, $(0,2,0)$ and $(0,0,3)$ is",
  "1 cu. unit", ["6 cu. units", "2 cu. units", r"$\dfrac16$ cu. unit"],
  [r"Edges from the origin: $\hat i,\ 2\hat j,\ 3\hat k$, box product $=6$.",
   r"$V=\dfrac16\times6$.",
   "<b>Answer:</b> 1 cu. unit."]),
 (P, r"$\hat i\times(\hat j\times\hat k)+\hat j\times(\hat k\times\hat i)+\hat k\times(\hat i\times\hat j)=$",
  r"$\bar0$", [r"$\hat i+\hat j+\hat k$", r"$3\hat i$", r"$-(\hat i+\hat j+\hat k)$"],
  [r"$\hat j\times\hat k=\hat i$, so $\hat i\times\hat i=\bar0$. Similarly the other two terms are $\bar0$.",
   r"<b>Answer:</b> $\bar0$."]),
], tip="Coplanar ⇔ the 3×3 determinant of components is 0. Volume of tetrahedron = 1/6 of the box product.")

add_bank(T, 'Vectors', {'Section formula': 'section-formula', 'Scalar triple product': 'triple-product', 'Coplanar vectors': 'triple-product',
                         'Vector product and area': 'vector-product', 'Scalar product': 'scalar-product'})
order(T)
write(T, "hsc-12-maths-1-ch5-vectors", "Vectors")
