"""Real MHT-CET Mathematics PYQs (2020–2026), each tagged with its exam date and shift.
Question stems from the shift-wise papers on questions.examside.com. Every answer is re-solved by us and
checked with SymPy in verify_maths_pyq.py; solutions are written by MindSkyra. Where the source did not
carry the original options, MindSkyra wrote the four options around the verified answer.
Q(chapter, class, topic, question, correct, [3 wrong], [solution steps], src='MHT-CET <year> · <date> (<M/E>)')
Imported by mathematics.py before write('mathematics')."""
from _bank import Q

# ======================= Std XII · Mathematical Logic =======================
C = 'Mathematical Logic'
Q(C, 12, 'Tautology and contradiction', r'The negation of the statement pattern $(p\wedge\sim q)\rightarrow(p\vee\sim q)$ is',
  'a contradiction', ['a tautology', 'a contingency', r'equivalent to $p\vee q$'],
  [r'If $p\wedge\sim q$ is true then $p$ is true, so $p\vee\sim q$ is true. The implication is never false: it is a tautology.',
   'The negation of a tautology is always false, i.e. a contradiction.'],
  src='MHT-CET 2025 · 5 May (E)')
Q(C, 12, 'Tautology and contradiction', r'The statement pattern $[(p\rightarrow q)\wedge\sim q]\rightarrow r$ is a tautology when $r$ is equivalent to',
  r'$\sim q$', [r'$p\wedge\sim q$', r'$q\vee p$', r'$p\wedge q$'],
  [r'$(p\rightarrow q)\wedge\sim q \equiv (\sim p\vee q)\wedge\sim q \equiv \sim p\wedge\sim q$.',
   r'The implication is a tautology only if $r$ is true whenever $p$ and $q$ are both false.',
   r'Of the options only $\sim q$ is true when $q$ is false; the others are false there.'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 12, 'Negation', r'The negation of the statement pattern $\sim s\vee(\sim r\wedge s)$ is equivalent to',
  r'$s\wedge r$', [r'$s\wedge(r\wedge\sim s)$', r'$s\wedge\sim r$', r'$s\vee(r\vee\sim s)$'],
  [r'$\sim s\vee(\sim r\wedge s) \equiv (\sim s\vee\sim r)\wedge(\sim s\vee s) \equiv \sim s\vee\sim r$.',
   r'Negation: $\sim(\sim s\vee\sim r) \equiv s\wedge r$ (De Morgan).'],
  src='MHT-CET 2023 · 10 May (E)')
Q(C, 12, 'Logical equivalence', r'The logical statement $[\sim(\sim p\vee q)\vee(p\wedge r)]\wedge(\sim q\wedge r)$ is equivalent to',
  r'$(p\wedge r)\wedge\sim q$', [r'$(p\wedge\sim q)\vee r$', r'$\sim p\vee r$', r'$\sim p\wedge r$'],
  [r'$\sim(\sim p\vee q) \equiv p\wedge\sim q$, so the bracket is $(p\wedge\sim q)\vee(p\wedge r) \equiv p\wedge(\sim q\vee r)$.',
   r'Now $p\wedge(\sim q\vee r)\wedge\sim q\wedge r \equiv p\wedge\sim q\wedge r = (p\wedge r)\wedge\sim q$.'],
  src='MHT-CET 2023 · 10 May (M)')
Q(C, 12, 'Negation', r'The negation of the statement pattern $\sim p\vee(q\rightarrow\sim r)$ is',
  r'$p\wedge(q\wedge r)$', [r'$\sim p\wedge(q\wedge r)$', r'$p\vee(q\wedge r)$', r'$p\rightarrow(q\wedge\sim r)$'],
  [r'$\sim[\sim p\vee(q\rightarrow\sim r)] \equiv p\wedge\sim(q\rightarrow\sim r)$.',
   r'$\sim(q\rightarrow\sim r) \equiv q\wedge r$, so the negation is $p\wedge(q\wedge r)$.'],
  src='MHT-CET 2020 · 19 Oct (E)')
Q(C, 12, 'Logical equivalence', r'The statement pattern $p\wedge(q\vee\sim p)$ is equivalent to',
  r'$p\wedge q$', [r'$q\wedge\sim p$', r'$p\vee q$', r'$p\rightarrow q$'],
  [r'Distribute: $p\wedge(q\vee\sim p) \equiv (p\wedge q)\vee(p\wedge\sim p)$.',
   r'$p\wedge\sim p$ is a contradiction (F), so the pattern is $p\wedge q$.'],
  src='MHT-CET 2020 · 19 Oct (E)')
Q(C, 12, 'Algebra of statements', r'The statement pattern $[p\wedge(q\vee r)]\vee[\sim r\wedge\sim q\wedge p]$ is equivalent to',
  r'$p$', [r'$q\vee r$', r'$p\vee r$', r'$q$'],
  [r'Take out $p$: $p\wedge[(q\vee r)\vee(\sim q\wedge\sim r)]$.',
   r'$\sim q\wedge\sim r \equiv \sim(q\vee r)$, so the bracket is $(q\vee r)\vee\sim(q\vee r) \equiv$ T.',
   r'Hence the pattern is $p\wedge$ T $\equiv p$.'],
  src='MHT-CET 2024 · 4 May (M)')
Q(C, 12, 'Truth values', r'If $(p\wedge\sim q)\wedge(p\wedge r)\rightarrow\sim p\vee q$ is false, then the truth values of $p$, $q$ and $r$ are respectively',
  'T, F, T', ['T, T, T', 'F, F, F', 'F, T, F'],
  [r'An implication is false only when the antecedent is T and the consequent is F.',
   r'$(p\wedge\sim q)\wedge(p\wedge r)$ = T needs $p$ = T, $q$ = F, $r$ = T.',
   r'Check: $\sim p\vee q$ = F $\vee$ F = F. So $p, q, r$ = T, F, T.'],
  src='MHT-CET 2024 · 4 May (M)')
Q(C, 12, 'Negation', 'The negation of the statement “The number is an odd number if and only if it is divisible by 3.” is',
  'The number is an odd number but not divisible by 3 or the number is divisible by 3 but not odd.',
  ['The number is not an odd number iff it is not divisible by 3.', 'The number is not an odd number but it is divisible by 3.',
   'The number is not an odd number or is not divisible by 3 but the number is divisible by 3 or odd.'],
  [r'Let $p$: the number is odd, $q$: it is divisible by 3. The statement is $p\leftrightarrow q$.',
   r'$\sim(p\leftrightarrow q) \equiv (p\wedge\sim q)\vee(q\wedge\sim p)$: odd but not divisible by 3, or divisible by 3 but not odd.'],
  src='MHT-CET 2023 · 14 May (M)')

# ======================= Std XII · Matrices =======================
C = 'Matrices'
Q(C, 12, 'Adjoint of a matrix', r'The third element in the second row of adjoint of a matrix $A=[a_{ij}]_{3\times3}$ (where $a_{ij}=2i+j$) is',
  '4', ['2', '-2', '-4'],
  [r'$A=\begin{bmatrix}3&4&5\\5&6&7\\7&8&9\end{bmatrix}$.',
   r'$(\operatorname{adj}A)_{23}$ is the cofactor $A_{32} = (-1)^{3+2}\begin{vmatrix}3&5\\5&7\end{vmatrix} = -(21-25) = 4$.'],
  src='MHT-CET 2025 · 21 Apr (M)')
Q(C, 12, 'Adjoint of a matrix', r'If $A=\begin{bmatrix}1&-2&2\\0&2&-3\\3&-2&4\end{bmatrix}$ then $A(I+\operatorname{adj}A)=$',
  r'$\begin{bmatrix}9&-2&2\\0&10&-3\\3&-2&12\end{bmatrix}$',
  [r'$\begin{bmatrix}8&0&0\\0&8&0\\0&0&8\end{bmatrix}$', r'$\begin{bmatrix}2&-2&2\\0&3&-3\\3&-2&5\end{bmatrix}$', r'$\begin{bmatrix}9&-2&2\\0&10&-3\\3&-2&8\end{bmatrix}$'],
  [r'$A(I+\operatorname{adj}A) = A + A\,\operatorname{adj}A = A + |A|\,I$.',
   r'$|A| = 1(8-6)+2(0+9)+2(0-6) = 2+18-12 = 8$.',
   r'So add 8 to each diagonal element of $A$: $\begin{bmatrix}9&-2&2\\0&10&-3\\3&-2&12\end{bmatrix}$.'],
  src='MHT-CET 2025 · 5 May (E)')
Q(C, 12, 'Inverse of a matrix', r'If $A$ is a matrix of order 2 and $I$ is the identity matrix of order 2 such that $A^2-4A+3I=0$ then $(A+3I)^{-1}=$',
  r'$\dfrac{1}{24}(7I-A)$', [r'$\dfrac{1}{24}(A-7I)$', r'$\dfrac{1}{21}(7I-A)$', r'$\dfrac{1}{24}(A+7I)$'],
  [r'$(A+3I)(A-7I) = A^2-4A-21I = (A^2-4A+3I) - 24I = -24I$.',
   r'So $(A+3I)\cdot\dfrac{7I-A}{24} = I$, i.e. $(A+3I)^{-1} = \dfrac{1}{24}(7I-A)$.'],
  src='MHT-CET 2025 · 26 Apr (E)')
Q(C, 12, 'Inverse of a matrix', r'If $A=\begin{bmatrix}2&1\\7&4\end{bmatrix}$, then $(A^2-5A)^{-1}$ is',
  r'$\dfrac14\begin{bmatrix}-3&1\\7&-1\end{bmatrix}$',
  [r'$\dfrac14\begin{bmatrix}3&-1\\-7&1\end{bmatrix}$', r'$\dfrac14\begin{bmatrix}-3&-1\\-7&-1\end{bmatrix}$', r'$\dfrac13\begin{bmatrix}3&-1\\-7&1\end{bmatrix}$'],
  [r'$A^2 = \begin{bmatrix}11&6\\42&23\end{bmatrix}$, so $A^2-5A = \begin{bmatrix}1&1\\7&3\end{bmatrix}$.',
   r'Its determinant is $3-7=-4$, so the inverse is $\dfrac{1}{-4}\begin{bmatrix}3&-1\\-7&1\end{bmatrix} = \dfrac14\begin{bmatrix}-3&1\\7&-1\end{bmatrix}$.'],
  src='MHT-CET 2024 · 11 May (E)')

# ======================= Std XII · Trigonometric Functions =======================
C = 'Trigonometric Functions'
Q(C, 12, 'Inverse trigonometric functions', r'The principal value of $\sin^{-1}\left(\sin\dfrac{2\pi}{3}\right)$ is',
  r'$\dfrac{\pi}{3}$', [r'$\dfrac{2\pi}{3}$', r'$-\dfrac{2\pi}{3}$', r'$\dfrac{5\pi}{3}$'],
  [r'$\sin\dfrac{2\pi}{3} = \sin\left(\pi-\dfrac{\pi}{3}\right) = \sin\dfrac{\pi}{3}$.',
   r'$\dfrac{\pi}{3}$ lies in the principal range $\left[-\dfrac{\pi}{2},\dfrac{\pi}{2}\right]$, so the value is $\dfrac{\pi}{3}$.'],
  src='MHT-CET 2022 · 11 Aug (E)')
Q(C, 12, 'Inverse trigonometric functions', r'The value of $\tan^{-1}2+\tan^{-1}3$ is',
  r'$\dfrac{3\pi}{4}$', [r'$\dfrac{\pi}{2}$', r'$\dfrac{\pi}{4}$', r'$\dfrac{\pi}{6}$'],
  [r'Since $2\cdot3>1$: $\tan^{-1}2+\tan^{-1}3 = \pi+\tan^{-1}\dfrac{2+3}{1-6} = \pi+\tan^{-1}(-1)$.',
   r'$= \pi-\dfrac{\pi}{4} = \dfrac{3\pi}{4}$.'],
  src='MHT-CET 2021 · 24 Sep (E)')
Q(C, 12, 'Solution of a triangle', r'In a triangle $ABC$, with usual notations, $\dfrac{\cos B+\cos C}{b+c}+\dfrac{\cos A}{a}$ has the value',
  r'$\dfrac{1}{a}$', [r'$\dfrac{1}{b+c}$', r'$\dfrac{1}{b}$', r'$\dfrac{1}{c}$'],
  [r'Projection rule: $b = a\cos C + c\cos A$ and $c = a\cos B + b\cos A$.',
   r'Adding: $b+c = a(\cos B+\cos C) + (b+c)\cos A$, so $\dfrac{\cos B+\cos C}{b+c} = \dfrac{1-\cos A}{a}$.',
   r'Hence the expression $= \dfrac{1-\cos A}{a}+\dfrac{\cos A}{a} = \dfrac{1}{a}$.'],
  src='MHT-CET 2024 · 15 May (E)')
Q(C, 12, 'Sine rule', r'The angles of a triangle are in the ratio $5:1:6$, then ratio of the smallest side to the greatest side is',
  r'$\sqrt3-1:2\sqrt2$', [r'$\sqrt3+1:2\sqrt2$', r'$2\sqrt2:\sqrt3+1$', r'$1:2$'],
  [r'Angles: $75^\circ, 15^\circ, 90^\circ$. By the sine rule sides are in the ratio of the sines.',
   r'Smallest : greatest $= \sin15^\circ:\sin90^\circ = \dfrac{\sqrt3-1}{2\sqrt2}:1 = \sqrt3-1:2\sqrt2$.'],
  src='MHT-CET 2024 · 11 May (E)')
Q(C, 12, 'Area of a triangle', r'In a triangle with one of the angles $120^\circ$, the lengths of the sides form an A.P. If length of the greatest side is 7 m, then the area of the triangle is',
  r'$\dfrac{15\sqrt3}{4}\ \text{m}^2$', [r'$\dfrac{15\sqrt3}{2}\ \text{m}^2$', r'$\dfrac{21\sqrt3}{4}\ \text{m}^2$', r'$\dfrac{35\sqrt3}{4}\ \text{m}^2$'],
  [r'Let the sides be $7-2d,\,7-d,\,7$; the $120^\circ$ angle is opposite 7.',
   r'Cosine rule: $49 = (7-2d)^2+(7-d)^2+(7-2d)(7-d)$ gives $d=2$, so the sides are 3, 5, 7.',
   r'Area $= \tfrac12(3)(5)\sin120^\circ = \dfrac{15\sqrt3}{4}$ m².'],
  src='MHT-CET 2025 · 23 Apr (E)')
Q(C, 12, 'General solution', r'If $\dfrac{1}{6}\sin\theta,\ \cos\theta,\ \tan\theta$ are in G.P., then the general solution of $\theta$ is',
  r'$2n\pi\pm\dfrac{\pi}{3},\ n\in\mathbb Z$', [r'$n\pi\pm\dfrac{\pi}{3},\ n\in\mathbb Z$', r'$2n\pi\pm\dfrac{\pi}{6},\ n\in\mathbb Z$', r'$n\pi+(-1)^n\dfrac{\pi}{3},\ n\in\mathbb Z$'],
  [r'G.P.: $\cos^2\theta = \dfrac16\sin\theta\tan\theta = \dfrac{\sin^2\theta}{6\cos\theta}$, so $6\cos^3\theta = 1-\cos^2\theta$.',
   r'$6c^3+c^2-1 = (2c-1)(3c^2+2c+1) = 0$ gives $\cos\theta = \dfrac12$ (the quadratic has no real root).',
   r'Hence $\theta = 2n\pi\pm\dfrac{\pi}{3}$.'],
  src='MHT-CET 2025 · 22 Apr (E)')
Q(C, 12, 'Number of solutions', r'The number of solutions of $\cos2\theta=\sin\theta$ in $(0,2\pi)$ are',
  '3', ['2', '4', '1'],
  [r'$1-2\sin^2\theta = \sin\theta$, i.e. $(2\sin\theta-1)(\sin\theta+1) = 0$.',
   r'$\sin\theta = \tfrac12$: $\theta = \tfrac{\pi}{6}, \tfrac{5\pi}{6}$; $\sin\theta = -1$: $\theta = \tfrac{3\pi}{2}$. So 3 solutions.'],
  src='MHT-CET 2021 · 21 Sep (E)')
Q(C, 12, 'Number of solutions', r'The equation $e^{\sin x}-e^{-\sin x}=4$ has ______ solutions.',
  'no real', ['2', '4', '3'],
  [r'Put $t = e^{\sin x}>0$: $t-\dfrac1t = 4 \Rightarrow t^2-4t-1 = 0 \Rightarrow t = 2+\sqrt5$.',
   r'Then $\sin x = \ln(2+\sqrt5) \approx 1.44 > 1$, which is impossible. So there is no real solution.'],
  src='MHT-CET 2024 · 15 May (M)')
Q(C, 12, 'Half-angle formulae', r'In $\triangle ABC$, with usual notations, if $\cos\dfrac{B}{2}=\sqrt{\dfrac{c+a}{2a}}$, then $a^2=$',
  r'$b^2+c^2$', [r'$b^2-c^2$', r'$b+c$', r'$b-c$'],
  [r'$\cos^2\dfrac B2 = \dfrac{s(s-b)}{ca} = \dfrac{(a+c)^2-b^2}{4ac}$.',
   r'Equate with $\dfrac{c+a}{2a}$: $(a+c)^2-b^2 = 2c(a+c)$, i.e. $a^2-c^2 = b^2$.',
   r'So $a^2 = b^2+c^2$ (the triangle is right-angled at $A$).'],
  src='MHT-CET 2025 · 23 Apr (M)')

# ======================= Std XII · Pair of Straight Lines =======================
C = 'Pair of Straight Lines'
Q(C, 12, 'Angle bisectors', r'If the equation $3x^2-kxy-3y^2=0$ represents the bisectors of angles between the lines $x^2-3xy-4y^2=0$, then value of $k$ is',
  '-10', ['-6', '6', '10'],
  [r'Bisectors of $ax^2+2hxy+by^2=0$: $\dfrac{x^2-y^2}{a-b} = \dfrac{xy}{h}$. Here $a=1,\ b=-4,\ h=-\tfrac32$.',
   r'$\dfrac{x^2-y^2}{5} = \dfrac{xy}{-3/2} \Rightarrow 3x^2+10xy-3y^2 = 0$.',
   r'Compare with $3x^2-kxy-3y^2=0$: $-k = 10$, so $k=-10$.'],
  src='MHT-CET 2021 · 20 Sep (E)')
Q(C, 12, 'Joint equation', r'The joint equation of pair of lines through the origin and making an equilateral triangle with the line $y=3$ is',
  r'$3x^2-y^2=0$', [r'$x^2+3y^2=0$', r'$x^2-3y^2=0$', r'$3x^2+y^2=0$'],
  [r'The two lines must make $60^\circ$ with the horizontal line $y=3$: slopes $\pm\sqrt3$.',
   r'$y = \sqrt3x$ and $y = -\sqrt3x$; joint equation $(y-\sqrt3x)(y+\sqrt3x) = 0$, i.e. $3x^2-y^2 = 0$.'],
  src='MHT-CET 2021 · 20 Sep (E)')
Q(C, 12, 'Angle bisectors', r'The joint equation of the bisectors of the angle between the lines $2x^2+11xy+3y^2=0$ is',
  r'$11x^2+2xy-11y^2=0$', [r'$11x^2-2xy-11y^2=0$', r'$2x^2+11xy-2y^2=0$', r'$x^2+11xy-y^2=0$'],
  [r'Here $a=2,\ h=\tfrac{11}{2},\ b=3$. Bisectors: $\dfrac{x^2-y^2}{a-b} = \dfrac{xy}{h}$.',
   r'$\dfrac{x^2-y^2}{-1} = \dfrac{2xy}{11} \Rightarrow 11x^2+2xy-11y^2 = 0$.'],
  src='MHT-CET 2025 · 25 Apr (M)')
Q(C, 12, 'Joint equation', r'The joint equation of pair of lines through the origin and making an angle of $\dfrac{\pi}{6}$ with the line $3x+y-6=0$ is',
  r'$13x^2+12xy-3y^2=0$', [r'$13x^2-12xy-3y^2=0$', r'$3x^2+12xy-13y^2=0$', r'$13x^2+12xy+3y^2=0$'],
  [r'Slope of the given line is $-3$. For a line $y=mx$: $\tan\dfrac{\pi}{6} = \left|\dfrac{m+3}{1-3m}\right|$.',
   r'$(1-3m)^2 = 3(m+3)^2 \Rightarrow 3m^2-12m-13 = 0$.',
   r'Put $m = \dfrac yx$: $3y^2-12xy-13x^2 = 0$, i.e. $13x^2+12xy-3y^2 = 0$.'],
  src='MHT-CET 2024 · 9 May (E)')
Q(C, 12, 'Slopes of the lines', r'If $\dfrac{x^2}{a}+\dfrac{2xy}{h}+\dfrac{y^2}{b}=0$ represents a pair of straight lines and slope of one of the lines is twice that of the other, then $ab:h^2$ is',
  '9 : 8', ['8 : 9', '1 : 2', '2 : 1'],
  [r'Coefficients: $A = \tfrac1a,\ H = \tfrac1h,\ B = \tfrac1b$. With slopes $m$ and $2m$: $3m = -\dfrac{2H}{B}$, $2m^2 = \dfrac AB$.',
   r'Eliminating $m$: $2\cdot\dfrac{4H^2}{9B^2} = \dfrac AB \Rightarrow 8H^2 = 9AB$, i.e. $\dfrac{8}{h^2} = \dfrac{9}{ab}$.',
   r'So $ab:h^2 = 9:8$.'],
  src='MHT-CET 2024 · 16 May (M)')
Q(C, 12, 'Parallel lines', r'The distance between the lines represented by the equation $4x^2+4xy+y^2-6x-3y-4=0$ is',
  r'$\sqrt5$', ['5', r'$\dfrac{1}{\sqrt5}$', r'$\dfrac{3}{\sqrt5}$'],
  [r'$(2x+y)^2-3(2x+y)-4 = 0 \Rightarrow (2x+y-4)(2x+y+1) = 0$.',
   r'Distance between $2x+y-4=0$ and $2x+y+1=0$: $\dfrac{|-4-1|}{\sqrt{4+1}} = \dfrac{5}{\sqrt5} = \sqrt5$.'],
  src='MHT-CET 2025 · 20 Apr (M)')

# ======================= Std XII · Line and Plane =======================
C = 'Line and Plane'
Q(C, 12, 'Angle between two lines', r'The angle between the lines $x=y,\ z=0$ and $y=0,\ z=0$ is',
  r'$45^\circ$', [r'$30^\circ$', r'$60^\circ$', r'$90^\circ$'],
  [r'Direction ratios: $x=y,\ z=0$ has $1,1,0$; $y=0,\ z=0$ (the X-axis) has $1,0,0$.',
   r'$\cos\theta = \dfrac{1}{\sqrt2\cdot1} = \dfrac{1}{\sqrt2}$, so $\theta = 45^\circ$.'],
  src='MHT-CET 2025 · 23 Apr (E)')
Q(C, 12, 'Angle between a line and a plane', r'The angle between the line $x=\dfrac{y-1}{2}=\dfrac{z-3}{\lambda}$ and the plane $x+2y+3z=6$ is $\cos^{-1}\sqrt{\dfrac{5}{14}}$, then the value of $\lambda$ is',
  r'$\dfrac23$', [r'$\dfrac43$', r'$\dfrac13$', r'$\dfrac53$'],
  [r'If $\cos\theta = \sqrt{\tfrac{5}{14}}$ then $\sin\theta = \sqrt{\tfrac{9}{14}} = \dfrac{3}{\sqrt{14}}$.',
   r'$\sin\theta = \dfrac{|1+4+3\lambda|}{\sqrt{5+\lambda^2}\sqrt{14}} = \dfrac{3}{\sqrt{14}} \Rightarrow (5+3\lambda)^2 = 9(5+\lambda^2)$.',
   r'$25+30\lambda = 45 \Rightarrow \lambda = \dfrac23$.'],
  src='MHT-CET 2025 · 23 Apr (E)')
Q(C, 12, 'Shortest distance', r'The shortest distance between lines $\bar r=(\hat i+2\hat j-\hat k)+\lambda(2\hat i+\hat j-3\hat k)$ and $\bar r=(2\hat i-\hat j+2\hat k)+\mu(\hat i-\hat j+\hat k)$ is',
  r'$\dfrac{2\sqrt2}{\sqrt{19}}$ units', [r'$\dfrac{4\sqrt2}{19}$ units', r'$\dfrac{3\sqrt2}{\sqrt{19}}$ units', r'$\dfrac{\sqrt2}{\sqrt{19}}$ units'],
  [r'$\bar b_1\times\bar b_2 = (2,1,-3)\times(1,-1,1) = (-2,-5,-3)$, $|\bar b_1\times\bar b_2| = \sqrt{38}$.',
   r'$\bar a_2-\bar a_1 = (1,-3,3)$; $(\bar a_2-\bar a_1)\cdot(\bar b_1\times\bar b_2) = -2+15-9 = 4$.',
   r'Shortest distance $= \dfrac{4}{\sqrt{38}} = \dfrac{2\sqrt2}{\sqrt{19}}$ units.'],
  src='MHT-CET 2024 · 10 May (E)')
Q(C, 12, 'Intersecting lines', r'If the line $\dfrac{x-1}{2}=\dfrac{y+1}{3}=\dfrac{z-1}{4}$ and $\dfrac{x-3}{1}=\dfrac{y-k}{2}=\dfrac{z}{1}$ intersect, then the value of $k$ is',
  r'$\dfrac92$', [r'$\dfrac32$', r'$-\dfrac29$', r'$-\dfrac32$'],
  [r'General points: $(1+2s,\,-1+3s,\,1+4s)$ and $(3+t,\,k+2t,\,t)$.',
   r'From $x$ and $z$: $1+2s = 3+t$ and $1+4s = t$ give $s = -\tfrac32,\ t = -5$.',
   r'From $y$: $-1-\tfrac92 = k-10 \Rightarrow k = \dfrac92$.'],
  src='MHT-CET 2024 · 10 May (E)')
Q(C, 12, 'Equation of a plane', r'The equation of the plane containing the line $\dfrac x1=\dfrac y2=\dfrac z3$ and perpendicular to the plane containing the lines $\dfrac x2=\dfrac y3=\dfrac z1$ and $\dfrac x3=\dfrac y2=\dfrac z1$ is',
  r'$13x-8y+z=0$', [r'$x-13y+z=0$', r'$13x-8y+5z=0$', r'$x+8y-13z=0$'],
  [r'Normal of the second plane: $(2,3,1)\times(3,2,1) = (1,1,-5)$.',
   r'The required plane contains direction $(1,2,3)$ and is perpendicular to that plane, so its normal is $(1,2,3)\times(1,1,-5) = (-13,8,-1)$.',
   r'It passes through the origin: $13x-8y+z = 0$.'],
  src='MHT-CET 2025 · 23 Apr (M)')
Q(C, 12, 'Equation of a plane', r'The Cartesian equation of plane through $A(7,8,6)$ and parallel to the XY plane is',
  r'$z=6$', [r'$z=7$', r'$z=8$', r'$z=4$'],
  [r'A plane parallel to the XY plane has the form $z = c$.', r'It passes through $(7,8,6)$, so $z = 6$.'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 12, 'Distance of a point from a line', r'The distance of the point $(-3,2,3)$ from the line passing through $(4,6,-2)$ and having direction ratios $-1,2,3$ is ______ units.',
  r'$2\sqrt{19}$', [r'$2\sqrt{17}$', r'$4\sqrt{17}$', r'$4\sqrt{19}$'],
  [r'$\overline{AP} = (-7,-4,5)$, $\bar b = (-1,2,3)$, $\overline{AP}\times\bar b = (-22,16,-18)$.',
   r'Distance $= \dfrac{|\overline{AP}\times\bar b|}{|\bar b|} = \dfrac{\sqrt{1064}}{\sqrt{14}} = \sqrt{76} = 2\sqrt{19}$.'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 12, 'Distance of a point from a plane', r'A plane passes through $(1,-2,1)$ and is perpendicular to the planes $2x-2y+z=0$ and $x-y+2z=4$. The distance of the point $(1,2,2)$ from this plane is ______ units.',
  r'$2\sqrt2$', ['1', r'$\sqrt2$', r'$\sqrt3$'],
  [r'Normal: $(2,-2,1)\times(1,-1,2) = (-3,-3,0) \parallel (1,1,0)$. Plane: $x+y+1 = 0$ (through $(1,-2,1)$).',
   r'Distance of $(1,2,2)$: $\dfrac{|1+2+1|}{\sqrt2} = \dfrac{4}{\sqrt2} = 2\sqrt2$.'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 12, 'Shortest distance', r'If the shortest distance between the lines $\dfrac{x-k}{2}=\dfrac{y-4}{3}=\dfrac{z-3}{4}$ and $\dfrac{x-2}{4}=\dfrac{y-4}{6}=\dfrac{z-7}{8}$ is $\dfrac{13}{\sqrt{29}}$, then $k=$',
  '1', ['-1', '2', '-2'],
  [r'The lines are parallel (direction $2,3,4$). Distance $= \dfrac{|(\bar a_2-\bar a_1)\times\bar b|}{|\bar b|}$ with $\bar a_2-\bar a_1 = (2-k,0,4)$.',
   r'$(2-k,0,4)\times(2,3,4) = (-12,\,2k+4,\,6-3k)$; squared length $= 144+(2k+4)^2+(6-3k)^2$.',
   r'Setting $\dfrac{13k^2-20k+196}{29} = \dfrac{169}{29}$ gives $k = 1$ or $k = \tfrac{11}{25}$; of the options, $k = 1$.'],
  src='MHT-CET 2025 · 20 Apr (M)')

# ======================= Std XII · Vectors =======================
C = 'Vectors'
Q(C, 12, 'Section formula', r'The incenter of the triangle $ABC$, whose vertices are $A(0,2,1)$, $B(-2,0,0)$ and $C(-2,0,2)$ is',
  r'$\left(-\dfrac32,\dfrac12,1\right)$', [r'$\left(\dfrac32,-\dfrac12,-1\right)$', r'$\left(-\dfrac43,\dfrac23,1\right)$', r'$(-1,1,1)$'],
  [r'Side lengths: $a = BC = 2,\ b = CA = 3,\ c = AB = 3$.',
   r'Incenter $= \dfrac{a\bar A+b\bar B+c\bar C}{a+b+c} = \dfrac{2(0,2,1)+3(-2,0,0)+3(-2,0,2)}{8} = \left(-\dfrac32,\dfrac12,1\right)$.'],
  src='MHT-CET 2024 · 4 May (E)')
Q(C, 12, 'Scalar triple product', r'Let $\bar v=2\hat i+2\hat j-\hat k$ and $\bar w=\hat i+3\hat k$. If $\bar u$ is a unit vector, then the maximum value of the scalar triple product $[\bar u\ \bar v\ \bar w]$ is',
  r'$\sqrt{89}$', [r'$\sqrt{59}$', '89', r'$\sqrt{29}$'],
  [r'$[\bar u\ \bar v\ \bar w] = \bar u\cdot(\bar v\times\bar w)$ is largest when $\bar u$ is along $\bar v\times\bar w$.',
   r'$\bar v\times\bar w = (6,-7,-2)$, so the maximum is $|\bar v\times\bar w| = \sqrt{36+49+4} = \sqrt{89}$.'],
  src='MHT-CET 2021 · 23 Sep (M)')
Q(C, 12, 'Coplanar vectors', r'The unit vector which is orthogonal to the vector $5\hat i+2\hat j+6\hat k$ and is coplanar with the vectors $2\hat i+\hat j+\hat k$ and $\hat i-\hat j+\hat k$ is',
  r'$\dfrac{3\hat j-\hat k}{\sqrt{10}}$', [r'$\dfrac{3\hat i-\hat k}{\sqrt{10}}$', r'$\dfrac{2\hat i+\hat j+\hat k}{\sqrt6}$', r'$\dfrac{\hat j+3\hat k}{\sqrt{10}}$'],
  [r'Take $\bar r = x(2,1,1)+y(1,-1,1)$. Orthogonal to $(5,2,6)$: $18x+9y = 0 \Rightarrow y = -2x$.',
   r'$\bar r = x[(2,1,1)-2(1,-1,1)] = x(0,3,-1)$; the unit vector is $\dfrac{3\hat j-\hat k}{\sqrt{10}}$.'],
  src='MHT-CET 2024 · 2 May (E)')
Q(C, 12, 'Coplanar vectors', r'The vector $\bar a=\alpha\hat i+2\hat j+\beta\hat k$ lies in the plane of the vectors $\bar b=\hat i+\hat j$ and $\bar c=\hat j+\hat k$ and bisects the angle between $\bar b$ and $\bar c$. Then which one of the following is true?',
  r'$\alpha=1,\ \beta=1$', [r'$\alpha=2,\ \beta=2$', r'$\alpha=1,\ \beta=2$', r'$\alpha=2,\ \beta=1$'],
  [r'The bisector is along $\hat b+\hat c = \dfrac{(1,1,0)+(0,1,1)}{\sqrt2} \parallel (1,2,1)$.',
   r'$(\alpha,2,\beta) = \lambda(1,2,1)$ gives $\lambda = 1$, so $\alpha = \beta = 1$.'],
  src='MHT-CET 2024 · 9 May (E)')
Q(C, 12, 'Scalar triple product', r'If $\bar a=\hat i-\hat k$, $\bar b=x\hat i+\hat j+(1-x)\hat k$ and $\bar c=y\hat i+x\hat j+(1+x-y)\hat k$ then $\bar a\cdot(\bar b\times\bar c)$ depends on',
  r'neither $x$ nor $y$', [r'only $x$', r'only $y$', r'both $x$ and $y$'],
  [r'$\bar a\cdot(\bar b\times\bar c) = \begin{vmatrix}1&0&-1\\x&1&1-x\\y&x&1+x-y\end{vmatrix}$.',
   r'$= 1[(1+x-y)-x(1-x)] - 1[x^2-y] = 1+x-y-x+x^2-x^2+y = 1$, a constant.'],
  src='MHT-CET 2024 · 10 May (M)')

# ======================= Std XII · Linear Programming =======================
C = 'Linear Programming'
Q(C, 12, 'Feasible region', r'The region represented by the inequalities $x\ge6,\ y\ge3,\ 2x+y\ge10,\ x\ge0,\ y\ge0$ is',
  'unbounded', ['origin side of all the inequalities', 'polygon', 'bounded'],
  [r'All the inequalities are of the "$\ge$" type, so the common region extends without limit to the right and upward.',
   'Hence the region is unbounded.'],
  src='MHT-CET 2021 · 24 Sep (E)')
Q(C, 12, 'Feasible region', r'The common region of the solutions of the inequations $x+2y\ge4,\ 2x-y\le6$ and $x,y\ge0$ is',
  'unbounded and non-origin side', ['bounded and origin side', 'unbounded and origin side', 'bounded and non-origin side'],
  [r'$x+2y\ge4$ is the side away from the origin, so the common region does not contain the origin.',
   r'Nothing bounds $y$ from above (e.g. $(0,y)$ works for every $y\ge2$), so the region is unbounded.'],
  src='MHT-CET 2021 · 24 Sep (M)')
Q(C, 12, 'Maximum value', r'The maximum value of the objective function $z=2x+3y$ subject to the constraints $x+y\le5,\ 2x+y\ge4$ and $x\ge0,\ y\ge0$ is',
  '15', ['10', '12', '13'],
  [r'Corner points of the feasible region: $(2,0),\ (5,0),\ (0,5),\ (0,4)$.',
   r'$z$ = 4, 10, 15, 12 respectively, so the maximum is 15 at $(0,5)$.'],
  src='MHT-CET 2021 · 23 Sep (M)')
Q(C, 12, 'Maximum value', r'In L.P.P., the maximum value of objective function $Z=6x+3y$ subject to constraints $x+y\le5,\ x+2y\ge4,\ 4x+y\le12,\ x,y\ge0$ is',
  '22', ['18', '30', '15'],
  [r'Corner points: $(0,2),\ (0,5),\ \left(\tfrac73,\tfrac83\right)$ [from $x+y=5,\ 4x+y=12$], $\left(\tfrac{20}{7},\tfrac47\right)$ [from $x+2y=4,\ 4x+y=12$].',
   r'$Z$ = 6, 15, 22, $\tfrac{132}{7}\approx18.9$. Maximum $Z = 22$.'],
  src='MHT-CET 2025 · 25 Apr (E)')

# ======================= Std XII · Differentiation =======================
C = 'Differentiation'
Q(C, 12, 'Derivative of inverse trigonometric functions', r'If $y=\tan^{-1}\left[\dfrac{4\sin2x}{\cos2x-6\sin^2x}\right]$, then $\dfrac{dy}{dx}$ at $x=0$ is',
  '8', [r'$\dfrac18$', '-8', r'$-\dfrac18$'],
  [r'$\cos2x-6\sin^2x = \cos^2x-7\sin^2x$ and $4\sin2x = 8\sin x\cos x$. Divide both by $\cos^2x$:',
   r'$\dfrac{8\tan x}{1-7\tan^2x} = \dfrac{7\tan x+\tan x}{1-7\tan x\cdot\tan x}$, so near $x=0$, $y = \tan^{-1}(7\tan x)+\tan^{-1}(\tan x)$.',
   r'$\dfrac{dy}{dx} = \dfrac{7\sec^2x}{1+49\tan^2x}+1$; at $x=0$ this is $7+1 = 8$.'],
  src='MHT-CET 2025 · 23 Apr (M)')
Q(C, 12, 'Derivative of inverse trigonometric functions', r'If $y=\tan^{-1}\left(\dfrac{12x-64x^3}{1-48x^2}\right)$, then $\dfrac{dy}{dx}=$',
  r'$\dfrac{12}{1+16x^2}$', [r'$\dfrac{3}{1+16x^2}$', r'$\dfrac{4}{1+16x^2}$', r'$\dfrac{12}{1+4x^2}$'],
  [r'Put $4x = \tan\theta$: $\dfrac{3\tan\theta-\tan^3\theta}{1-3\tan^2\theta} = \tan3\theta$, so $y = 3\theta = 3\tan^{-1}4x$.',
   r'$\dfrac{dy}{dx} = 3\cdot\dfrac{4}{1+16x^2} = \dfrac{12}{1+16x^2}$.'],
  src='MHT-CET 2025 · 25 Apr (E)')
Q(C, 12, 'Approximation', r'The approximate value of $\sqrt[3]{0.026}$ is',
  '0.2963', ['0.2762', '0.2632', '0.2692'],
  [r'$f(x) = x^{1/3}$, $a = 0.027$, $h = -0.001$: $f(a) = 0.3$, $f^{\prime}(a) = \dfrac{1}{3(0.09)} = 3.7037$.',
   r'$f(a+h) \approx 0.3 - 0.001\times3.7037 = 0.2963$.'],
  src='MHT-CET 2024 · 2 May (E)')
Q(C, 12, 'Derivative at a point', r'If $y=\sqrt{\dfrac{1-\sin^{-1}x}{1+\sin^{-1}x}}$, then $\dfrac{dy}{dx}$ at $x=0$ is',
  '-1', ['1', '2', '-2'],
  [r'Let $u = \sin^{-1}x$: $y = \sqrt{\dfrac{1-u}{1+u}}$, $\dfrac{dy}{du} = \dfrac12\sqrt{\dfrac{1+u}{1-u}}\cdot\dfrac{-2}{(1+u)^2}$.',
   r'At $x=0$: $u=0$, $\dfrac{dy}{du} = -1$ and $\dfrac{du}{dx} = 1$, so $\dfrac{dy}{dx} = -1$.'],
  src='MHT-CET 2024 · 2 May (M)')
Q(C, 12, 'Implicit differentiation', r'If $x\cdot\log_e(\log_e x)-x^2+y^2=4\ (y>0)$, then $\dfrac{dy}{dx}$ at $x=e$ is',
  r'$\dfrac{2e-1}{2\sqrt{4+e^2}}$', [r'$\dfrac{e}{\sqrt{4+e^2}}$', r'$\dfrac{1+2e}{\sqrt{4+e^2}}$', r'$\dfrac{2e+1}{2\sqrt{4+e^2}}$'],
  [r'Differentiate: $\log(\log x)+\dfrac{1}{\log x}-2x+2y\dfrac{dy}{dx} = 0$.',
   r'At $x=e$: $\log(\log e) = 0$, so $y^2 = 4+e^2$ and $0+1-2e+2\sqrt{4+e^2}\,\dfrac{dy}{dx} = 0$.',
   r'$\dfrac{dy}{dx} = \dfrac{2e-1}{2\sqrt{4+e^2}}$.'],
  src='MHT-CET 2025 · 5 May (E)')
Q(C, 12, 'Higher order derivatives', r'If $y=ax^{n+1}+bx^{-n}$, then $x^2\dfrac{d^2y}{dx^2}=$',
  r'$n(n+1)y$', [r'$ny$', r'$(n+1)y$', r'$n(n-1)y$'],
  [r'$y^{\prime\prime} = a(n+1)n\,x^{n-1}+b(-n)(-n-1)x^{-n-2}$.',
   r'$x^2y^{\prime\prime} = n(n+1)\left(ax^{n+1}+bx^{-n}\right) = n(n+1)y$.'],
  src='MHT-CET 2024 · 10 May (M)')
Q(C, 12, 'Derivative of a quotient', r'If $y=\dfrac{x^{2/3}-x^{-1/3}}{x^{2/3}+x^{-1/3}},\ x\ne0$, then $(x+1)^2\dfrac{dy}{dx}=$',
  '2', ['1', '-2', r'$x$'],
  [r'Multiply numerator and denominator by $x^{1/3}$: $y = \dfrac{x-1}{x+1}$.',
   r'$\dfrac{dy}{dx} = \dfrac{(x+1)-(x-1)}{(x+1)^2} = \dfrac{2}{(x+1)^2}$, so $(x+1)^2\dfrac{dy}{dx} = 2$.'],
  src='MHT-CET 2024 · 15 May (E)')
Q(C, 12, 'Implicit differentiation', r'If $x=e^{\tan^{-1}\left(\frac{y-x^2}{x^2}\right)}$, then $\dfrac{dy}{dx}$ at $x=1$ is',
  '3', ['1', '2', '4'],
  [r'$\tan^{-1}\dfrac{y-x^2}{x^2} = \log x \Rightarrow y = x^2\left[1+\tan(\log x)\right]$.',
   r'$\dfrac{dy}{dx} = 2x[1+\tan(\log x)]+x^2\sec^2(\log x)\cdot\dfrac1x$; at $x=1$: $2(1)+1 = 3$.'],
  src='MHT-CET 2025 · 23 Apr (E)')

# ======================= Std XII · Differential Equations =======================
C = 'Differential Equations'
Q(C, 12, 'Linear differential equation', r'If $y=y(x)$ is the solution of the differential equation $x\dfrac{dy}{dx}+2y=x^2$ satisfying $y(1)=1$, then the value of $y\left(\dfrac12\right)$ is',
  r'$\dfrac{49}{16}$', [r'$\dfrac{7}{64}$', r'$\dfrac14$', r'$\dfrac{13}{6}$'],
  [r'$\dfrac{dy}{dx}+\dfrac2xy = x$; I.F. $= x^2$: $\dfrac{d}{dx}(x^2y) = x^3 \Rightarrow x^2y = \dfrac{x^4}{4}+c$.',
   r'$y(1)=1$ gives $c = \tfrac34$. At $x = \tfrac12$: $\tfrac14y = \tfrac{1}{64}+\tfrac34 \Rightarrow y = \dfrac{49}{16}$.'],
  src='MHT-CET 2024 · 9 May (M)')
Q(C, 12, 'Variables separable', r'The general solution of the differential equation $\dfrac1x\dfrac{dy}{dx}=\tan^{-1}x$ is',
  r'$y=\dfrac{x^2\tan^{-1}x}{2}-\dfrac12\left(x-\tan^{-1}x\right)+c$',
  [r'$y=\dfrac{x^2\tan^{-1}x}{2}+\dfrac12\left(x-\tan^{-1}x\right)+c$', r'$y=x^2\tan^{-1}x-\left(x-\tan^{-1}x\right)+c$', r'$y=\dfrac{x^2\tan^{-1}x}{2}-\dfrac12\left(x+\tan^{-1}x\right)+c$'],
  [r'$y = \displaystyle\int x\tan^{-1}x\,dx = \dfrac{x^2}{2}\tan^{-1}x-\displaystyle\int\dfrac{x^2}{2(1+x^2)}dx$ (by parts).',
   r'$\displaystyle\int\dfrac{x^2}{1+x^2}dx = x-\tan^{-1}x$, so $y = \dfrac{x^2\tan^{-1}x}{2}-\dfrac12(x-\tan^{-1}x)+c$.'],
  src='MHT-CET 2024 · 4 May (E)')
Q(C, 12, 'Order and degree', r'The order and degree of differential equation of all tangent lines to the parabola $x^2=4y$ is respectively',
  '1, 2', ['2, 2', '3, 1', '2, 1'],
  [r'Tangents to $x^2 = 4y$: $y = mx-m^2$ (one parameter $m$). Here $m = \dfrac{dy}{dx}$.',
   r'So $y = x\dfrac{dy}{dx}-\left(\dfrac{dy}{dx}\right)^2$: order 1, degree 2.'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 12, 'Variables separable', r'If $y=y(x)$ satisfies $\left(\dfrac{2+\sin x}{1+y}\right)\dfrac{dy}{dx}=-\cos x$ such that $y(0)=2$, then $y\left(\dfrac{\pi}{2}\right)$ is equal to',
  '1', ['2', r'$\dfrac13$', '0'],
  [r'$\dfrac{dy}{1+y} = -\dfrac{\cos x}{2+\sin x}dx \Rightarrow \log(1+y) = -\log(2+\sin x)+c$, i.e. $(1+y)(2+\sin x) = k$.',
   r'$y(0) = 2$: $k = 3\cdot2 = 6$. At $x = \tfrac{\pi}{2}$: $(1+y)\cdot3 = 6 \Rightarrow y = 1$.'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 12, 'Particular solution', r'The solution of the differential equation $x\dfrac{d^2y}{dx^2}=1$ at $x=y=1$ with $\dfrac{dy}{dx}=0$ at $x=1$, is',
  r'$y=x\log x-x+2$', [r'$y=x\log x+x+2$', r'$x=x\log x+2$', r'$x\log x-x=y$'],
  [r'$\dfrac{d^2y}{dx^2} = \dfrac1x \Rightarrow \dfrac{dy}{dx} = \log x+c_1$; $\dfrac{dy}{dx}=0$ at $x=1$ gives $c_1 = 0$.',
   r'$y = x\log x-x+c_2$; $y(1) = 1$ gives $c_2 = 2$. So $y = x\log x-x+2$.'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 12, 'Linear differential equation', r'The equation of the curve passing through origin and satisfying $(1+x^2)\dfrac{dy}{dx}+2xy=4x^2$ is',
  r'$3(1+x^2)y=4x^3$', [r'$(1+x^2)y=4x^3$', r'$3(1+x^2)y=2x^3$', r'$3(1+x^2)y=4x^2$'],
  [r'The left side is $\dfrac{d}{dx}\left[(1+x^2)y\right]$, so $(1+x^2)y = \dfrac{4x^3}{3}+c$.',
   r'Through the origin: $c = 0$. Hence $3(1+x^2)y = 4x^3$.'],
  src='MHT-CET 2025 · 25 Apr (E)')
Q(C, 12, 'Order and degree', r'The order of the differential equation whose general solution is given by $y=(C_1+C_2)\sin(x+C_3)-C_4e^x+C_5$ (where $C_1,\dots,C_5$ are arbitrary constants) is',
  '4', ['5', '3', '2'],
  [r'$C_1+C_2$ is a single constant $A$, and $A\sin(x+C_3) = P\sin x+Q\cos x$ with two independent constants.',
   r'So $y = P\sin x+Q\cos x-C_4e^x+C_5$ has 4 essential arbitrary constants; the order is 4.'],
  src='MHT-CET 2025 · 25 Apr (E)')
Q(C, 12, 'Homogeneous differential equation', r'For the differential equation $(x^2+y^2)\,dy=xy\,dx$, it is given that $y(1)=1$ and $y(x_0)=e$, then the value of $x_0$ is',
  r'$\sqrt3\,e$', [r'$\sqrt2\,e$', r'$\dfrac{e}{\sqrt3}$', r'$\sqrt{2e^2-1}$'],
  [r'$\dfrac{dx}{dy} = \dfrac xy+\dfrac yx$. Put $x = vy$: $y\dfrac{dv}{dy} = \dfrac1v \Rightarrow \dfrac{v^2}{2} = \log y+c$.',
   r'$y(1)=1$: $c = \tfrac12$, so $x^2 = y^2(2\log y+1)$.',
   r'At $y = e$: $x_0^2 = 3e^2 \Rightarrow x_0 = \sqrt3\,e$.'],
  src='MHT-CET 2026 · 17 Apr (M)')

# ======================= Std XII · Applications of Derivatives =======================
C = 'Applications of Derivatives'
Q(C, 12, "Rolle's theorem", r"If Rolle's theorem holds for the function $f(x)=x^3+bx^2+ax+5$ on $[1,3]$ with $c=2+\dfrac{1}{\sqrt3}$, then the values of $a$ and $b$ respectively are",
  '11, -6', ['-11, -6', '11, 6', '6, 11'],
  [r'$f(1)=f(3)$: $6+a+b = 32+3a+9b \Rightarrow a+4b = -13$.',
   r'$f^{\prime}(c) = 3c^2+2bc+a = 0$ at $c = 2+\tfrac{1}{\sqrt3}$: with $b=-6$, $3c^2-12c+a = 0$ has roots $2\pm\tfrac{1}{\sqrt3}$ when $a = 11$.',
   r'Check: $a+4b = 11-24 = -13$. So $a = 11,\ b = -6$.'],
  src='MHT-CET 2024 · 2 May (M)')
Q(C, 12, "Rolle's theorem", r"Value of $c$ satisfying the conditions and conclusions of Rolle's theorem for the function $f(x)=x\sqrt{x+6},\ x\in[-6,0]$ is",
  '-4', ['4', '3', '-3'],
  [r'$f(-6) = f(0) = 0$. $f^{\prime}(x) = \sqrt{x+6}+\dfrac{x}{2\sqrt{x+6}} = \dfrac{3x+12}{2\sqrt{x+6}}$.',
   r'$f^{\prime}(c) = 0 \Rightarrow c = -4 \in (-6,0)$.'],
  src='MHT-CET 2023 · 11 May (M)')
Q(C, 12, 'Mean value theorem', r'The value of $c$ for the function $f(x)=\log x$ on $[1,e]$ if LMVT can be applied, is',
  r'$e-1$', [r'$\dfrac{e+1}{2}$', r'$\dfrac{e}{2}$', r'$\dfrac{1}{e-1}$'],
  [r'$f^{\prime}(c) = \dfrac{f(e)-f(1)}{e-1} = \dfrac{1}{e-1}$.', r'$\dfrac1c = \dfrac{1}{e-1} \Rightarrow c = e-1 \in (1,e)$.'],
  src='MHT-CET 2023 · 10 May (E)')
Q(C, 12, "Rolle's theorem", r"If the function $f(x)=x(x+3)e^{-x/2}$ satisfies all the conditions of Rolle's theorem in $[-3,0]$, then $c$ is",
  '-2', ['-1', r'$-\dfrac32$', '3'],
  [r'$f^{\prime}(x) = e^{-x/2}\left[(2x+3)-\dfrac{x(x+3)}{2}\right] = -\dfrac{e^{-x/2}}{2}(x^2-x-6)$.',
   r'$x^2-x-6 = (x-3)(x+2) = 0$; the root in $(-3,0)$ is $c = -2$.'],
  src='MHT-CET 2025 · 21 Apr (M)')
Q(C, 12, 'Maxima and minima', r'The function $x^5-5x^4+5x^3-10$ has a maximum, when $x$ is equal to',
  '1', ['3', '0', '2'],
  [r'$f^{\prime}(x) = 5x^4-20x^3+15x^2 = 5x^2(x-1)(x-3)$.',
   r'$f^{\prime}$ changes from + to − at $x=1$ (maximum), from − to + at $x=3$ (minimum), and does not change sign at $x=0$.'],
  src='MHT-CET 2025 · 21 Apr (M)')
Q(C, 12, "Rolle's theorem", r"If Rolle's theorem holds for the function $x^3+ax^2+bx,\ 1\le x\le2$ at the point $\dfrac43$, then the values of $a$ and $b$ are respectively",
  '-5, 8', ['5, -8', '-5, -8', '8, -5'],
  [r'$f(1) = f(2)$: $1+a+b = 8+4a+2b \Rightarrow 3a+b = -7$.',
   r'$f^{\prime}\left(\tfrac43\right) = 0$: $\tfrac{16}{3}+\tfrac{8a}{3}+b = 0 \Rightarrow 8a+3b = -16$.',
   r'Solving: $a = -5,\ b = 8$.'],
  src='MHT-CET 2025 · 25 Apr (M)')
Q(C, 12, 'Tangents and normals', r'The sum of abscissa of the points on the curve $y=x^3-3x^2+x-2$ at which the tangent is parallel to the line $y=x$ is ___',
  '2', ['0', '3', '-2'],
  [r'Slope of tangent $= 3x^2-6x+1$. Parallel to $y=x$: $3x^2-6x+1 = 1 \Rightarrow 3x(x-2) = 0$.',
   r'$x = 0$ or $x = 2$; sum of abscissae $= 2$.'],
  src='MHT-CET 2026 · 12 May (M)')
Q(C, 12, 'Tangents and normals', r'The minimum value of the slope of the tangent to curve $y=x^3-3x^2+2x+93$ is',
  '-1', ['2', '-3', '0'],
  [r'Slope $m(x) = 3x^2-6x+2 = 3(x-1)^2-1$.', r'Its least value is $-1$ (at $x=1$).'],
  src='MHT-CET 2025 · 5 May (E)')

# ======================= Std XII · Indefinite Integration =======================
C = 'Indefinite Integration'
Q(C, 12, 'Integration of trigonometric functions', r'$\displaystyle\int\dfrac{dx}{\cos x(1+\cos x)}=$',
  r'$\log(\sec x+\tan x)-\tan\left(\dfrac x2\right)+c$', [r'$\log(\sec x+\tan x)+2\tan\left(\dfrac x2\right)+c$', r'$\log(\sec x+\tan x)-2\tan\left(\dfrac x2\right)+c$', r'$\log(\sec x+\tan x)+\tan\left(\dfrac x2\right)+c$'],
  [r'Partial fractions in $\cos x$: $\dfrac{1}{\cos x(1+\cos x)} = \sec x-\dfrac{1}{1+\cos x} = \sec x-\tfrac12\sec^2\tfrac x2$.',
   r'Integrate: $\log(\sec x+\tan x)-\tan\tfrac x2+c$.'],
  src='MHT-CET 2025 · 5 May (E)')
Q(C, 12, 'Integration by substitution', r'$\displaystyle\int\dfrac{dx}{(x+a)^{\frac97}(x-b)^{\frac57}}=$',
  r'$\dfrac{7}{2(a+b)}\left(\dfrac{x-b}{x+a}\right)^{\frac27}+c$', [r'$\dfrac{7}{a+b}\left(\dfrac{x-b}{x+a}\right)^{\frac97}+c$', r'$\dfrac{7}{a+b}\left(\dfrac{x-b}{x+a}\right)^{\frac57}+c$', r'$\dfrac{7}{a+b}\left(\dfrac{x-b}{x+a}\right)^{\frac17}+c$'],
  [r'Write the integrand as $\dfrac{1}{(x+a)^2}\left(\dfrac{x-b}{x+a}\right)^{-5/7}$ and put $t = \dfrac{x-b}{x+a}$, $dt = \dfrac{a+b}{(x+a)^2}dx$.',
   r'$\dfrac{1}{a+b}\displaystyle\int t^{-5/7}dt = \dfrac{1}{a+b}\cdot\dfrac72t^{2/7}+c = \dfrac{7}{2(a+b)}\left(\dfrac{x-b}{x+a}\right)^{2/7}+c$.'],
  src='MHT-CET 2025 · 25 Apr (E)')
Q(C, 12, 'Integration by substitution', r'$\displaystyle\int\dfrac{dx}{e^x-1}=$',
  r'$\log\left(e^x-1\right)-x+c$', [r'$\log\left(e^x-1\right)+x+c$', r'$x-\log\left(e^x-1\right)+c$', r'$\log\left(e^x-1\right)-xe^x+c$'],
  [r'$\dfrac{1}{e^x-1} = \dfrac{e^{-x}}{1-e^{-x}}$; with $t = 1-e^{-x}$, $dt = e^{-x}dx$: $\displaystyle\int\dfrac{dt}{t} = \log(1-e^{-x})$.',
   r'$\log(1-e^{-x}) = \log\dfrac{e^x-1}{e^x} = \log(e^x-1)-x$.'],
  src='MHT-CET 2025 · 23 Apr (M)')
Q(C, 12, 'Integration by substitution', r'$\displaystyle\int\dfrac{dx}{\sqrt x+x}=$',
  r'$2\log(1+\sqrt x)+c$', [r'$\log\sqrt x+c$', r'$\log(\sqrt x+x)+c$', r'$\log(1+\sqrt x)+c$'],
  [r'$\sqrt x+x = \sqrt x(1+\sqrt x)$. Put $t = 1+\sqrt x$, $dt = \dfrac{dx}{2\sqrt x}$.',
   r'$\displaystyle\int\dfrac{2\,dt}{t} = 2\log(1+\sqrt x)+c$.'],
  src='MHT-CET 2025 · 23 Apr (M)')
Q(C, 12, 'Integration by parts', r'$\displaystyle\int x^2\cos x\,dx=$',
  r'$x^2\sin x+2x\cos x-2\sin x+c$', [r'$x^2\sin x-2x\cos x-2\sin x+c$', r'$x^2\sin x-2x\cos x+2\sin x+c$', r'$x^2\sin x+2x\cos x+2\sin x+c$'],
  [r'By parts: $x^2\sin x-\displaystyle\int2x\sin x\,dx$.',
   r'$\displaystyle\int2x\sin x\,dx = -2x\cos x+2\sin x$, so the answer is $x^2\sin x+2x\cos x-2\sin x+c$.'],
  src='MHT-CET 2025 · 26 Apr (E)')
Q(C, 12, r'Integral of the form e^x[f(x)+f′(x)]', r'$\displaystyle\int e^x\left(\dfrac{1+\sin x}{1+\cos x}\right)dx=$',
  r'$e^x\tan\dfrac x2+c$', [r'$e^x\cot\dfrac x2+c$', r'$e^x\cos\dfrac x2+c$', r'$e^x\sin\dfrac x2+c$'],
  [r'$\dfrac{1+\sin x}{1+\cos x} = \dfrac{1+2\sin\frac x2\cos\frac x2}{2\cos^2\frac x2} = \tfrac12\sec^2\tfrac x2+\tan\tfrac x2$.',
   r'This is $f+f^{\prime}$ with $f = \tan\tfrac x2$, so the integral is $e^x\tan\tfrac x2+c$.'],
  src='MHT-CET 2021 · 24 Sep (E)')
Q(C, 12, 'Integration by substitution', r'$\displaystyle\int\dfrac{dx}{e^x+e^{-x}+2}=$',
  r'$\dfrac{-1}{e^x+1}+c$', [r'$\dfrac{1}{e^{2x}+1}+c$', r'$\dfrac{1}{e^x}+c$', r'$\dfrac{-1}{e^x}+c$'],
  [r'Multiply by $e^x$: $\displaystyle\int\dfrac{e^x\,dx}{(e^x+1)^2}$. Put $t = e^x+1$.',
   r'$\displaystyle\int\dfrac{dt}{t^2} = -\dfrac1t+c = \dfrac{-1}{e^x+1}+c$.'],
  src='MHT-CET 2021 · 24 Sep (E)')
Q(C, 12, 'Integration of trigonometric functions', r'If $\displaystyle\int\dfrac{\sin x}{\sin(x-\alpha)}dx=Ax+B\log\sin(x-\alpha)+c$, then the value of $A$ and $B$ are respectively (where $c$ is a constant of integration)',
  r'$\cos\alpha,\ \sin\alpha$', [r'$\sin\alpha,\ \cos\alpha$', r'$-\cos\alpha,\ \sin\alpha$', r'$\cos\alpha,\ -\sin\alpha$'],
  [r'$\sin x = \sin[(x-\alpha)+\alpha] = \sin(x-\alpha)\cos\alpha+\cos(x-\alpha)\sin\alpha$.',
   r'So the integrand is $\cos\alpha+\sin\alpha\cot(x-\alpha)$; integrating: $x\cos\alpha+\sin\alpha\log\sin(x-\alpha)+c$.'],
  src='MHT-CET 2021 · 23 Sep (M)')
Q(C, 12, 'Integration by partial fractions', r'$\displaystyle\int\left(\dfrac{x-3}{x^2+9}\right)^2dx=$',
  r'$\dfrac13\tan^{-1}\left(\dfrac x3\right)+\dfrac{3}{x^2+9}+c$', [r'$\dfrac13\tan^{-1}\left(\dfrac x3\right)-\dfrac{3}{x^2+9}+c$', r'$\tan^{-1}\left(\dfrac x3\right)+\dfrac{3}{x^2+9}+c$', r'$\dfrac13\tan^{-1}\left(\dfrac x3\right)+\dfrac{6}{x^2+9}+c$'],
  [r'$(x-3)^2 = (x^2+9)-6x$, so the integrand is $\dfrac{1}{x^2+9}-\dfrac{6x}{(x^2+9)^2}$.',
   r'$\displaystyle\int\dfrac{dx}{x^2+9} = \tfrac13\tan^{-1}\tfrac x3$ and $\displaystyle\int\dfrac{6x\,dx}{(x^2+9)^2} = -\dfrac{3}{x^2+9}$.',
   r'Answer: $\tfrac13\tan^{-1}\tfrac x3+\dfrac{3}{x^2+9}+c$.'],
  src='MHT-CET 2025 · 23 Apr (M)')

# ======================= Std XII · Definite Integration =======================
C = 'Definite Integration'
Q(C, 12, 'Integrals with modulus', r'$\displaystyle\int_0^{\pi/2}|\sin x-\cos x|\,dx$ has the value',
  r'$2(\sqrt2-1)$', [r'$\sqrt2-1$', r'$2\sqrt2$', '0'],
  [r'$\cos x>\sin x$ on $\left(0,\tfrac{\pi}{4}\right)$ and $\sin x>\cos x$ on $\left(\tfrac{\pi}{4},\tfrac{\pi}{2}\right)$.',
   r'$\displaystyle\int_0^{\pi/4}(\cos x-\sin x)dx+\int_{\pi/4}^{\pi/2}(\sin x-\cos x)dx = (\sqrt2-1)+(\sqrt2-1) = 2(\sqrt2-1)$.'],
  src='MHT-CET 2024 · 10 May (M)')
Q(C, 12, 'Properties of definite integrals', r'$\displaystyle\int_0^{\frac{\pi}{2}}\dfrac{300\sin x+100\cos x}{\sin x+\cos x}dx=\ldots$',
  r'$100\pi$', [r'$200\pi$', r'$50\pi$', r'$150\pi$'],
  [r'Using $\displaystyle\int_0^a f(x)dx = \int_0^a f(a-x)dx$: $I = \displaystyle\int_0^{\pi/2}\dfrac{300\cos x+100\sin x}{\cos x+\sin x}dx$.',
   r'Adding the two forms: $2I = \displaystyle\int_0^{\pi/2}400\,dx = 200\pi$, so $I = 100\pi$.'],
  src='MHT-CET 2025 · 26 Apr (E)')
Q(C, 12, 'Properties of definite integrals', r'If $\displaystyle\int_{-\pi/2}^{\pi/2}(\sin^2x+\sin^3x)\,dx=k$, then the value of $k$ is',
  r'$\dfrac{\pi}{2}$', [r'$\pi$', '0', r'$\dfrac{\pi}{4}$'],
  [r'$\sin^3x$ is odd, so its integral over $\left[-\tfrac{\pi}{2},\tfrac{\pi}{2}\right]$ is 0.',
   r'$\displaystyle\int_{-\pi/2}^{\pi/2}\sin^2x\,dx = 2\int_0^{\pi/2}\sin^2x\,dx = 2\cdot\dfrac{\pi}{4} = \dfrac{\pi}{2}$.'],
  src='MHT-CET 2026 · 15 Apr (M)')
Q(C, 12, 'Properties of definite integrals', r'$\displaystyle\int_1^3\dfrac{\log x^2}{\log\left(16x^2-8x^3+x^4\right)}dx=$',
  '1', ['2', r'$\log3$', r'$\dfrac12$'],
  [r'$16x^2-8x^3+x^4 = x^2(4-x)^2$, so $I = \displaystyle\int_1^3\dfrac{\log x^2}{\log x^2+\log(4-x)^2}dx$.',
   r'Replace $x$ by $1+3-x = 4-x$: $I = \displaystyle\int_1^3\dfrac{\log(4-x)^2}{\log(4-x)^2+\log x^2}dx$.',
   r'Adding: $2I = \displaystyle\int_1^3dx = 2$, so $I = 1$.'],
  src='MHT-CET 2025 · 25 Apr (M)')

# ======================= Std XII · Application of Definite Integration =======================
C = 'Application of Definite Integration'
Q(C, 12, 'Area bounded by a curve and a line', r'The area of the region bounded by the parabola $y^2=27x$ and the line $x=1$ is ________ sq. units.',
  r'$4\sqrt3$', [r'$2\sqrt3$', r'$6\sqrt3$', r'$3\sqrt3$'],
  [r'By symmetry about the X-axis: Area $= 2\displaystyle\int_0^1\sqrt{27x}\,dx = 2\cdot3\sqrt3\cdot\dfrac23$.', r'$= 4\sqrt3$ sq. units.'],
  src='MHT-CET 2025 · 5 May (E)')
Q(C, 12, 'Area between two curves', r'The area of the region bounded by the parabola $x^2=y$ and the line $y=x$ is',
  r'$\dfrac16$ sq. units', [r'$\dfrac12$ sq. units', r'$\dfrac13$ sq. units', r'$\dfrac23$ sq. units'],
  [r'The curves meet where $x^2 = x$: $x = 0, 1$. On $(0,1)$ the line is above the parabola.',
   r'Area $= \displaystyle\int_0^1(x-x^2)dx = \dfrac12-\dfrac13 = \dfrac16$.'],
  src='MHT-CET 2021 · 20 Sep (M)')
Q(C, 12, 'Area between two curves', r'The area of the region, bounded by the parabola $y=x^2+2$ and the lines $y=x$, $x=0$ and $x=3$, is',
  r'$\dfrac{21}{2}$ sq. units', [r'$\dfrac{15}{2}$ sq. units', r'$\dfrac{27}{2}$ sq. units', '9 sq. units'],
  [r'$x^2+2>x$ for all $x$, so Area $= \displaystyle\int_0^3(x^2+2-x)\,dx$.', r'$= 9+6-\dfrac92 = \dfrac{21}{2}$.'],
  src='MHT-CET 2024 · 3 May (E)')
Q(C, 12, 'Area bounded by a curve and an axis', r'The area bounded by the curve $y=4x-x^2$ and X-axis in square units, is ______',
  r'$\dfrac{32}{3}$', [r'$\dfrac{16}{3}$', r'$\dfrac{64}{3}$', '8'],
  [r'The curve meets the X-axis at $x = 0$ and $x = 4$ and is above it in between.',
   r'Area $= \displaystyle\int_0^4(4x-x^2)dx = 32-\dfrac{64}{3} = \dfrac{32}{3}$.'],
  src='MHT-CET 2025 · 25 Apr (E)')
Q(C, 12, 'Area between two curves', r'The area bounded by the parabolas $y=9x^2$, $y=\dfrac{x^2}{16}$ and the line $y=1$ is',
  r'$\dfrac{44}{9}$ sq. units', [r'$\dfrac{22}{9}$ sq. units', r'$\dfrac{11}{3}$ sq. units', r'$\dfrac{88}{9}$ sq. units'],
  [r'In terms of $y$: $x = \dfrac{\sqrt y}{3}$ (inner parabola) and $x = 4\sqrt y$ (outer). Width on each side $= \dfrac{11}{3}\sqrt y$.',
   r'Area $= 2\displaystyle\int_0^1\dfrac{11}{3}\sqrt y\,dy = 2\cdot\dfrac{11}{3}\cdot\dfrac23 = \dfrac{44}{9}$.'],
  src='MHT-CET 2025 · 25 Apr (M)')

# ======================= Std XII · Probability Distributions =======================
C = 'Probability Distributions'
TBL1 = (r'$\begin{array}{|c|c|c|c|c|c|c|c|c|}\hline X=x&1&2&3&4&5&6&7&8\\\hline P(X=x)&0.15&0.23&0.12&0.20&0.08&0.10&0.05&0.07\\\hline\end{array}$')
Q(C, 12, 'Probability mass function', 'A random variable $X$ has the probability distribution ' + TBL1 + r' For the events $E=\{X$ is a prime number$\}$ and $F=\{X<5\}$, $P(E\cup F)$ is',
  '0.83', ['0.63', '0.75', '0.90'],
  [r'$E = \{2,3,5,7\}$, $F = \{1,2,3,4\}$, so $E\cup F = \{1,2,3,4,5,7\}$.',
   r'$P(E\cup F) = 0.15+0.23+0.12+0.20+0.08+0.05 = 0.83$.'],
  src='MHT-CET 2023 · 13 May (E)')
Q(C, 12, 'Probability mass function', r'A random variable $X$ has the following probability distribution $\begin{array}{|c|c|c|c|}\hline X=x&0&1&2\\\hline P(X=x)&4k-10k^2&5k-1&3k^3\\\hline\end{array}$ then $P(X<2)$ is',
  r'$\dfrac89$', [r'$\dfrac29$', r'$\dfrac59$', r'$\dfrac13$'],
  [r'Total probability: $3k^3-10k^2+9k-1 = 1 \Rightarrow (k-1)(3k-1)(k-2) = 0$.',
   r'Only $k = \tfrac13$ gives probabilities in $[0,1]$: $P(0) = \tfrac29,\ P(1) = \tfrac23,\ P(2) = \tfrac19$.',
   r'$P(X<2) = \tfrac29+\tfrac23 = \tfrac89$.'],
  src='MHT-CET 2023 · 13 May (M)')
Q(C, 12, 'Variance of a random variable', r'Three fair coins with faces numbered 1 and 0 are tossed simultaneously. Then variance $\mathrm{Var}(X)$ of the probability distribution of random variable $X$, where $X$ is the sum of numbers on the uppermost faces, is',
  '0.75', ['0.7', '0.65', '0.6'],
  [r'$X$ takes 0, 1, 2, 3 with probabilities $\tfrac18, \tfrac38, \tfrac38, \tfrac18$.',
   r'$E(X) = \tfrac32$, $E(X^2) = \tfrac{0+3+12+9}{8} = 3$, so $\mathrm{Var}(X) = 3-\tfrac94 = 0.75$.'],
  src='MHT-CET 2023 · 12 May (E)')
Q(C, 12, 'Expected value', r'The p.m.f. of random variate $X$ is $P(X)=\begin{cases}\dfrac{2x}{n(n+1)}, & x=1,2,3,\ldots,n\\ 0, & \text{otherwise}\end{cases}$ Then $E(X)=$',
  r'$\dfrac{2n+1}{3}$', [r'$\dfrac{n+1}{2}$', r'$\dfrac{2n+1}{6}$', r'$\dfrac{n(n+1)}{3}$'],
  [r'$E(X) = \displaystyle\sum_{x=1}^n x\cdot\dfrac{2x}{n(n+1)} = \dfrac{2}{n(n+1)}\cdot\dfrac{n(n+1)(2n+1)}{6}$.', r'$= \dfrac{2n+1}{3}$.'],
  src='MHT-CET 2023 · 12 May (M)')
Q(C, 12, 'Mean and standard deviation', r'A random variable $X$ has the following probability distribution: $\begin{array}{|c|c|c|c|c|}\hline X=x&1&2&3&4\\\hline P(X=x)&0.1&0.2&0.3&0.4\\\hline\end{array}$ The mean and standard deviation of $X$ are respectively',
  '3 and 1', ['3 and 2', '2.5 and 1', '3 and 1.5'],
  [r'$E(X) = 0.1+0.4+0.9+1.6 = 3$; $E(X^2) = 0.1+0.8+2.7+6.4 = 10$.',
   r'$\mathrm{Var}(X) = 10-9 = 1$, so the standard deviation is 1.'],
  src='MHT-CET 2025 · 26 Apr (E)')
Q(C, 12, 'Variance of a random variable', r'The probability distribution of a random variable $X$ is given by $\begin{array}{|c|c|c|c|c|c|}\hline X=x_i&0&1&2&3&4\\\hline P(X=x_i)&0.4&0.3&0.1&0.1&0.1\\\hline\end{array}$ Then the variance of $X$ is',
  '1.76', ['1.2', '3.2', '1.44'],
  [r'$E(X) = 0.3+0.2+0.3+0.4 = 1.2$; $E(X^2) = 0.3+0.4+0.9+1.6 = 3.2$.', r'$\mathrm{Var}(X) = 3.2-1.44 = 1.76$.'],
  src='MHT-CET 2025 · 23 Apr (E)')
Q(C, 12, 'Expected value', 'From a lot of 20 baskets, which includes 6 defective baskets, a sample of 2 baskets is drawn at random one by one without replacement. The expected value of number of defective basket is',
  '0.6', ['0.06', '0.006', '1.07'],
  [r'$P(X=0) = \tfrac{14}{20}\cdot\tfrac{13}{19} = \tfrac{91}{190}$, $P(X=1) = 2\cdot\tfrac{6}{20}\cdot\tfrac{14}{19} = \tfrac{84}{190}$, $P(X=2) = \tfrac{6}{20}\cdot\tfrac{5}{19} = \tfrac{15}{190}$.',
   r'$E(X) = \dfrac{84+30}{190} = \dfrac{114}{190} = 0.6$.'],
  src='MHT-CET 2023 · 11 May (M)')

# ======================= Std XII · Binomial Distribution =======================
C = 'Binomial Distribution'
Q(C, 12, 'Mean and variance', r'Let a random variable $X$ have a Binomial distribution with mean 8 and variance 4. If $P(X\le2)=\dfrac{K}{2^{16}}$, then $K$ is',
  '137', ['17', '121', '136'],
  [r'$np = 8$, $npq = 4 \Rightarrow q = \tfrac12,\ p = \tfrac12,\ n = 16$.',
   r'$P(X\le2) = \dfrac{{}^{16}C_0+{}^{16}C_1+{}^{16}C_2}{2^{16}} = \dfrac{1+16+120}{2^{16}}$, so $K = 137$.'],
  src='MHT-CET 2023 · 11 May (E)')
Q(C, 12, 'Binomial probabilities', r'A binomial random variable $X$ satisfies $9\cdot P(X=4)=P(X=2)$ when $n=6$. Then $p$ is equal to',
  r'$\dfrac14$', [r'$\dfrac12$', r'$\dfrac18$', r'$\dfrac15$'],
  [r'$9\cdot{}^6C_4p^4q^2 = {}^6C_2p^2q^4 \Rightarrow 9p^2 = q^2 \Rightarrow q = 3p$.', r'$p+3p = 1 \Rightarrow p = \tfrac14$.'],
  src='MHT-CET 2023 · 11 May (M)')
Q(C, 12, 'Mean and variance', r'In a Binomial distribution with $n=4$, if $2P(X=3)=3P(X=2)$, then the variance is',
  r'$\dfrac{144}{169}$', [r'$\dfrac{36}{169}$', r'$\dfrac{9}{169}$', r'$\dfrac{16}{169}$'],
  [r'$2\cdot4p^3q = 3\cdot6p^2q^2 \Rightarrow 8p = 18q \Rightarrow p = \tfrac{9}{13},\ q = \tfrac{4}{13}$.',
   r'Variance $= npq = 4\cdot\tfrac{9}{13}\cdot\tfrac{4}{13} = \tfrac{144}{169}$.'],
  src='MHT-CET 2023 · 9 May (M)')
Q(C, 12, 'Binomial probabilities', 'If the mean and the variance of a Binomial variate $X$ are 2 and 1 respectively, then the probability that $X$ takes a value greater than one is equal to',
  r'$\dfrac{11}{16}$', [r'$\dfrac{5}{16}$', r'$\dfrac{15}{16}$', r'$\dfrac{1}{16}$'],
  [r'$np = 2$, $npq = 1 \Rightarrow q = p = \tfrac12$, $n = 4$.',
   r'$P(X>1) = 1-P(0)-P(1) = 1-\dfrac{1+4}{16} = \dfrac{11}{16}$.'],
  src='MHT-CET 2024 · 9 May (E)')
Q(C, 12, 'Mean and variance', r'Let $X$ be random variable having Binomial distribution $B(7,p)$. If $P[X=3]=5P[X=4]$, then variance of $X$ is',
  r'$\dfrac{35}{36}$', [r'$\dfrac76$', r'$\dfrac{5}{6}$', r'$\dfrac{35}{6}$'],
  [r'${}^7C_3p^3q^4 = 5\cdot{}^7C_4p^4q^3$ and ${}^7C_3 = {}^7C_4$, so $q = 5p \Rightarrow p = \tfrac16$.',
   r'Variance $= npq = 7\cdot\tfrac16\cdot\tfrac56 = \tfrac{35}{36}$.'],
  src='MHT-CET 2023 · 13 May (M)')
Q(C, 12, 'Mean and variance', r'If the sum of mean and variance of a Binomial Distribution is $\dfrac{15}{2}$ for 10 trials, then the variance is',
  '2.5', ['1.5', '4.5', '3.5'],
  [r'$10p+10p(1-p) = 7.5 \Rightarrow 10p^2-20p+7.5 = 0 \Rightarrow p^2-2p+0.75 = 0$.',
   r'$p = 0.5$ (the other root 1.5 is not a probability). Variance $= 10(0.5)(0.5) = 2.5$.'],
  src='MHT-CET 2023 · 10 May (E)')
Q(C, 12, 'Mean and variance', 'If the sum of mean and variance of a binomial distribution for 5 trials is 1.8, then probability of a success is',
  '0.2', ['0.4', '0.8', '0.18'],
  [r'$5p+5p(1-p) = 1.8 \Rightarrow 5p^2-10p+1.8 = 0$.', r'$p = \dfrac{10-\sqrt{100-36}}{10} = 0.2$ (the other root 1.8 is not a probability).'],
  src='MHT-CET 2021 · 20 Sep (E)')

# ======================= Std XI · Complex Numbers =======================
C = 'Complex Numbers'
Q(C, 11, 'Polar form', r'The complex number with argument $\dfrac{5\pi}{6}$ at a distance of 2 units from the origin is',
  r'$-\sqrt3+i$', [r'$\sqrt3-i$', r'$\sqrt3+i$', r'$-\sqrt3-i$'],
  [r'$z = 2\left(\cos\dfrac{5\pi}{6}+i\sin\dfrac{5\pi}{6}\right) = 2\left(-\dfrac{\sqrt3}{2}+\dfrac i2\right)$.', r'$= -\sqrt3+i$.'],
  src='MHT-CET 2021 · 21 Sep (M)')
Q(C, 11, 'Cube roots of unity', r'If $\omega$ is complex cube root of unity and $(1+\omega)^7=A+B\omega$, then values of $A$ and $B$ are, respectively',
  '1, 1', ['0, 1', '1, 0', '-1, 1'],
  [r'$1+\omega = -\omega^2$, so $(1+\omega)^7 = -\omega^{14} = -\omega^2$ (as $\omega^3 = 1$).',
   r'$-\omega^2 = 1+\omega$, so $A = 1,\ B = 1$.'],
  src='MHT-CET 2021 · 20 Sep (E)')
Q(C, 11, 'Cube roots of unity', r'The area of the triangle whose vertices are $i$, $\omega$ and $\omega^2$ is (where $\omega$ is a complex cube root of unity other than 1, $i=\sqrt{-1}$) __________ sq. units',
  r'$\dfrac{\sqrt3}{4}$', [r'$\dfrac{3\sqrt3}{4}$', r'$\dfrac{\sqrt3}{2}$', r'$\dfrac{3\sqrt3}{2}$'],
  [r'Points: $(0,1)$, $\left(-\tfrac12,\tfrac{\sqrt3}{2}\right)$, $\left(-\tfrac12,-\tfrac{\sqrt3}{2}\right)$.',
   r'Base $\omega\omega^2$ is vertical with length $\sqrt3$; the distance of $(0,1)$ from the line $x = -\tfrac12$ is $\tfrac12$.',
   r'Area $= \tfrac12\cdot\sqrt3\cdot\tfrac12 = \dfrac{\sqrt3}{4}$.'],
  src='MHT-CET 2025 · 5 May (E)')

# ======================= Std XI · Limits =======================
C = 'Limits'
Q(C, 11, 'Limits of trigonometric functions', r'$\displaystyle\lim_{x\to0}\dfrac{\sqrt{1+x\sin x}-\sqrt{\cos x}}{\tan^2\frac x2}=$',
  '3', ['1', '2', '-1'],
  [r'Rationalise: numerator $= \dfrac{1+x\sin x-\cos x}{\sqrt{1+x\sin x}+\sqrt{\cos x}}$; the denominator of this tends to 2.',
   r'$1-\cos x \approx \dfrac{x^2}{2}$, $x\sin x \approx x^2$, $\tan^2\dfrac x2 \approx \dfrac{x^2}{4}$.',
   r'Limit $= \dfrac{1}{2}\cdot\dfrac{x^2+\frac{x^2}{2}}{x^2/4} = \dfrac12\cdot6 = 3$.'],
  src='MHT-CET 2023 · 13 May (E)')
Q(C, 11, 'Limits of algebraic functions', r'If $f(x)=3x^{10}-7x^8+5x^6-21x^3+3x^2-7$, then $\displaystyle\lim_{\alpha\to0}\dfrac{f(1-\alpha)-f(1)}{\alpha^3+3\alpha}=$',
  r'$\dfrac{53}{3}$', [r'$-\dfrac{53}{3}$', r'$\dfrac{55}{3}$', r'$-\dfrac{55}{3}$'],
  [r'$\dfrac{f(1-\alpha)-f(1)}{\alpha(\alpha^2+3)} = -\dfrac{f(1-\alpha)-f(1)}{-\alpha}\cdot\dfrac{1}{\alpha^2+3} \to -\dfrac{f^{\prime}(1)}{3}$.',
   r'$f^{\prime}(1) = 30-56+30-63+6 = -53$, so the limit is $\dfrac{53}{3}$.'],
  src='MHT-CET 2023 · 13 May (M)')
Q(C, 11, 'Limits of exponential and logarithmic functions', r'$\displaystyle\lim_{x\to0}\dfrac{e^{x^2}-\cos3x}{\sin x\log(1+2x)}=$',
  r'$\dfrac{11}{4}$', [r'$\dfrac32$', r'$-\dfrac32$', r'$\dfrac{11}{2}$'],
  [r'$e^{x^2}-\cos3x = (e^{x^2}-1)+(1-\cos3x) \approx x^2+\dfrac{9x^2}{2} = \dfrac{11x^2}{2}$.',
   r'$\sin x\log(1+2x) \approx x\cdot2x = 2x^2$. Limit $= \dfrac{11/2}{2} = \dfrac{11}{4}$.'],
  src='MHT-CET 2025 · 26 Apr (E)')
Q(C, 11, 'Limits of trigonometric functions', r'$\displaystyle\lim_{x\to0}\dfrac{(1-\cos2x)(3+\cos x)}{x\tan4x}$ has the value',
  '2', ['4', '1', r'$\dfrac12$'],
  [r'$1-\cos2x = 2\sin^2x \approx 2x^2$, $3+\cos x \to 4$, $x\tan4x \approx 4x^2$.', r'Limit $= \dfrac{2x^2\cdot4}{4x^2} = 2$.'],
  src='MHT-CET 2024 · 4 May (M)')

# ======================= Std XI · Continuity =======================
C = 'Continuity'
Q(C, 11, 'Continuity at a point', r'If $f(x)=\left(\dfrac{1+\tan x}{1+\sin x}\right)^{\operatorname{cosec}x}$ is continuous at $x=0$ then $f(0)$ is equal to',
  '1', ['0', r'$e$', r'$\dfrac1e$'],
  [r'This is a $1^\infty$ form: $f(0) = e^{L}$ with $L = \displaystyle\lim_{x\to0}\dfrac{1}{\sin x}\left(\dfrac{1+\tan x}{1+\sin x}-1\right) = \lim_{x\to0}\dfrac{\tan x-\sin x}{\sin x(1+\sin x)}$.',
   r'$\dfrac{\tan x-\sin x}{\sin x} = \sec x-1 \to 0$, so $L = 0$ and $f(0) = e^0 = 1$.'],
  src='MHT-CET 2024 · 10 May (E)')
Q(C, 11, 'Continuity at a point', r'If the function $f(x)=\begin{cases}\dfrac{\cos ax-\cos bx}{\cos cx-\cos bx}, & \text{if } x\ne0\\ -1, & \text{if } x=0\end{cases}$ is continuous at $x=0$, then $a^2, b^2, c^2$ are in',
  'Arithmetic progression', ['Geometric progression', 'Harmonic progression', 'none of these'],
  [r'$\cos px-\cos qx \approx \dfrac{(q^2-p^2)x^2}{2}$, so $\displaystyle\lim_{x\to0}f(x) = \dfrac{b^2-a^2}{b^2-c^2}$.',
   r'Setting it equal to $-1$: $b^2-a^2 = c^2-b^2 \Rightarrow 2b^2 = a^2+c^2$, i.e. $a^2, b^2, c^2$ are in A.P.'],
  src='MHT-CET 2025 · 26 Apr (M)')
Q(C, 11, 'Continuity at a point', r'If $f(x)=\begin{cases}\dfrac a2(x-|x|), & \text{for } x<0\\ 0, & \text{for } x=0\\ bx^2\sin\left(\dfrac1x\right), & \text{for } x>0\end{cases}$ is continuous at $x=0$, then',
  r'$a$ is any real value and $b$ is any real value', [r'$a = 0$ and $b$ is any real value', r'$a$ is any real value and $b = 0$', r'$a = 0$ and $b = 0$'],
  [r'For $x<0$: $x-|x| = 2x$, so $f(x) = ax \to 0$ as $x\to0^-$.',
   r'For $x>0$: $|bx^2\sin\tfrac1x|\le|b|x^2 \to 0$. Both limits equal $f(0) = 0$ for all $a, b$.'],
  src='MHT-CET 2024 · 11 May (M)')

# ======================= additions (second search round; every tag confirmed on the shift's paper listing) =======================
C = 'Applications of Derivatives'
Q(C, 12, "Rolle's theorem", r"The number of values of $c$ that satisfy the conclusion of Rolle's theorem in case of the following function $f(x)=\sin2\pi x,\ x\in[-1,1]$ is",
  '04', ['02', '03', 'zero'],
  [r'$f(-1) = f(1) = 0$ and $f$ is differentiable. $f^{\prime}(c) = 2\pi\cos2\pi c = 0 \Rightarrow 2\pi c = \pm\tfrac{\pi}{2}, \pm\tfrac{3\pi}{2}$.',
   r'$c = \pm\tfrac14,\ \pm\tfrac34$ — four values in $(-1,1)$.'],
  src='MHT-CET 2024 · 15 May (E)')

C = 'Matrices'
Q(C, 12, 'Inverse of a matrix', r'Matrix $A$ is non-singular matrix and $(A-3I)(A-5I)=0$, then $\dfrac{15}{8}A^{-1}=\ldots$',
  r'$I-\dfrac18A$', [r'$I-8A$', r'$2I-\dfrac{1}{15}A$', r'$8I-15A$'],
  [r'$A^2-8A+15I = 0$. Multiply by $A^{-1}$: $A-8I+15A^{-1} = 0 \Rightarrow A^{-1} = \dfrac{8I-A}{15}$.',
   r'$\dfrac{15}{8}A^{-1} = \dfrac{8I-A}{8} = I-\dfrac18A$.'],
  src='MHT-CET 2025 · 26 Apr (M)')
Q(C, 12, 'Adjoint of a matrix', r'If $A=\begin{bmatrix}2a&-3b\\3&2\end{bmatrix}$ and $A\cdot\operatorname{adj}A=AA^T$, then $2a+3b$ is',
  '5', ['-1', '1', '-5'],
  [r'$A\cdot\operatorname{adj}A = |A|I$ is diagonal, so $AA^T = \begin{bmatrix}4a^2+9b^2&6a-6b\\6a-6b&13\end{bmatrix}$ must be too: $a = b$.',
   r'Then $|A| = 4a+9b = 13a$ must equal 13, so $a = b = 1$ and $2a+3b = 5$.'],
  src='MHT-CET 2023 · 12 May (E)')
Q(C, 12, 'Inverse of a matrix', r'If $A=\begin{bmatrix}3&-3&4\\2&-3&4\\0&-1&1\end{bmatrix}_{3\times3}$, then $A^{-1}=$',
  r'$A^3$', [r'$A$', r'$A^2$', r'$A^4$'],
  [r'$A^2 = \begin{bmatrix}3&-4&4\\0&-1&0\\-2&2&-3\end{bmatrix}$ and $A^4 = (A^2)^2 = I$ (check by multiplying).',
   r'So $A\cdot A^3 = I$, i.e. $A^{-1} = A^3$.'],
  src='MHT-CET 2025 · 25 Apr (M)')
Q(C, 12, 'Inverse of a matrix', r'If $A=\begin{bmatrix}1&\tan x\\-\tan x&1\end{bmatrix}$, then $A^T\cdot A^{-1}=$',
  r'$\begin{bmatrix}\cos2x&-\sin2x\\\sin2x&\cos2x\end{bmatrix}$', [r'$\begin{bmatrix}\cos2x&\sin2x\\-\sin2x&\cos2x\end{bmatrix}$', r'$\begin{bmatrix}\cos2x&-\sin2x\\-\sin2x&\cos2x\end{bmatrix}$', r'$\begin{bmatrix}1&\tan2x\\-\tan2x&1\end{bmatrix}$'],
  [r'$|A| = \sec^2x$, $A^{-1} = \cos^2x\begin{bmatrix}1&-\tan x\\\tan x&1\end{bmatrix}$ and $A^T = \begin{bmatrix}1&-\tan x\\\tan x&1\end{bmatrix}$.',
   r'$A^TA^{-1} = \cos^2x\begin{bmatrix}1-\tan^2x&-2\tan x\\2\tan x&1-\tan^2x\end{bmatrix} = \begin{bmatrix}\cos2x&-\sin2x\\\sin2x&\cos2x\end{bmatrix}$.'],
  src='MHT-CET 2023 · 13 May (E)')

C = 'Vectors'
Q(C, 12, 'Vector product and area', r'The area of a parallelogram whose diagonals are the vectors $2\bar a-\bar b$ and $4\bar a-5\bar b$, where $\bar a$ and $\bar b$ are unit vectors forming an angle of $45^\circ$ is',
  r'$\dfrac{3}{\sqrt2}$ sq. units', [r'$3\sqrt2$ sq. units', r'$\sqrt2$ sq. units', r'$\dfrac{\sqrt2}{3}$ sq. units'],
  [r'Area $= \tfrac12|\bar d_1\times\bar d_2|$. $(2\bar a-\bar b)\times(4\bar a-5\bar b) = -10\,\bar a\times\bar b-4\,\bar b\times\bar a = -6\,\bar a\times\bar b$.',
   r'Area $= \tfrac12\cdot6\cdot|\bar a||\bar b|\sin45^\circ = \dfrac{3}{\sqrt2}$.'],
  src='MHT-CET 2025 · 22 Apr (M)')
Q(C, 12, 'Scalar product', r'If $\bar a+\bar b+\bar c=\bar0$ with $|\bar a|=3$, $|\bar b|=5$ and $|\bar c|=7$, then angle between $\bar a$ and $\bar b$ is',
  r'$\dfrac{\pi}{3}$', [r'$\dfrac{\pi}{6}$', r'$\dfrac{2\pi}{3}$', r'$\dfrac{\pi}{4}$'],
  [r'$\bar c = -(\bar a+\bar b) \Rightarrow 49 = 9+25+2\bar a\cdot\bar b \Rightarrow \bar a\cdot\bar b = \tfrac{15}{2}$.',
   r'$\cos\theta = \dfrac{15/2}{3\cdot5} = \tfrac12$, so $\theta = \dfrac{\pi}{3}$.'],
  src='MHT-CET 2021 · 22 Sep (M)')
Q(C, 12, 'Vector product and area', r'The area of the parallelogram whose diagonals are represented by the vectors $\bar a=3\hat i-\hat j-2\hat k$ and $\bar b=-\hat i+3\hat j-3\hat k$ is',
  r'$\dfrac{\sqrt{266}}{2}$ sq. units', [r'$\sqrt{266}$ sq. units', r'$\dfrac{\sqrt{133}}{2}$ sq. units', r'$2\sqrt{266}$ sq. units'],
  [r'$\bar a\times\bar b = \begin{vmatrix}\hat i&\hat j&\hat k\\3&-1&-2\\-1&3&-3\end{vmatrix} = 9\hat i+11\hat j+8\hat k$.',
   r'Area $= \tfrac12|\bar a\times\bar b| = \tfrac12\sqrt{81+121+64} = \dfrac{\sqrt{266}}{2}$.'],
  src='MHT-CET 2021 · 22 Sep (M)')
Q(C, 12, 'Scalar triple product', r'If $[\bar a\ \bar b\ \bar c]=4$, then the volume (in cubic units) of the parallelopiped with $\bar a+2\bar b$, $\bar b+2\bar c$ and $\bar c+2\bar a$ as coterminal edges, is',
  '36', ['12', '24', '9'],
  [r'$[\bar a+2\bar b\ \ \bar b+2\bar c\ \ \bar c+2\bar a] = \begin{vmatrix}1&2&0\\0&1&2\\2&0&1\end{vmatrix}[\bar a\ \bar b\ \bar c]$.',
   r'The determinant is $1(1)-2(0-4)+0 = 9$, so the volume is $9\times4 = 36$.'],
  src='MHT-CET 2021 · 20 Sep (E)')

C = 'Linear Programming'
Q(C, 12, 'Maximum value', r'The maximum value of the objective function $z=4x+6y$ subject to $3x+2y\le12,\ x+y\ge4,\ x,y\ge0$ is',
  '36', ['24', '46', '56'],
  [r'Corner points of the feasible region: $(4,0),\ (0,4),\ (0,6)$.', r'$z$ = 16, 24, 36. Maximum $z = 36$ at $(0,6)$.'],
  src='MHT-CET 2024 · 4 May (E)')
Q(C, 12, 'Minimum value', r'The minimum value of the objective function $z=4x+6y$ subject to $x+2y\ge80,\ 3x+y\ge75,\ x,y\ge0$ is',
  '254', ['324', '250', '320'],
  [r'The region is unbounded; corner points are $(80,0)$, $(0,75)$ and $(14,33)$ (from $x+2y=80,\ 3x+y=75$).',
   r'$z$ = 320, 450, 56+198 = 254. Minimum $z = 254$.'],
  src='MHT-CET 2021 · 23 Sep (E)')

C = 'Definite Integration'
Q(C, 12, 'Integrals with modulus', r'$\displaystyle\int_0^1x\left|x-\frac12\right|dx=$',
  r'$\dfrac18$', [r'$\dfrac{1}{24}$', r'$\dfrac{5}{48}$', r'$\dfrac14$'],
  [r'$\displaystyle\int_0^{1/2}x\left(\tfrac12-x\right)dx = \tfrac{1}{16}-\tfrac{1}{24} = \tfrac{1}{48}$.',
   r'$\displaystyle\int_{1/2}^1x\left(x-\tfrac12\right)dx = \left(\tfrac13-\tfrac14\right)-\left(\tfrac{1}{24}-\tfrac{1}{16}\right) = \tfrac{5}{48}$. Total $= \tfrac{6}{48} = \tfrac18$.'],
  src='MHT-CET 2025 · 25 Apr (E)')
Q(C, 12, 'Integration by parts', r'$\displaystyle\int_0^1\log(x+1)\,dx=$',
  r'$2\log2-1$', [r'$\log2-1$', r'$2\log2$', r'$\log2$'],
  [r'By parts: $\left[(x+1)\log(x+1)-(x+1)\right]_0^1$.', r'$= (2\log2-2)-(0-1) = 2\log2-1$.'],
  src='MHT-CET 2025 · 5 May (E)')
Q(C, 12, 'Properties of definite integrals', r'$\displaystyle\int_0^{\frac{\pi}{2}}\dfrac{dx}{1+(\cot x)^{101}}=$',
  r'$\dfrac{\pi}{4}$', [r'$\dfrac{\pi}{2}$', '0', r'$\dfrac{101\pi}{4}$'],
  [r'$\dfrac{1}{1+\cot^{101}x} = \dfrac{\tan^{101}x}{\tan^{101}x+1}$; replacing $x$ by $\tfrac{\pi}{2}-x$ gives $\dfrac{1}{1+\tan^{101}x}$.',
   r'Adding the two forms: $2I = \displaystyle\int_0^{\pi/2}dx = \dfrac{\pi}{2}$, so $I = \dfrac{\pi}{4}$.'],
  src='MHT-CET 2025 · 20 Apr (E)')
Q(C, 12, 'Properties of definite integrals', r'The value of the integral $\displaystyle\int_0^{\frac{\pi}{2}}\dfrac{\sqrt{\cot x}}{\sqrt{\cot x}+\sqrt{\tan x}}\,dx$ is',
  r'$\dfrac{\pi}{4}$', [r'$\dfrac{\pi}{2}$', r'$\pi$', r'$\dfrac{\pi}{6}$'],
  [r'Replacing $x$ by $\tfrac{\pi}{2}-x$ swaps $\cot$ and $\tan$: $I = \displaystyle\int_0^{\pi/2}\dfrac{\sqrt{\tan x}}{\sqrt{\tan x}+\sqrt{\cot x}}dx$.',
   r'$2I = \displaystyle\int_0^{\pi/2}dx = \dfrac{\pi}{2}$, so $I = \dfrac{\pi}{4}$.'],
  src='MHT-CET 2024 · 15 May (E)')
Q(C, 12, 'Greatest integer function', r'The integral $\displaystyle\int_{-1/2}^{1/2}\left([x]+\log_e\left(\dfrac{1+x}{1-x}\right)\right)dx$, where $[x]$ represents greatest integer function, equals',
  r'$-\dfrac12$', ['0', r'$\dfrac12$', r'$2\log_e3$'],
  [r'$\log\dfrac{1+x}{1-x}$ is odd, so its integral over $\left[-\tfrac12,\tfrac12\right]$ is 0.',
   r'$[x] = -1$ on $\left[-\tfrac12,0\right)$ and $0$ on $\left[0,\tfrac12\right)$: $\displaystyle\int[x]dx = -\tfrac12$.'],
  src='MHT-CET 2024 · 4 May (M)')
Q(C, 12, 'Greatest integer function', r'The value of $\displaystyle\int_1^4\log[x]\,dx$, where $[x]$ is the greatest integer function less than or equal to $x$ is equal to',
  r'$\log6$', [r'$\log3$', r'$\log24$', r'$3\log2$'],
  [r'On $[1,2)$: $\log1 = 0$; on $[2,3)$: $\log2$; on $[3,4)$: $\log3$ — each interval has length 1.',
   r'Total $= 0+\log2+\log3 = \log6$.'],
  src='MHT-CET 2025 · 19 Apr (M)')

C = 'Application of Definite Integration'
Q(C, 12, 'Area between two curves', r'The area bounded between the curve $x^2=y$ and the line $y=4x$ is',
  r'$\dfrac{32}{3}$ sq. units', [r'$\dfrac{16}{3}$ sq. units', r'$\dfrac{64}{3}$ sq. units', r'$\dfrac83$ sq. units'],
  [r'Intersections: $x^2 = 4x \Rightarrow x = 0, 4$; the line is above the parabola in between.',
   r'Area $= \displaystyle\int_0^4(4x-x^2)dx = 32-\dfrac{64}{3} = \dfrac{32}{3}$.'],
  src='MHT-CET 2021 · 22 Sep (M)')

C = 'Probability Distributions'
Q(C, 12, 'Probability mass function', r'If a discrete random variable $X$ takes values $0,1,2,3,\ldots$ with probability $P(X=x)=k(x+1)5^{-x}$, where $k$ is a constant, then $P(X=0)$ is',
  r'$\dfrac{16}{25}$', [r'$\dfrac{7}{25}$', r'$\dfrac{18}{25}$', r'$\dfrac{4}{5}$'],
  [r'$\displaystyle\sum_{x\ge0}(x+1)t^x = \dfrac{1}{(1-t)^2}$; with $t = \tfrac15$ the sum is $\dfrac{25}{16}$.',
   r'So $k\cdot\tfrac{25}{16} = 1 \Rightarrow k = \tfrac{16}{25}$, and $P(X=0) = k = \tfrac{16}{25}$.'],
  src='MHT-CET 2024 · 2 May (M)')
Q(C, 12, 'Mean and variance', r'A random variable $X$ assumes values $1,2,3,\ldots,n$ with equal probabilities. If $\operatorname{var}(X):E(X)=4:1$, then $n$ is equal to',
  '25', ['24', '49', '13'],
  [r'$E(X) = \dfrac{n+1}{2}$ and $\operatorname{var}(X) = \dfrac{n^2-1}{12}$.',
   r'$\dfrac{n^2-1}{12} = 4\cdot\dfrac{n+1}{2} \Rightarrow \dfrac{n-1}{12} = 2 \Rightarrow n = 25$.'],
  src='MHT-CET 2024 · 10 May (E)')
Q(C, 12, 'Variance of a random variable', r'If $X$ is a random variable with distribution given below $\begin{array}{|c|c|c|c|c|}\hline X=x_i&0&1&2&3\\\hline P(X=x_i)&k&3k&3k&k\\\hline\end{array}$ Then the value of $k$ and its variance are',
  r'$\dfrac18$ and $0.75$', [r'$\dfrac18$ and $1.5$', r'$\dfrac16$ and $0.75$', r'$\dfrac18$ and $3$'],
  [r'$8k = 1 \Rightarrow k = \tfrac18$. $E(X) = \dfrac{3+6+3}{8} = 1.5$, $E(X^2) = \dfrac{3+12+9}{8} = 3$.',
   r'$\operatorname{var}(X) = 3-2.25 = 0.75$.'],
  src='MHT-CET 2024 · 9 May (M)')

C = 'Trigonometric Functions'
Q(C, 12, 'Solution of trigonometric equations', r'The solution set of $8\cos^2\theta+14\cos\theta+5=0$, in the interval $[0,2\pi]$, is',
  r'$\left\{\dfrac{2\pi}{3},\dfrac{4\pi}{3}\right\}$', [r'$\left\{\dfrac{\pi}{3},\dfrac{5\pi}{3}\right\}$', r'$\left\{\dfrac{\pi}{3},\dfrac{2\pi}{3}\right\}$', r'$\left\{\dfrac{5\pi}{6},\dfrac{7\pi}{6}\right\}$'],
  [r'$(2\cos\theta+1)(4\cos\theta+5) = 0$; $\cos\theta = -\tfrac54$ is impossible.', r'$\cos\theta = -\tfrac12 \Rightarrow \theta = \dfrac{2\pi}{3}, \dfrac{4\pi}{3}$.'],
  src='MHT-CET 2023 · 12 May (M)')
Q(C, 12, 'Inverse trigonometric functions', r'$2\pi-\left(\sin^{-1}\dfrac45+\sin^{-1}\dfrac{5}{13}+\sin^{-1}\dfrac{16}{65}\right)$ is equal to',
  r'$\dfrac{3\pi}{2}$', [r'$\dfrac{\pi}{2}$', r'$\pi$', r'$\dfrac{7\pi}{4}$'],
  [r'$\sin^{-1}\tfrac45+\sin^{-1}\tfrac{5}{13} = \sin^{-1}\left(\tfrac45\cdot\tfrac{12}{13}+\tfrac35\cdot\tfrac{5}{13}\right) = \sin^{-1}\tfrac{63}{65} = \cos^{-1}\tfrac{16}{65}$.',
   r'$\cos^{-1}\tfrac{16}{65}+\sin^{-1}\tfrac{16}{65} = \tfrac{\pi}{2}$, so the expression is $2\pi-\tfrac{\pi}{2} = \tfrac{3\pi}{2}$.'],
  src='MHT-CET 2024 · 9 May (E)')
Q(C, 12, 'Inverse trigonometric functions', r'The value of $\tan^{-1}\left(\tan\dfrac{7\pi}{6}\right)$ is',
  r'$\dfrac{\pi}{6}$', [r'$\dfrac{7\pi}{6}$', r'$-\dfrac{\pi}{6}$', r'$\dfrac{5\pi}{6}$'],
  [r'$\tan\dfrac{7\pi}{6} = \tan\left(\pi+\dfrac{\pi}{6}\right) = \tan\dfrac{\pi}{6}$.', r'$\tfrac{\pi}{6}\in\left(-\tfrac{\pi}{2},\tfrac{\pi}{2}\right)$, so the principal value is $\dfrac{\pi}{6}$.'],
  src='MHT-CET 2024 · 10 May (M)')

# ======================= Std XI · Trigonometry II =======================
C = 'Trigonometry II'
Q(C, 11, 'Compound angles', r'If $\tan\theta=\dfrac{\sin\alpha-\cos\alpha}{\sin\alpha+\cos\alpha},\ 0\le\alpha\le\dfrac{\pi}{2}$, then the value of $\cos2\theta$ is',
  r'$\sin2\alpha$', [r'$\cos2\alpha$', r'$\sin\alpha$', r'$\cos\alpha$'],
  [r'Divide by $\cos\alpha$: $\tan\theta = \dfrac{\tan\alpha-1}{1+\tan\alpha} = \tan\left(\alpha-\dfrac{\pi}{4}\right)$.',
   r'$\cos2\theta = \cos\left(2\alpha-\dfrac{\pi}{2}\right) = \sin2\alpha$.'],
  src='MHT-CET 2023 · 12 May (M)')
Q(C, 11, 'Compound angles', r'The value of the expression $\sqrt3\operatorname{cosec}20^\circ-\sec20^\circ$ is equal to',
  '4', ['2', '1', r'$2\sqrt3$'],
  [r'$\dfrac{\sqrt3}{\sin20^\circ}-\dfrac{1}{\cos20^\circ} = \dfrac{\sqrt3\cos20^\circ-\sin20^\circ}{\sin20^\circ\cos20^\circ} = \dfrac{2\sin(60^\circ-20^\circ)}{\frac12\sin40^\circ}$.',
   r'$= \dfrac{2\sin40^\circ}{\frac12\sin40^\circ} = 4$.'],
  src='MHT-CET 2024 · 4 May (M)')
Q(C, 11, 'Multiple angles', r'The value of $\left(1+\cos\dfrac{\pi}{8}\right)\left(1+\cos\dfrac{3\pi}{8}\right)\left(1+\cos\dfrac{5\pi}{8}\right)\left(1+\cos\dfrac{7\pi}{8}\right)$ is',
  r'$\dfrac18$', [r'$\dfrac14$', r'$\dfrac12$', r'$\dfrac{1}{16}$'],
  [r'$\cos\tfrac{7\pi}{8} = -\cos\tfrac{\pi}{8}$ and $\cos\tfrac{5\pi}{8} = -\cos\tfrac{3\pi}{8} = -\sin\tfrac{\pi}{8}$.',
   r'Product $= \left(1-\cos^2\tfrac{\pi}{8}\right)\left(1-\sin^2\tfrac{\pi}{8}\right) = \sin^2\tfrac{\pi}{8}\cos^2\tfrac{\pi}{8} = \tfrac14\sin^2\tfrac{\pi}{4} = \tfrac18$.'],
  src='MHT-CET 2024 · 10 May (M)')

# ======================= Std XI · Straight Line =======================
C = 'Straight Line'
Q(C, 11, 'Normal form', r'If the length of the perpendicular to a line from the origin is $2\sqrt2$ units, which makes an angle of $135^\circ$ with the X-axis, then the equation of line is',
  r'$x-y+4=0$', [r'$x+y-4=0$', r'$x-y-4=0$', r'$x+y+4=0$'],
  [r'Normal form: $x\cos\alpha+y\sin\alpha = p$ with $\alpha = 135^\circ$, $p = 2\sqrt2$.',
   r'$-\dfrac{x}{\sqrt2}+\dfrac{y}{\sqrt2} = 2\sqrt2 \Rightarrow -x+y = 4$, i.e. $x-y+4 = 0$.'],
  src='MHT-CET 2024 · 10 May (E)')
Q(C, 11, 'Angle between two lines', r'The acute angle between the line $4x-2y+13=0$ and the line which makes equal intercepts with the co-ordinate axes is',
  r'$\tan^{-1}3$', [r'$\tan^{-1}\dfrac13$', r'$\dfrac{\pi}{4}$', r'$\tan^{-1}2$'],
  [r'A line with equal intercepts, $x+y = a$, has slope $-1$; the given line has slope 2.',
   r'$\tan\theta = \left|\dfrac{2-(-1)}{1+2(-1)}\right| = 3$, so $\theta = \tan^{-1}3$.'],
  src='MHT-CET 2025 · 26 Apr (E)')
Q(C, 11, 'Equation of a line', r'The equation of the line passing through the point of intersection of the lines $3x-y=5$ and $x+3y=1$ and making equal intercepts on the axes is',
  r'$5x+5y=7$', [r'$x+y=1$', r'$5x+5y=8$', r'$x-y=\dfrac95$'],
  [r'Solving: $x = \tfrac85,\ y = -\tfrac15$.', r'A line with equal intercepts is $x+y = a$; through the point, $a = \tfrac85-\tfrac15 = \tfrac75$. So $5x+5y = 7$.'],
  src='MHT-CET 2024 · 3 May (E)')

# ======================= Std XI · Circle =======================
C = 'Circle'
Q(C, 11, 'Tangent to a circle', r'The equation of the tangent to the circle, given by $x=5\cos\theta,\ y=5\sin\theta$ at the point $\theta=\dfrac{\pi}{3}$ on it, is',
  r'$x+\sqrt3y=10$', [r'$\sqrt3x+y=10$', r'$x+\sqrt3y=5$', r'$x-\sqrt3y=10$'],
  [r'The tangent to $x^2+y^2 = a^2$ at $(a\cos\theta, a\sin\theta)$ is $x\cos\theta+y\sin\theta = a$.',
   r'$\dfrac x2+\dfrac{\sqrt3y}{2} = 5 \Rightarrow x+\sqrt3y = 10$.'],
  src='MHT-CET 2024 · 11 May (M)')
Q(C, 11, 'Equation of a circle', r'The equation of the circle, concentric with the circle $2x^2+2y^2-6x+8y+1=0$ and double of its area is',
  r'$4x^2+4y^2-12x+16y-21=0$', [r'$2x^2+2y^2-6x+8y+11=0$', r'$2x^2+2y^2-6x+8y-11=0$', r'$4x^2+4y^2-12x+16y+21=0$'],
  [r'Given circle: $x^2+y^2-3x+4y+\tfrac12 = 0$, centre $\left(\tfrac32,-2\right)$, $r^2 = \tfrac94+4-\tfrac12 = \tfrac{23}{4}$.',
   r'Double area $\Rightarrow r^2 = \tfrac{23}{2}$: $x^2+y^2-3x+4y+c = 0$ with $\tfrac{25}{4}-c = \tfrac{23}{2} \Rightarrow c = -\tfrac{21}{4}$.',
   r'Multiply by 4: $4x^2+4y^2-12x+16y-21 = 0$.'],
  src='MHT-CET 2024 · 16 May (M)')
Q(C, 11, 'Common tangents', r'The number of common tangents that can be drawn to the circles $x^2+y^2-6x=0$ and $x^2+y^2+6x+2y+1=0$ is __________',
  '4', ['3', '2', '1'],
  [r'Centres and radii: $C_1(3,0),\ r_1 = 3$; $C_2(-3,-1),\ r_2 = \sqrt{9+1-1} = 3$.',
   r'$C_1C_2 = \sqrt{37} > r_1+r_2 = 6$: the circles are separate, so there are 4 common tangents.'],
  src='MHT-CET 2025 · 19 Apr (M)')
Q(C, 11, 'Equation of a circle', r'The equation of the circle which has its centre at the point $(3,4)$ and touches the line $5x+12y-11=0$ is',
  r'$x^2+y^2-6x-8y+9=0$', [r'$x^2+y^2-6x-8y+16=0$', r'$x^2+y^2+6x+8y+9=0$', r'$x^2+y^2-6x-8y-9=0$'],
  [r'Radius $=$ distance of $(3,4)$ from the line $= \dfrac{|15+48-11|}{13} = 4$.',
   r'$(x-3)^2+(y-4)^2 = 16 \Rightarrow x^2+y^2-6x-8y+9 = 0$.'],
  src='MHT-CET 2024 · 4 May (M)')

# ======================= Std XI · Conic Sections =======================
C = 'Conic Sections'
Q(C, 11, 'Ellipse', r'The eccentric angle of the point $P(-6,2)$ of the ellipse $\dfrac{x^2}{48}+\dfrac{y^2}{16}=1$ is',
  r'$150^\circ$', [r'$30^\circ$', r'$135^\circ$', r'$120^\circ$'],
  [r'$P = (a\cos\theta, b\sin\theta)$ with $a = 4\sqrt3$, $b = 4$: $\cos\theta = \dfrac{-6}{4\sqrt3} = -\dfrac{\sqrt3}{2}$, $\sin\theta = \dfrac24 = \dfrac12$.',
   r'So $\theta = 150^\circ$.'],
  src='MHT-CET 2025 · 5 May (E)')
Q(C, 11, 'Ellipse', r'The eccentricity of the curve represented by $x=3(\cos t+\sin t),\ y=4(\cos t-\sin t)$ is',
  r'$\dfrac{\sqrt7}{4}$', [r'$\dfrac{7}{16}$', r'$\dfrac{\sqrt7}{3}$', r'$\dfrac34$'],
  [r'$\dfrac{x^2}{9}+\dfrac{y^2}{16} = (\cos t+\sin t)^2+(\cos t-\sin t)^2 = 2$, i.e. $\dfrac{x^2}{18}+\dfrac{y^2}{32} = 1$.',
   r'Major axis along Y: $e = \sqrt{1-\dfrac{18}{32}} = \sqrt{\dfrac{7}{16}} = \dfrac{\sqrt7}{4}$.'],
  src='MHT-CET 2025 · 25 Apr (M)')
Q(C, 11, 'Hyperbola', r'The foci of a hyperbola coincide with the foci of the ellipse $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. The equation of the hyperbola with eccentricity 2 is',
  r'$\dfrac{x^2}{4}-\dfrac{y^2}{12}=1$', [r'$\dfrac{x^2}{12}-\dfrac{y^2}{4}=1$', r'$\dfrac{x^2}{4}-\dfrac{y^2}{16}=1$', r'$\dfrac{x^2}{16}-\dfrac{y^2}{4}=1$'],
  [r'Ellipse foci: $c = \sqrt{25-9} = 4$, i.e. $(\pm4,0)$. For the hyperbola $ae = 4$ with $e = 2$: $a = 2$.',
   r'$b^2 = a^2(e^2-1) = 4\cdot3 = 12$, so $\dfrac{x^2}{4}-\dfrac{y^2}{12} = 1$.'],
  src='MHT-CET 2025 · 22 Apr (E)')
Q(C, 11, 'Ellipse', r"An ellipse has OB as semi-minor axis, S and S' are foci and angle SBS' is a right angle. Then the eccentricity of the ellipse is",
  r'$\dfrac{1}{\sqrt2}$', [r'$\dfrac12$', r'$\dfrac{\sqrt3}{2}$', r'$\dfrac13$'],
  [r"$B = (0,b)$, $S = (ae,0)$, $S' = (-ae,0)$. $\angle SBS' = 90^\circ$ means $OB = OS$, i.e. $b = ae$.",
   r'$b^2 = a^2(1-e^2) = a^2e^2 \Rightarrow e^2 = \tfrac12$, so $e = \dfrac{1}{\sqrt2}$.'],
  src='MHT-CET 2025 · 19 Apr (M)')

# ======================= Std XI · Probability =======================
C = 'Probability'
Q(C, 11, 'Odds', r'The three ships namely A, B and C sail from India to Africa. If the odds in favour of the ships reaching safely are $2:5$, $3:7$ and $6:11$ respectively, then probability of all of them arriving safely is',
  r'$\dfrac{18}{595}$', [r'$\dfrac{11}{34}$', r'$\dfrac{196}{217}$', r'$\dfrac{1}{595}$'],
  [r'Probabilities: $\tfrac27$, $\tfrac{3}{10}$, $\tfrac{6}{17}$; the ships sail independently.',
   r'$P(\text{all safe}) = \tfrac27\cdot\tfrac{3}{10}\cdot\tfrac{6}{17} = \tfrac{36}{1190} = \tfrac{18}{595}$.'],
  src='MHT-CET 2023 · 10 May (E)')
Q(C, 11, 'Independent events', r'Four persons can hit a target correctly with probabilities $\dfrac12$, $\dfrac13$, $\dfrac14$ and $\dfrac15$ respectively. If all hit at the target independently, then the probability that the target would be hit, is',
  r'$\dfrac45$', [r'$\dfrac15$', r'$\dfrac35$', r'$\dfrac25$'],
  [r'$P(\text{all miss}) = \tfrac12\cdot\tfrac23\cdot\tfrac34\cdot\tfrac45 = \tfrac15$.', r'$P(\text{hit}) = 1-\tfrac15 = \tfrac45$.'],
  src='MHT-CET 2024 · 9 May (E)')
Q(C, 11, 'Odds', r'$A$, $B$, $C$ are three events, one of which must and only one can happen. The odds in favor of $A$ are $4:6$, the odds against $B$ are $7:3$. Thus, odds against $C$ are',
  '7 : 3', ['4 : 6', '6 : 4', '3 : 7'],
  [r'$P(A) = \tfrac{4}{10} = 0.4$, $P(B) = \tfrac{3}{10} = 0.3$; the events are exhaustive and mutually exclusive, so $P(C) = 0.3$.',
   r'Odds against $C = 0.7 : 0.3 = 7:3$.'],
  src='MHT-CET 2023 · 9 May (M)')

# ======================= Std XI · Permutations and Combinations =======================
C = 'Permutations and Combinations'
Q(C, 11, 'Permutations with repetition', "All the letters of the word 'ABRACADABRA' are arranged in different possible ways. Then the number of such arrangements in which the vowels are together is",
  '1260', ['1200', '1240', '1220'],
  [r'The five A’s form one block; with B, B, R, R, C, D that is 7 objects with B and R each repeated twice.',
   r'Arrangements $= \dfrac{7!}{2!\,2!} = 1260$ (the block itself has only one arrangement).'],
  src='MHT-CET 2021 · 20 Sep (M)')
Q(C, 11, 'Combinations with conditions', 'There are 3 sections in a question paper and each section contains 5 questions. A candidate has to answer a total of 5 questions, choosing at least one question from each section. Then the number of ways, in which the candidate can choose the questions, is',
  '2250', ['750', '1500', '2255'],
  [r'Split 3,1,1: $3\cdot{}^5C_3\cdot5\cdot5 = 750$. Split 2,2,1: $3\cdot{}^5C_2\cdot{}^5C_2\cdot5 = 1500$.', r'Total $= 750+1500 = 2250$.'],
  src='MHT-CET 2024 · 15 May (E)')
Q(C, 11, 'Combinations with conditions', r'A committee of 11 members is to be formed from 8 males and 5 females. If $m$ is the number of ways the committee is formed with at least 6 males and $n$ is the number of ways the committee is formed with at least 3 females, then',
  r'$m=n=78$', [r'$m+n=68$', r'$m=n=68$', r'$n=m-8$'],
  [r'$m = {}^8C_6\,{}^5C_5+{}^8C_7\,{}^5C_4+{}^8C_8\,{}^5C_3 = 28+40+10 = 78$.',
   r'"At least 3 females" means at most 8 males, which with 11 members is the same set of committees: $n = 78$.'],
  src='MHT-CET 2024 · 3 May (E)')
Q(C, 11, 'Combinations with conditions', 'A linguistic club consists of 6 girls and 4 boys. A team of 4 members is to be selected from this group including the selection of a leader (from among these 4 members) for the team. If the team has to include at most one boy, the number of ways of selecting the team is',
  '380', ['140', '320', '76'],
  [r'Teams: no boy ${}^6C_4 = 15$; one boy ${}^6C_3\cdot{}^4C_1 = 80$; total 95.', r'Choose a leader in 4 ways: $95\times4 = 380$.'],
  src='MHT-CET 2023 · 14 May (M)')
Q(C, 11, 'Combinations', r'Five students are selected from $n$ students such that the ratio of number of ways in which 2 particular students are selected to the number of ways 2 particular students not selected is $2:3$. Then, the value of $n$ is',
  '11', ['5', '6', 'not possible'],
  [r'$\dfrac{{}^{n-2}C_3}{{}^{n-2}C_5} = \dfrac{20}{(n-5)(n-6)} = \dfrac23$.', r'$(n-5)(n-6) = 30 \Rightarrow n = 11$.'],
  src='MHT-CET 2023 · 13 May (E)')
Q(C, 11, 'Combinations', 'If at the end of certain meeting, everyone had shaken hands with everyone else, it was found that 45 handshakes were exchanged, then the number of members present at the meeting, are',
  '10', ['15', '20', '21'],
  [r'Each handshake is a pair of members: ${}^nC_2 = 45 \Rightarrow n(n-1) = 90$.', r'$n = 10$.'],
  src='MHT-CET 2023 · 9 May (M)')
Q(C, 11, 'Combinations with conditions', 'If a question paper consists of 11 questions divided into two sections I and II. Section I consists of 6 questions and section II consists of 5 questions, then the number of different ways can student select 6 questions, taking at least 2 questions from each section, is',
  '425', ['275', '350', '225'],
  [r'Splits (I, II): (2,4) ${}^6C_2\,{}^5C_4 = 75$; (3,3) ${}^6C_3\,{}^5C_3 = 200$; (4,2) ${}^6C_4\,{}^5C_2 = 150$.', r'Total $= 425$.'],
  src='MHT-CET 2022 · 11 Aug (E)')

# ======================= Std XI · Functions =======================
C = 'Functions'
Q(C, 11, 'Domain', r'The domain of the function $f(x)=\dfrac{1}{\sqrt{x+|x|}}$ is',
  r'$(0,\infty)$', [r'$(-\infty,0)$', r'$(2,5)$', r'$(-\infty,\infty)$'],
  [r'Need $x+|x|>0$. For $x\le0$, $x+|x| = 0$; for $x>0$ it is $2x>0$.', r'Domain $= (0,\infty)$.'],
  src='MHT-CET 2021 · 20 Sep (M)')
Q(C, 11, 'Range', r'Range of the function $f(x)=3+2^x+4^x$ is',
  r'$(3,\infty)$', [r'$(-\infty,\infty)$', r'$[3,\infty)$', r'$(-\infty,3]$'],
  [r'$2^x>0$ and $4^x>0$ for all $x$, and both tend to 0 as $x\to-\infty$ and to $\infty$ as $x\to\infty$.', r'So $f(x)>3$ takes every value above 3: range $(3,\infty)$.'],
  src='MHT-CET 2021 · 23 Sep (M)')
Q(C, 11, 'Domain', r'The domain of the function $f(x)=\sqrt{x-1}+\sqrt{6-x}$ is',
  r'$[1,6]$', [r'$[1,\infty)$', r'$(-\infty,6)$', r'$(-\infty,6]$'],
  [r'Need $x-1\ge0$ and $6-x\ge0$.', r'So $1\le x\le6$: domain $[1,6]$.'],
  src='MHT-CET 2021 · 22 Sep (M)')
Q(C, 11, 'Greatest integer function', r'If $f(x)=3[x]+5\{x+1\}$, where $[x]$ is greatest integer function of $x$ and $\{x\}$ is fractional part function of $x$, then $f(-1.32)=$',
  '-2.6', ['-4.6', '-7.4', '-1.6'],
  [r'$[-1.32] = -2$. $\{-1.32+1\} = \{-0.32\} = -0.32-(-1) = 0.68$.', r'$f(-1.32) = 3(-2)+5(0.68) = -6+3.4 = -2.6$.'],
  src='MHT-CET 2021 · 21 Sep (M)')

C = 'Differentiation'
Q(C, 12, 'Logarithmic differentiation', r'If $y=x^x+x^{\frac1x}$, then $\dfrac{dy}{dx}$ is equal to',
  r'$x^x(1+\log x)+x^{\frac1x}\left(\dfrac{1-\log x}{x^2}\right)$', [r'$x^x(1+\log x)+x^{\frac1x}\left(\dfrac{1+\log x}{x^2}\right)$', r'$x^x(1-\log x)+x^{\frac1x}\left(\dfrac{1-\log x}{x^2}\right)$', r'$x^x\log x+x^{\frac1x}\left(\dfrac{1-\log x}{x}\right)$'],
  [r'$\dfrac{d}{dx}x^x = x^x(1+\log x)$ (from $\log u = x\log x$).',
   r'For $v = x^{1/x}$: $\log v = \dfrac{\log x}{x} \Rightarrow \dfrac{v^{\prime}}{v} = \dfrac{1-\log x}{x^2}$. Add the two derivatives.'],
  src='MHT-CET 2025 · 20 Apr (M)')
Q(C, 12, 'Parametric differentiation', r'If $x=\log t,\ t>0$ and $y=\dfrac1t$ then $\dfrac{d^2y}{dx^2}=$',
  r'$\dfrac1t$', [r'$-\dfrac1t$', r'$t$', r'$\dfrac{1}{t^2}$'],
  [r'$t = e^x$, so $y = e^{-x}$.', r'$\dfrac{d^2y}{dx^2} = e^{-x} = \dfrac1t$.'],
  src='MHT-CET 2025 · 21 Apr (M)')

C = 'Differential Equations'
Q(C, 12, 'Homogeneous differential equation', r'The particular solution of differential equation $(x+y)\,dy+(x-y)\,dx=0$ at $x=y=1$ is',
  r'$\log(x^2+y^2)+2\tan^{-1}\left(\dfrac yx\right)=\log2+\dfrac{\pi}{2}$', [r'$\log(x^2+y^2)-2\tan^{-1}\left(\dfrac yx\right)=\log2-\dfrac{\pi}{2}$', r'$\log(x^2+y^2)+\tan^{-1}\left(\dfrac yx\right)=\log2+\dfrac{\pi}{4}$', r'$\log(x^2-y^2)+2\tan^{-1}\left(\dfrac yx\right)=\dfrac{\pi}{2}$'],
  [r'$\dfrac{dy}{dx} = \dfrac{y-x}{y+x}$. Put $y = vx$: $x\dfrac{dv}{dx} = -\dfrac{1+v^2}{1+v} \Rightarrow \dfrac{(1+v)\,dv}{1+v^2} = -\dfrac{dx}{x}$.',
   r'$\tfrac12\log(1+v^2)+\tan^{-1}v = -\log x+c$, i.e. $\log(x^2+y^2)+2\tan^{-1}\dfrac yx = C$.',
   r'At $(1,1)$: $C = \log2+\dfrac{\pi}{2}$.'],
  src='MHT-CET 2021 · 23 Sep (M)')
Q(C, 12, 'Variables separable', r'The general solution of the differential equation $\cos x\cdot\sin y\,dx+\sin x\cdot\cos y\,dy=0$ is',
  r'$\sin x\cdot\sin y=c$', [r'$\sin x+\sin y=c$', r'$\cos x\cdot\cos y=c$', r'$\tan x\cdot\tan y=c$'],
  [r'The left side is $d(\sin x\sin y)$ (product rule).', r'So $\sin x\sin y = c$.'],
  src='MHT-CET 2021 · 20 Sep (E)')
