"""MindSkyra MHT-CET 2027 expected questions — Mathematics (100 = 2 full sets of 50).
Written on the topics MHT-CET asked most in 2020–2026 shifts, on the official 2027 syllabus (named Std XI chapters + full Std XII).
Every computable answer is re-checked with SymPy in verify_maths.py.
Run: python3 mathematics.py → ../bank/mathematics.json"""
from _bank import Q, write

# ---------------- Std XI ----------------
C = 'Trigonometry II'
Q(C, 11, 'Compound angles', 'The value of $\\sin 75^\\circ$ is', '$\\dfrac{\\sqrt6+\\sqrt2}{4}$', ['$\\dfrac{\\sqrt6-\\sqrt2}{4}$', '$\\dfrac{\\sqrt3+1}{2}$', '$\\dfrac{\\sqrt2+1}{2}$'],
  ['$\\sin75^\\circ = \\sin45^\\circ\\cos30^\\circ + \\cos45^\\circ\\sin30^\\circ$.', '$= \\frac{1}{\\sqrt2}\\cdot\\frac{\\sqrt3}{2} + \\frac{1}{\\sqrt2}\\cdot\\frac12 = \\frac{\\sqrt3+1}{2\\sqrt2} = \\frac{\\sqrt6+\\sqrt2}{4}$.'])
Q(C, 11, 'Compound angles', 'If $\\tan A = \\frac12$ and $\\tan B = \\frac13$, where $A$ and $B$ are acute, then $A + B =$', '$\\dfrac{\\pi}{4}$', ['$\\dfrac{\\pi}{3}$', '$\\dfrac{\\pi}{6}$', '$\\dfrac{\\pi}{2}$'],
  ['$\\tan(A+B) = \\dfrac{\\frac12+\\frac13}{1-\\frac16} = \\dfrac{5/6}{5/6} = 1$.', 'Since $0 < A+B < \\pi$, $A + B = \\pi/4$.'])
C = 'Straight Line'
Q(C, 11, 'Distance of a point from a line', 'The distance of the point $(3, 4)$ from the line $3x + 4y - 5 = 0$ is', '4', ['5', '20', '3'],
  ['$d = \\dfrac{|3(3)+4(4)-5|}{\\sqrt{3^2+4^2}} = \\dfrac{20}{5} = 4$.'])
Q(C, 11, 'Slope of a line', 'The slope of a line perpendicular to $2x - 3y + 7 = 0$ is', '$-\\dfrac32$', ['$\\dfrac23$', '$\\dfrac32$', '$-\\dfrac23$'],
  ['Slope of the given line $= -\\dfrac{a}{b} = \\dfrac{2}{3}$.', 'Perpendicular slope $= -\\dfrac{1}{2/3} = -\\dfrac32$.'])
C = 'Circle'
Q(C, 11, 'Centre and radius', 'The centre and radius of $x^2 + y^2 - 4x + 6y - 12 = 0$ are', '$(2, -3)$ and $5$', ['$(-2, 3)$ and $5$', '$(2, -3)$ and $\\sqrt{12}$', '$(4, -6)$ and $5$'],
  ['Centre $(-g, -f) = (2, -3)$.', '$r = \\sqrt{g^2+f^2-c} = \\sqrt{4+9+12} = 5$.'])
Q(C, 11, 'Length of tangent', 'The length of the tangent from $(5, 1)$ to the circle $x^2 + y^2 + 6x - 4y - 3 = 0$ is', '7', ['49', '$\\sqrt7$', '5'],
  ['Length $= \\sqrt{S_1}$ where $S_1 = 25 + 1 + 30 - 4 - 3 = 49$.', 'Length $= \\sqrt{49} = 7$.'])
C = 'Conic Sections'
Q(C, 11, 'Ellipse', 'The eccentricity of the ellipse $\\dfrac{x^2}{25} + \\dfrac{y^2}{16} = 1$ is', '$\\dfrac35$', ['$\\dfrac45$', '$\\dfrac53$', '$\\dfrac34$'],
  ['$b^2 = a^2(1-e^2)$: $16 = 25(1-e^2)$.', '$e^2 = \\frac{9}{25}$, $e = \\frac35$.'])
Q(C, 11, 'Parabola', 'The length of the latus rectum of the parabola $y^2 = 12x$ is', '12', ['3', '6', '4'],
  ['$y^2 = 4ax$ with $4a = 12$.', 'Latus rectum $= 4a = 12$.'])
C = 'Probability'
Q(C, 11, 'Classical probability', 'Two fair dice are thrown. The probability that the sum of the numbers is 7 is', '$\\dfrac16$', ['$\\dfrac{5}{36}$', '$\\dfrac{7}{36}$', '$\\dfrac{1}{12}$'],
  ['Favourable: (1,6),(2,5),(3,4),(4,3),(5,2),(6,1) – 6 outcomes out of 36.', 'P $= 6/36 = 1/6$.'])
Q(C, 11, 'Addition theorem', 'If $P(A) = 0.4$, $P(B) = 0.5$ and $P(A\\cap B) = 0.2$, then $P(A\\cup B) =$', '0.7', ['0.9', '0.5', '0.2'],
  ['$P(A\\cup B) = P(A) + P(B) - P(A\\cap B) = 0.4 + 0.5 - 0.2 = 0.7$.'])
C = 'Complex Numbers'
Q(C, 11, 'Modulus', 'The modulus of $\\dfrac{3+4i}{1-i}$ is', '$\\dfrac{5}{\\sqrt2}$', ['5', '$5\\sqrt2$', '$\\dfrac{7}{\\sqrt2}$'],
  ['$\\left|\\dfrac{z_1}{z_2}\\right| = \\dfrac{|z_1|}{|z_2|}$.', '$= \\dfrac{5}{\\sqrt2}$.'])
Q(C, 11, 'Powers of i', 'The value of $i^{2026}$ is', '$-1$', ['$1$', '$i$', '$-i$'],
  ['$2026 = 4\\times506 + 2$.', '$i^{2026} = i^2 = -1$.'])
C = 'Permutations and Combinations'
Q(C, 11, 'Permutations with repetition', 'The number of different arrangements of the letters of the word LEVEL is', '30', ['60', '120', '20'],
  ['5 letters with L twice and E twice.', '$\\dfrac{5!}{2!\\,2!} = \\dfrac{120}{4} = 30$.'])
Q(C, 11, 'Combinations', 'If ${}^nC_2 = 45$, then $n =$', '10', ['9', '15', '45'],
  ['$\\dfrac{n(n-1)}{2} = 45$ → $n(n-1) = 90$.', '$n = 10$.'])
C = 'Functions'
Q(C, 11, 'Domain', 'The domain of $f(x) = \\sqrt{4 - x^2}$ is', '$[-2, 2]$', ['$(-2, 2)$', '$[0, 2]$', '$\\mathbb{R}$'],
  ['Need $4 - x^2 \\ge 0$, i.e. $x^2 \\le 4$.', 'So $-2 \\le x \\le 2$.'])
Q(C, 11, 'Composite functions', 'If $f(x) = 2x + 3$ and $g(x) = x^2$, then $(f\\circ g)(2) =$', '11', ['49', '7', '14'],
  ['$(f\\circ g)(2) = f(g(2)) = f(4)$.', '$= 2(4) + 3 = 11$.'])
C = 'Limits'
Q(C, 11, 'Trigonometric limits', '$\\displaystyle\\lim_{x\\to0}\\frac{\\sin 3x}{x} =$', '3', ['1', '$\\dfrac13$', '0'],
  ['$\\dfrac{\\sin3x}{x} = 3\\cdot\\dfrac{\\sin3x}{3x}$.', 'Limit $= 3\\times1 = 3$.'])
Q(C, 11, 'Algebraic limits', '$\\displaystyle\\lim_{x\\to2}\\frac{x^3 - 8}{x - 2} =$', '12', ['8', '4', '6'],
  ['$\\displaystyle\\lim_{x\\to a}\\frac{x^n - a^n}{x - a} = na^{n-1}$.', '$= 3(2)^2 = 12$.'])
C = 'Continuity'
Q(C, 11, 'Removable discontinuity', 'If $f(x) = \\dfrac{x^2 - 9}{x - 3}$ for $x \\ne 3$ and $f(3) = k$ is continuous at $x = 3$, then $k =$', '6', ['3', '9', '0'],
  ['For $x\\ne3$, $f(x) = x + 3$.', '$k = \\lim_{x\\to3}(x+3) = 6$.'])
Q(C, 11, 'Continuity of piecewise functions', '$f(x) = kx + 1$ for $x \\le 2$ and $f(x) = 3x - 1$ for $x > 2$. If $f$ is continuous at $x = 2$, then $k =$', '2', ['3', '1', '$\\dfrac52$'],
  ['Left value $f(2) = 2k + 1$; right limit $= 3(2) - 1 = 5$.', '$2k + 1 = 5$ → $k = 2$.'])

# ---------------- Std XII ----------------
C = 'Mathematical Logic'
Q(C, 12, 'Negation', 'The negation of $p \\wedge q$ is', '$\\sim p \\vee \\sim q$', ['$\\sim p \\wedge \\sim q$', '$p \\vee q$', '$\\sim p \\wedge q$'],
  ['De Morgan’s law: $\\sim(p\\wedge q) \\equiv \\sim p \\vee \\sim q$.'])
Q(C, 12, 'Logical equivalence', '$p \\to q$ is logically equivalent to', '$\\sim p \\vee q$', ['$p \\vee \\sim q$', '$\\sim p \\wedge q$', '$q \\to p$'],
  ['$p\\to q$ is false only when $p$ is T and $q$ is F.', '$\\sim p \\vee q$ has exactly the same truth table.'])
Q(C, 12, 'Converse, inverse, contrapositive', 'The converse of $p \\to q$ is', '$q \\to p$', ['$\\sim p \\to \\sim q$', '$\\sim q \\to \\sim p$', '$p \\to \\sim q$'],
  ['Converse swaps hypothesis and conclusion: $q\\to p$. $\\sim p\\to\\sim q$ is the inverse, $\\sim q\\to\\sim p$ the contrapositive.'])
Q(C, 12, 'Tautology', 'Which of the following is a tautology?', '$p \\vee \\sim p$', ['$p \\wedge \\sim p$', '$p \\to \\sim p$', '$p \\wedge q$'],
  ['$p\\vee\\sim p$ is true whether $p$ is T or F. $p\\wedge\\sim p$ is a contradiction.'])
Q(C, 12, 'Truth values', 'If $p$ is true and $q$ is false, the truth values of $p\\to q$, $q\\to p$ and $p\\leftrightarrow q$ are respectively', 'F, T, F', ['T, F, F', 'F, F, T', 'T, T, F'],
  ['$p\\to q$: T→F = F.', '$q\\to p$: F→T = T.', '$p\\leftrightarrow q$: different values = F.'])
Q(C, 12, 'Duality', 'The dual of $p \\wedge (q \\vee r)$ is', '$p \\vee (q \\wedge r)$', ['$p \\wedge (q \\wedge r)$', '$\\sim p \\vee (q \\wedge r)$', '$p \\vee (q \\vee r)$'],
  ['Dual: interchange $\\wedge$ and $\\vee$ (and T, F).', '$p\\wedge(q\\vee r)$ → $p\\vee(q\\wedge r)$.'])

C = 'Matrices'
Q(C, 12, 'Inverse of a matrix', 'The inverse of $\\begin{bmatrix}2&1\\\\5&3\\end{bmatrix}$ is', '$\\begin{bmatrix}3&-1\\\\-5&2\\end{bmatrix}$', ['$\\begin{bmatrix}3&1\\\\5&2\\end{bmatrix}$', '$\\begin{bmatrix}2&-1\\\\-5&3\\end{bmatrix}$', '$\\begin{bmatrix}-3&1\\\\5&-2\\end{bmatrix}$'],
  ['$|A| = 6 - 5 = 1$.', '$A^{-1} = \\frac{1}{|A|}\\operatorname{adj}A = \\begin{bmatrix}3&-1\\\\-5&2\\end{bmatrix}$.'])
Q(C, 12, 'Adjoint', 'If $A$ is a $3\\times3$ matrix with $|A| = 4$, then $|\\operatorname{adj}A| =$', '16', ['4', '64', '8'],
  ['$|\\operatorname{adj}A| = |A|^{n-1}$ for an $n\\times n$ matrix.', '$= 4^2 = 16$.'])
Q(C, 12, 'Properties of determinants', 'If $A$ is a $3\\times3$ matrix with $|A| = 3$, then $|2A| =$', '24', ['6', '12', '48'],
  ['$|kA| = k^n|A|$.', '$|2A| = 2^3\\times3 = 24$.'])
Q(C, 12, 'Singular matrix', 'The matrix $\\begin{bmatrix}k&2\\\\3&6\\end{bmatrix}$ is singular when $k =$', '1', ['2', '3', '6'],
  ['Singular: determinant $= 0$.', '$6k - 6 = 0$ → $k = 1$.'])

C = 'Trigonometric Functions'
Q(C, 12, 'Inverse trigonometric functions', 'The principal value of $\\sin^{-1}\\left(-\\frac12\\right)$ is', '$-\\dfrac{\\pi}{6}$', ['$\\dfrac{7\\pi}{6}$', '$\\dfrac{5\\pi}{6}$', '$\\dfrac{\\pi}{6}$'],
  ['Principal range of $\\sin^{-1}$ is $[-\\pi/2, \\pi/2]$.', '$\\sin(-\\pi/6) = -\\frac12$, so the value is $-\\pi/6$.'])
Q(C, 12, 'Inverse trigonometric functions', '$\\tan^{-1}1 + \\tan^{-1}\\frac12 + \\tan^{-1}\\frac13 =$', '$\\dfrac{\\pi}{2}$', ['$\\dfrac{\\pi}{4}$', '$\\pi$', '$\\dfrac{3\\pi}{4}$'],
  ['$\\tan^{-1}\\frac12 + \\tan^{-1}\\frac13 = \\tan^{-1}\\dfrac{\\frac12+\\frac13}{1-\\frac16} = \\tan^{-1}1 = \\frac{\\pi}{4}$.', 'Total $= \\frac\\pi4 + \\frac\\pi4 = \\frac\\pi2$.'])
Q(C, 12, 'Trigonometric equations', 'The general solution of $\\sin\\theta = 0$ is', '$\\theta = n\\pi,\\ n\\in\\mathbb{Z}$', ['$\\theta = 2n\\pi$', '$\\theta = (2n+1)\\dfrac{\\pi}{2}$', '$\\theta = n\\pi + \\dfrac{\\pi}{2}$'],
  ['$\\sin\\theta = 0$ at every integer multiple of $\\pi$.'])
Q(C, 12, 'Solution of triangle', 'In $\\triangle ABC$, $a = 3$, $b = 5$, $c = 7$. Then $\\angle C =$', '$120^\\circ$', ['$60^\\circ$', '$90^\\circ$', '$150^\\circ$'],
  ['$\\cos C = \\dfrac{a^2+b^2-c^2}{2ab} = \\dfrac{9+25-49}{30} = -\\dfrac12$.', '$C = 120^\\circ$.'])
Q(C, 12, 'Inverse trigonometric functions', '$\\cos^{-1}\\left(\\cos\\dfrac{7\\pi}{6}\\right) =$', '$\\dfrac{5\\pi}{6}$', ['$\\dfrac{7\\pi}{6}$', '$\\dfrac{\\pi}{6}$', '$-\\dfrac{\\pi}{6}$'],
  ['$7\\pi/6$ is outside $[0, \\pi]$; $\\cos\\frac{7\\pi}{6} = \\cos\\left(2\\pi - \\frac{7\\pi}{6}\\right) = \\cos\\frac{5\\pi}{6}$.', '$5\\pi/6 \\in [0,\\pi]$, so the value is $5\\pi/6$.'])
Q(C, 12, 'Trigonometric equations', 'The general solution of $\\tan\\theta = \\sqrt3$ is', '$\\theta = n\\pi + \\dfrac{\\pi}{3}$', ['$\\theta = 2n\\pi + \\dfrac{\\pi}{3}$', '$\\theta = n\\pi + \\dfrac{\\pi}{6}$', '$\\theta = n\\pi \\pm \\dfrac{\\pi}{3}$'],
  ['$\\tan\\theta = \\tan\\frac{\\pi}{3}$.', '$\\tan$ has period $\\pi$: $\\theta = n\\pi + \\frac\\pi3$.'])

C = 'Pair of Straight Lines'
Q(C, 12, 'Angle between lines', 'The acute angle between the lines represented by $x^2 - 4xy + y^2 = 0$ is', '$60^\\circ$', ['$30^\\circ$', '$45^\\circ$', '$90^\\circ$'],
  ['$a = 1$, $h = -2$, $b = 1$: $\\tan\\theta = \\left|\\dfrac{2\\sqrt{h^2-ab}}{a+b}\\right| = \\dfrac{2\\sqrt3}{2} = \\sqrt3$.', '$\\theta = 60^\\circ$.'])
Q(C, 12, 'Combined equation', 'The combined equation of the lines $y = 2x$ and $y = -x$ is', '$2x^2 + xy - y^2 = 0$', ['$2x^2 - xy - y^2 = 0$', '$x^2 + xy - 2y^2 = 0$', '$2x^2 + xy + y^2 = 0$'],
  ['$(y - 2x)(y + x) = 0$ → $y^2 - xy - 2x^2 = 0$.', 'Multiply by $-1$: $2x^2 + xy - y^2 = 0$.'])
Q(C, 12, 'Perpendicular lines', 'If $kx^2 + 4xy - 3y^2 = 0$ represents a pair of perpendicular lines, then $k =$', '3', ['$-3$', '4', '$-4$'],
  ['Lines $ax^2+2hxy+by^2 = 0$ are perpendicular when $a + b = 0$.', '$k - 3 = 0$ → $k = 3$.'])
Q(C, 12, 'Slopes of lines', 'The sum of the slopes of the lines $3x^2 + 2xy - y^2 = 0$ is', '2', ['$-2$', '3', '$\\dfrac23$'],
  ['$m_1 + m_2 = -\\dfrac{2h}{b}$ with $h = 1$, $b = -1$.', '$= -\\dfrac{2}{-1} = 2$. (Lines are $y = 3x$ and $y = -x$.)'])

C = 'Vectors'
Q(C, 12, 'Scalar product', 'If $\\bar a = \\hat i + 2\\hat j + 3\\hat k$ and $\\bar b = 2\\hat i - \\hat j + \\hat k$, then $\\bar a\\cdot\\bar b =$', '3', ['5', '1', '7'],
  ['$\\bar a\\cdot\\bar b = (1)(2) + (2)(-1) + (3)(1) = 2 - 2 + 3 = 3$.'])
Q(C, 12, 'Vector product', 'The area of the parallelogram with adjacent sides $\\hat i + \\hat j$ and $\\hat j + \\hat k$ is', '$\\sqrt3$', ['$\\sqrt2$', '3', '$\\dfrac{\\sqrt3}{2}$'],
  ['$(\\hat i+\\hat j)\\times(\\hat j+\\hat k) = \\hat i - \\hat j + \\hat k$.', 'Area $= |\\hat i - \\hat j + \\hat k| = \\sqrt3$.'])
Q(C, 12, 'Scalar triple product', 'The value of $[\\hat i\\ \\hat j\\ \\hat k]$ is', '1', ['0', '$-1$', '3'],
  ['$[\\hat i\\ \\hat j\\ \\hat k] = \\hat i\\cdot(\\hat j\\times\\hat k) = \\hat i\\cdot\\hat i = 1$.'])
Q(C, 12, 'Perpendicular vectors', 'If $2\\hat i + \\lambda\\hat j + \\hat k$ is perpendicular to $\\hat i - 2\\hat j + 3\\hat k$, then $\\lambda =$', '$\\dfrac52$', ['$-\\dfrac52$', '$\\dfrac12$', '5'],
  ['Dot product $= 0$: $2 - 2\\lambda + 3 = 0$.', '$\\lambda = \\frac52$.'])
Q(C, 12, 'Coplanar vectors', 'The vectors $\\hat i + \\hat j + \\hat k$, $\\hat i + 2\\hat j + 3\\hat k$ and $2\\hat i + 3\\hat j + \\lambda\\hat k$ are coplanar when $\\lambda =$', '4', ['3', '5', '$-4$'],
  ['Coplanar ⇔ $\\begin{vmatrix}1&1&1\\\\1&2&3\\\\2&3&\\lambda\\end{vmatrix} = 0$.', '$1(2\\lambda - 9) - 1(\\lambda - 6) + 1(3 - 4) = \\lambda - 4 = 0$ → $\\lambda = 4$.'])
Q(C, 12, 'Projection', 'The scalar projection of $\\bar a = 2\\hat i + 3\\hat j + \\hat k$ on $\\bar b = \\hat i + \\hat j + \\hat k$ is', '$2\\sqrt3$', ['6', '$\\sqrt3$', '$\\dfrac{6}{\\sqrt{14}}$'],
  ['Projection $= \\dfrac{\\bar a\\cdot\\bar b}{|\\bar b|} = \\dfrac{2+3+1}{\\sqrt3} = \\dfrac{6}{\\sqrt3} = 2\\sqrt3$.'])

C = 'Line and Plane'
Q(C, 12, 'Distance of a point from a plane', 'The distance of the point $(1, 2, 3)$ from the plane $2x - y + 2z + 3 = 0$ is', '3', ['$\\dfrac{9}{\\sqrt5}$', '9', '1'],
  ['$d = \\dfrac{|2(1) - 2 + 2(3) + 3|}{\\sqrt{4+1+4}} = \\dfrac{9}{3} = 3$.'])
Q(C, 12, 'Angle between planes', 'The angle between the planes $x + y = 3$ and $y + z = 5$ is', '$60^\\circ$', ['$30^\\circ$', '$45^\\circ$', '$90^\\circ$'],
  ['Normals $(1,1,0)$ and $(0,1,1)$: $\\cos\\theta = \\dfrac{1}{\\sqrt2\\sqrt2} = \\frac12$.', '$\\theta = 60^\\circ$.'])
Q(C, 12, 'Equation of a line', 'The Cartesian equation of the line through $(1, 2, 3)$ parallel to the vector $2\\hat i + 3\\hat j + 4\\hat k$ is', '$\\dfrac{x-1}{2} = \\dfrac{y-2}{3} = \\dfrac{z-3}{4}$', ['$\\dfrac{x-2}{1} = \\dfrac{y-3}{2} = \\dfrac{z-4}{3}$', '$\\dfrac{x+1}{2} = \\dfrac{y+2}{3} = \\dfrac{z+3}{4}$', '$\\dfrac{x-1}{4} = \\dfrac{y-2}{3} = \\dfrac{z-3}{2}$'],
  ['Line through $(x_1, y_1, z_1)$ with direction ratios $a, b, c$: $\\dfrac{x-x_1}{a} = \\dfrac{y-y_1}{b} = \\dfrac{z-z_1}{c}$.'])
Q(C, 12, 'Intersection of line and plane', 'The line $\\dfrac{x}{1} = \\dfrac{y}{2} = \\dfrac{z}{3}$ meets the plane $x + y + z = 12$ at', '$(2, 4, 6)$', ['$(1, 2, 3)$', '$(3, 6, 9)$', '$(4, 8, 12)$'],
  ['A general point is $(t, 2t, 3t)$.', '$t + 2t + 3t = 12$ → $t = 2$ → $(2, 4, 6)$.'])
Q(C, 12, 'Equation of a plane', 'The equation of the plane with intercepts 2, 3 and 4 on the X, Y and Z axes is', '$6x + 4y + 3z = 12$', ['$2x + 3y + 4z = 12$', '$4x + 3y + 6z = 12$', '$6x + 4y + 3z = 24$'],
  ['Intercept form: $\\dfrac{x}{2} + \\dfrac{y}{3} + \\dfrac{z}{4} = 1$.', 'Multiply by 12: $6x + 4y + 3z = 12$.'])
Q(C, 12, 'Angle between line and plane', 'The angle between the line $\\bar r = (\\hat i + \\hat j) + \\lambda(\\hat i + 2\\hat j + 2\\hat k)$ and the plane $2x - y + 2z = 5$ is', '$\\sin^{-1}\\left(\\dfrac49\\right)$', ['$\\cos^{-1}\\left(\\dfrac49\\right)$', '$\\sin^{-1}\\left(\\dfrac23\\right)$', '$\\dfrac{\\pi}{2}$'],
  ['$\\sin\\theta = \\dfrac{|\\bar b\\cdot\\bar n|}{|\\bar b||\\bar n|}$ with $\\bar b = (1,2,2)$, $\\bar n = (2,-1,2)$.', '$= \\dfrac{|2 - 2 + 4|}{3\\times3} = \\dfrac49$.'])

C = 'Linear Programming'
Q(C, 12, 'Corner point method', 'The maximum value of $Z = 3x + 2y$ subject to $x + y \\le 4$, $x \\le 3$, $x, y \\ge 0$ is', '11', ['9', '8', '12'],
  ['Corner points: $(0,0), (3,0), (3,1), (0,4)$.', '$Z = 0, 9, 11, 8$ → maximum $11$ at $(3, 1)$.'])
Q(C, 12, 'Minimisation', 'The minimum value of $Z = 2x + 3y$ subject to $x + y \\ge 5$, $x, y \\ge 0$ is', '10', ['15', '0', '12'],
  ['Corner points of the (unbounded) region: $(5,0)$ and $(0,5)$.', '$Z = 10$ and $15$. $2x + 3y < 10$ has no point in the region, so the minimum is 10.'])
Q(C, 12, 'Corner point method', 'The corner points of a feasible region are $(0,0)$, $(5,0)$, $(3,4)$ and $(0,5)$. The maximum of $Z = 4x + y$ is', '20', ['16', '5', '25'],
  ['$Z$ at the corners: $0, 20, 16, 5$.', 'Maximum $= 20$ at $(5, 0)$.'])
Q(C, 12, 'Feasible region', 'The maximum value of $Z = x + y$ subject to $x + 2y \\le 8$, $3x + 2y \\le 12$, $x, y \\ge 0$ is', '5', ['4', '6', '8'],
  ['The lines meet where $2x = 4$: $(2, 3)$. Corners: $(0,0), (4,0), (2,3), (0,4)$.', '$Z = 0, 4, 5, 4$ → maximum $5$.'])

C = 'Differentiation'
Q(C, 12, 'Logarithmic differentiation', '$\\dfrac{d}{dx}\\left(x^x\\right) =$', '$x^x(1 + \\log x)$', ['$x\\cdot x^{x-1}$', '$x^x\\log x$', '$x^x(1 - \\log x)$'],
  ['$y = x^x$ → $\\log y = x\\log x$.', '$\\frac1y y\' = \\log x + 1$ → $y\' = x^x(1+\\log x)$.'])
Q(C, 12, 'Parametric functions', 'If $x = a\\cos t$ and $y = a\\sin t$, then $\\dfrac{dy}{dx} =$', '$-\\cot t$', ['$\\cot t$', '$-\\tan t$', '$\\tan t$'],
  ['$\\dfrac{dy}{dt} = a\\cos t$, $\\dfrac{dx}{dt} = -a\\sin t$.', '$\\dfrac{dy}{dx} = \\dfrac{a\\cos t}{-a\\sin t} = -\\cot t$.'])
Q(C, 12, 'Inverse trigonometric functions', 'For $|x| < 1$, $\\dfrac{d}{dx}\\left[\\sin^{-1}\\left(\\dfrac{2x}{1+x^2}\\right)\\right] =$', '$\\dfrac{2}{1+x^2}$', ['$\\dfrac{1}{1+x^2}$', '$-\\dfrac{2}{1+x^2}$', '$\\dfrac{2}{\\sqrt{1-x^2}}$'],
  ['Put $x = \\tan\\theta$: $\\sin^{-1}(\\sin2\\theta) = 2\\theta = 2\\tan^{-1}x$ for $|x| < 1$.', 'Derivative $= \\dfrac{2}{1+x^2}$.'])
Q(C, 12, 'Product rule', 'If $y = e^{2x}\\sin x$, then $\\left.\\dfrac{dy}{dx}\\right|_{x=0} =$', '1', ['2', '0', '3'],
  ['$y\' = e^{2x}(2\\sin x + \\cos x)$.', 'At $x = 0$: $1\\times(0 + 1) = 1$.'])
Q(C, 12, 'Implicit functions', 'If $x^2 + y^2 = 25$, then $\\dfrac{dy}{dx}$ at $(3, 4)$ is', '$-\\dfrac34$', ['$\\dfrac34$', '$-\\dfrac43$', '$\\dfrac43$'],
  ['$2x + 2y\\,y\' = 0$ → $y\' = -x/y$.', 'At $(3,4)$: $-3/4$.'])
Q(C, 12, 'Higher order derivatives', 'If $y = \\log x$, then $\\dfrac{d^2y}{dx^2} =$', '$-\\dfrac{1}{x^2}$', ['$\\dfrac1x$', '$\\dfrac{1}{x^2}$', '$-\\dfrac1x$'],
  ['$y\' = 1/x$.', '$y\'\' = -1/x^2$.'])

C = 'Applications of Derivatives'
Q(C, 12, 'Tangents and normals', 'The slope of the tangent to $y = x^3 - 2x$ at $x = 1$ is', '1', ['$-1$', '3', '0'],
  ['$y\' = 3x^2 - 2$.', 'At $x = 1$: $3 - 2 = 1$.'])
Q(C, 12, 'Maxima and minima', 'The maximum value of $f(x) = -x^2 + 4x + 1$ is', '5', ['4', '1', '3'],
  ['$f\'(x) = -2x + 4 = 0$ → $x = 2$; $f\'\'(x) = -2 < 0$ (maximum).', '$f(2) = -4 + 8 + 1 = 5$.'])
Q(C, 12, 'Rate of change', 'The radius of a circle increases at 2 cm/s. The rate of increase of its area when the radius is 5 cm is', '$20\\pi$ cm²/s', ['$10\\pi$ cm²/s', '$25\\pi$ cm²/s', '$4\\pi$ cm²/s'],
  ['$A = \\pi r^2$ → $\\dfrac{dA}{dt} = 2\\pi r\\dfrac{dr}{dt}$.', '$= 2\\pi(5)(2) = 20\\pi$ cm²/s.'])
Q(C, 12, 'Increasing and decreasing functions', '$f(x) = x^3 - 3x$ is decreasing in', '$(-1, 1)$', ['$(1, \\infty)$', '$(-\\infty, -1)$', '$(0, 3)$'],
  ['$f\'(x) = 3x^2 - 3 = 3(x-1)(x+1)$.', '$f\'(x) < 0$ for $-1 < x < 1$.'])
Q(C, 12, 'Approximations', 'Using differentials, the approximate value of $\\sqrt{25.1}$ is', '5.01', ['5.1', '5.001', '5.02'],
  ['$f(x) = \\sqrt x$, $x = 25$, $\\delta x = 0.1$: $f(x+\\delta x) \\approx \\sqrt x + \\dfrac{\\delta x}{2\\sqrt x}$.', '$= 5 + \\dfrac{0.1}{10} = 5.01$.'])
Q(C, 12, 'Tangents and normals', 'The equation of the normal to $y = x^2$ at $(1, 1)$ is', '$x + 2y - 3 = 0$', ['$2x - y - 1 = 0$', '$x - 2y + 1 = 0$', '$x + 2y + 3 = 0$'],
  ['Slope of tangent $= 2x = 2$, so slope of normal $= -\\frac12$.', '$y - 1 = -\\frac12(x - 1)$ → $x + 2y - 3 = 0$.'])

C = 'Indefinite Integration'
Q(C, 12, 'Integration by parts', '$\\displaystyle\\int x e^x\\,dx =$', '$e^x(x - 1) + c$', ['$e^x(x + 1) + c$', '$xe^x + c$', '$\\dfrac{x^2}{2}e^x + c$'],
  ['By parts: $\\int xe^x dx = xe^x - \\int e^x dx$.', '$= e^x(x - 1) + c$.'])
Q(C, 12, 'Standard integrals', '$\\displaystyle\\int \\frac{dx}{x^2 + 4} =$', '$\\dfrac12\\tan^{-1}\\dfrac{x}{2} + c$', ['$\\tan^{-1}\\dfrac{x}{2} + c$', '$2\\tan^{-1}\\dfrac{x}{2} + c$', '$\\dfrac14\\log\\left|\\dfrac{x-2}{x+2}\\right| + c$'],
  ['$\\displaystyle\\int\\frac{dx}{x^2+a^2} = \\frac1a\\tan^{-1}\\frac xa + c$ with $a = 2$.'])
Q(C, 12, 'Integration by substitution', '$\\displaystyle\\int \\frac{\\sec^2 x}{1 + \\tan x}\\,dx =$', '$\\log|1 + \\tan x| + c$', ['$\\tan x + \\log|\\tan x| + c$', '$\\dfrac{1}{1+\\tan x} + c$', '$\\log|\\sec x| + c$'],
  ['Put $t = 1 + \\tan x$, $dt = \\sec^2x\\,dx$.', '$\\int \\frac{dt}{t} = \\log|t| + c$.'])
Q(C, 12, 'Integration by parts', '$\\displaystyle\\int \\log x\\,dx =$', '$x\\log x - x + c$', ['$\\dfrac{1}{x} + c$', '$x\\log x + c$', '$\\dfrac{(\\log x)^2}{2} + c$'],
  ['Take $u = \\log x$, $dv = dx$: $x\\log x - \\int x\\cdot\\frac1x dx$.', '$= x\\log x - x + c$.'])
Q(C, 12, 'Standard integrals', '$\\displaystyle\\int \\frac{dx}{\\sqrt{9 - x^2}} =$', '$\\sin^{-1}\\dfrac{x}{3} + c$', ['$\\cos^{-1}\\dfrac{x}{3} + c$', '$\\dfrac13\\sin^{-1}\\dfrac{x}{3} + c$', '$\\log\\left|x + \\sqrt{9-x^2}\\right| + c$'],
  ['$\\displaystyle\\int\\frac{dx}{\\sqrt{a^2 - x^2}} = \\sin^{-1}\\frac xa + c$ with $a = 3$.'])
Q(C, 12, 'Integrals of the form e^x[f + f′]', '$\\displaystyle\\int e^x(\\sin x + \\cos x)\\,dx =$', '$e^x\\sin x + c$', ['$e^x\\cos x + c$', '$-e^x\\cos x + c$', '$e^x(\\sin x - \\cos x) + c$'],
  ['$\\int e^x[f(x) + f\'(x)]dx = e^xf(x) + c$.', 'Here $f(x) = \\sin x$, $f\'(x) = \\cos x$.'])

C = 'Definite Integration'
Q(C, 12, 'Evaluation of definite integrals', '$\\displaystyle\\int_0^{\\pi/2}\\sin^2x\\,dx =$', '$\\dfrac{\\pi}{4}$', ['$\\dfrac{\\pi}{2}$', '$\\dfrac12$', '$\\pi$'],
  ['$\\sin^2x = \\dfrac{1 - \\cos2x}{2}$.', '$\\left[\\dfrac{x}{2} - \\dfrac{\\sin2x}{4}\\right]_0^{\\pi/2} = \\dfrac{\\pi}{4}$.'])
Q(C, 12, 'Properties of definite integrals', '$\\displaystyle\\int_0^1 x(1 - x)^5\\,dx =$', '$\\dfrac{1}{42}$', ['$\\dfrac{1}{30}$', '$\\dfrac{1}{6}$', '$\\dfrac{1}{56}$'],
  ['Use $\\int_0^a f(x)dx = \\int_0^a f(a-x)dx$: $\\int_0^1 (1-x)x^5dx$.', '$= \\frac16 - \\frac17 = \\frac{1}{42}$.'])
Q(C, 12, 'Odd and even functions', '$\\displaystyle\\int_{-1}^{1} x^3\\cos x\\,dx =$', '0', ['$2\\sin1$', '1', '$2$'],
  ['$x^3\\cos x$ is an odd function.', 'Integral of an odd function over $[-a, a]$ is 0.'])
Q(C, 12, 'Properties of definite integrals', '$\\displaystyle\\int_0^{\\pi/2}\\frac{\\sqrt{\\sin x}}{\\sqrt{\\sin x} + \\sqrt{\\cos x}}\\,dx =$', '$\\dfrac{\\pi}{4}$', ['$\\dfrac{\\pi}{2}$', '$\\pi$', '0'],
  ['Replace $x$ by $\\frac\\pi2 - x$ and add the two forms: $2I = \\int_0^{\\pi/2}1\\,dx = \\frac\\pi2$.', '$I = \\pi/4$.'])
Q(C, 12, 'Substitution in definite integrals', '$\\displaystyle\\int_1^e \\frac{\\log x}{x}\\,dx =$', '$\\dfrac12$', ['1', '$e$', '2'],
  ['Put $t = \\log x$: limits 0 to 1.', '$\\int_0^1 t\\,dt = \\frac12$.'])
Q(C, 12, 'Modulus functions', '$\\displaystyle\\int_0^2 |x - 1|\\,dx =$', '1', ['0', '2', '$\\dfrac12$'],
  ['$\\int_0^1(1 - x)dx + \\int_1^2(x - 1)dx$.', '$= \\frac12 + \\frac12 = 1$.'])

C = 'Application of Definite Integration'
Q(C, 12, 'Area under curves', 'The area bounded by the parabola $y^2 = 4x$ and the line $x = 1$ is', '$\\dfrac83$ sq. units', ['$\\dfrac43$ sq. units', '$\\dfrac{16}{3}$ sq. units', '4 sq. units'],
  ['Area $= 2\\int_0^1 2\\sqrt x\\,dx$ (symmetric about the X-axis).', '$= 4\\cdot\\frac23 = \\frac83$.'])
Q(C, 12, 'Area of a circle', 'The area enclosed by the circle $x^2 + y^2 = 9$ is', '$9\\pi$ sq. units', ['$3\\pi$ sq. units', '$\\dfrac{9\\pi}{4}$ sq. units', '$81\\pi$ sq. units'],
  ['Area $= 4\\int_0^3\\sqrt{9 - x^2}\\,dx = 4\\cdot\\dfrac{9\\pi}{4} = 9\\pi$.'])
Q(C, 12, 'Area between curves', 'The area enclosed between $y = x$ and $y = x^2$ is', '$\\dfrac16$ sq. units', ['$\\dfrac13$ sq. units', '$\\dfrac12$ sq. units', '$\\dfrac23$ sq. units'],
  ['The curves meet at $x = 0$ and $x = 1$.', 'Area $= \\int_0^1(x - x^2)dx = \\frac12 - \\frac13 = \\frac16$.'])
Q(C, 12, 'Area under curves', 'The area bounded by $y = \\sin x$ and the X-axis from $x = 0$ to $x = \\pi$ is', '2 sq. units', ['1 sq. unit', '$\\pi$ sq. units', '0'],
  ['Area $= \\int_0^\\pi\\sin x\\,dx = [-\\cos x]_0^\\pi = 1 + 1 = 2$.'])

C = 'Differential Equations'
Q(C, 12, 'Order and degree', 'The order and degree of $\\left(\\dfrac{d^2y}{dx^2}\\right)^3 + \\left(\\dfrac{dy}{dx}\\right)^4 + y = 0$ are', 'order 2, degree 3', ['order 2, degree 4', 'order 3, degree 2', 'order 4, degree 3'],
  ['Highest derivative: $d^2y/dx^2$ → order 2.', 'Its power is 3 → degree 3.'])
Q(C, 12, 'Variable separable', 'The general solution of $\\dfrac{dy}{dx} = \\dfrac{y}{x}$ is', '$y = cx$', ['$y = x + c$', '$xy = c$', '$y = cx^2$'],
  ['$\\frac{dy}{y} = \\frac{dx}{x}$ → $\\log y = \\log x + \\log c$.', '$y = cx$.'])
Q(C, 12, 'Linear differential equations', 'The integrating factor of $\\dfrac{dy}{dx} + y\\tan x = \\sec x$ is', '$\\sec x$', ['$\\cos x$', '$\\tan x$', '$e^{\\tan x}$'],
  ['I.F. $= e^{\\int\\tan x\\,dx} = e^{\\log\\sec x}$.', '$= \\sec x$.'])
Q(C, 12, 'Variable separable', 'The general solution of $\\dfrac{dy}{dx} = e^{x - y}$ is', '$e^y = e^x + c$', ['$e^{-y} = e^x + c$', '$e^{x+y} = c$', '$y = x + c$'],
  ['$e^y dy = e^x dx$.', 'Integrate: $e^y = e^x + c$.'])
Q(C, 12, 'Formation of differential equations', 'The differential equation of the family $y = Ae^{2x}$ ($A$ arbitrary) is', '$\\dfrac{dy}{dx} = 2y$', ['$\\dfrac{dy}{dx} = y$', '$\\dfrac{d^2y}{dx^2} = 2y$', '$\\dfrac{dy}{dx} = 2x$'],
  ['$y\' = 2Ae^{2x} = 2y$, eliminating $A$.'])
Q(C, 12, 'Applications of differential equations', 'A population grows at a rate proportional to its size and doubles in 10 years. The time it takes to triple is about ($\\log_{10}2 = 0.3010$, $\\log_{10}3 = 0.4771$)', '15.85 years', ['20 years', '30 years', '13.2 years'],
  ['$P = P_0e^{kt}$ with $e^{10k} = 2$.', '$t = \\dfrac{\\ln3}{k} = 10\\cdot\\dfrac{\\log3}{\\log2} = 10\\times\\dfrac{0.4771}{0.3010} \\approx 15.85$ years.'])

C = 'Probability Distributions'
Q(C, 12, 'Expectation', 'A random variable $X$ takes values 0, 1, 2 with probabilities $k$, $2k$, $3k$. Then $E(X) =$', '$\\dfrac43$', ['$\\dfrac53$', '1', '$\\dfrac76$'],
  ['$6k = 1$ → $k = \\frac16$.', '$E(X) = 0 + 1\\cdot\\frac26 + 2\\cdot\\frac36 = \\frac86 = \\frac43$.'])
Q(C, 12, 'Variance', '$X$ takes the values 1, 2, 3 each with probability $\\frac13$. Then $\\operatorname{Var}(X) =$', '$\\dfrac23$', ['2', '$\\dfrac{14}{3}$', '$\\dfrac13$'],
  ['$E(X) = 2$, $E(X^2) = \\frac{1+4+9}{3} = \\frac{14}{3}$.', '$\\operatorname{Var} = \\frac{14}{3} - 4 = \\frac23$.'])
Q(C, 12, 'Probability density function', 'If $f(x) = kx$ for $0 \\le x \\le 2$ (and 0 elsewhere) is a p.d.f., then $k =$', '$\\dfrac12$', ['2', '$\\dfrac14$', '1'],
  ['$\\int_0^2 kx\\,dx = 2k = 1$.', '$k = \\frac12$.'])
Q(C, 12, 'Discrete distributions', '$P(X = x) = k$ for $x = 1, 2, 3, 4, 5$. Then $P(X \\ge 4) =$', '$\\dfrac25$', ['$\\dfrac15$', '$\\dfrac35$', '$\\dfrac45$'],
  ['$5k = 1$ → $k = \\frac15$.', '$P(X = 4) + P(X = 5) = \\frac25$.'])
Q(C, 12, 'Cumulative distribution function', '$X$ takes 0, 1, 2, 3 with probabilities 0.1, 0.3, 0.4, 0.2. Then $F(1) = P(X \\le 1) =$', '0.4', ['0.3', '0.8', '0.1'],
  ['$F(1) = P(0) + P(1) = 0.1 + 0.3 = 0.4$.'])
Q(C, 12, 'Probability density function', 'If $f(x) = 3x^2$ for $0 \\le x \\le 1$ is a p.d.f., then $P\\left(X \\le \\frac12\\right) =$', '$\\dfrac18$', ['$\\dfrac14$', '$\\dfrac12$', '$\\dfrac38$'],
  ['$P = \\int_0^{1/2}3x^2dx = \\left[x^3\\right]_0^{1/2}$.', '$= \\frac18$.'])

C = 'Binomial Distribution'
Q(C, 12, 'Binomial probability', 'If $X \\sim B\\left(6, \\frac12\\right)$, then $P(X = 3) =$', '$\\dfrac{5}{16}$', ['$\\dfrac{3}{16}$', '$\\dfrac12$', '$\\dfrac{3}{8}$'],
  ['$P(X = 3) = {}^6C_3\\left(\\frac12\\right)^6 = \\dfrac{20}{64}$.', '$= \\frac{5}{16}$.'])
Q(C, 12, 'Mean and variance', 'The mean and variance of a binomial distribution are 4 and 3. The number of trials $n$ is', '16', ['12', '8', '4'],
  ['$np = 4$, $npq = 3$ → $q = \\frac34$, $p = \\frac14$.', '$n = 4/p = 16$.'])
Q(C, 12, 'Binomial probability', 'A fair coin is tossed 4 times. The probability of getting at least one head is', '$\\dfrac{15}{16}$', ['$\\dfrac{1}{16}$', '$\\dfrac{3}{4}$', '$\\dfrac{1}{2}$'],
  ['$P(\\text{no head}) = \\left(\\frac12\\right)^4 = \\frac{1}{16}$.', '$P(\\text{at least one}) = 1 - \\frac{1}{16} = \\frac{15}{16}$.'])
Q(C, 12, 'Mean and variance', 'The variance of a binomial distribution with $n = 10$ and $p = 0.2$ is', '1.6', ['2', '0.16', '8'],
  ['Variance $= npq = 10\\times0.2\\times0.8 = 1.6$.'])

write('mathematics')   # MindSkyra questions: options and answer positions unchanged

# Real MHT-CET PYQs go to their own file, so adding them never reshuffles the options above
from _bank import ITEMS  # noqa: E402
ITEMS.clear()
import mathematics_pyq  # noqa: E402,F401  (adds its Q(...) items)
write('mathematics_pyq')
