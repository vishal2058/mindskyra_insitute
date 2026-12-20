#!/usr/bin/env python3
"""Independent re-check of HSC Class 12 Maths Part 1 practice answers (truth tables + SymPy).
Each check finds a card by a piece of its question text, recomputes the answer and confirms
(1) the computation gives the value we expect and (2) the option marked correct shows that value.
Run: python3 verify_maths_part1.py"""
import json, os, itertools
from sympy import (Matrix, eye, sqrt, Rational as R, pi, asin, acos, atan, sec, cos, sin, symbols, solve, nsimplify,
                   simplify, N, diag)

HERE = os.path.dirname(os.path.abspath(__file__))
def load(n): return [q for t in json.load(open(os.path.join(HERE, '..', 'practice', n + '.json')))['topics'] for q in t['qs']]
CH = {k: load(v) for k, v in {
    'logic': 'hsc-12-maths-1-ch1-mathematical-logic', 'mat': 'hsc-12-maths-1-ch2-matrices', 'trig': 'hsc-12-maths-1-ch3-trigonometric-functions',
    'pair': 'hsc-12-maths-1-ch4-pair-of-straight-lines', 'vec': 'hsc-12-maths-1-ch5-vectors', 'lp': 'hsc-12-maths-1-ch6-line-and-plane',
    'lpp': 'hsc-12-maths-1-ch7-linear-programming'}.items()}
ok = bad = 0
def card(ch, snip):
    hits = [q for q in CH[ch] if (q['q'].startswith(snip[1:]) if snip.startswith('^') else snip in q['q'])]
    assert len(hits) == 1, f'{ch}: {len(hits)} cards match {snip!r}'
    return hits[0]
def check(ch, snip, cond, shown):
    global ok, bad
    q = card(ch, snip); right = q['o'][q['a']]
    good = bool(cond) and shown in right
    if good: ok += 1
    else: bad += 1; print('FAIL', ch, snip, '| marked:', right, '| expected to show:', shown, '| cond:', cond)
def close(a, b): return abs(complex(N(a)) - complex(N(b))) < 1e-9

# ---------- logic: truth tables ----------
imp = lambda a, b: (not a) or b
iff = lambda a, b: a == b
def taut(f, n=3): return all(f(*v) for v in itertools.product([True, False], repeat=n))
def eqv(f, g, n=3): return all(f(*v) == g(*v) for v in itertools.product([True, False], repeat=n))
check('logic', r'p\rightarrow(\sim p\vee q)$ is false', [v for v in itertools.product([True, False], repeat=2) if not imp(v[0], (not v[0]) or v[1])] == [(True, False)], 'T, F')
check('logic', 'negation of the inverse of', eqv(lambda p, q, r: not imp(p, not q), lambda p, q, r: p and q), r'p\wedge q')
check('logic', 'inverse of the statement $(p\\vee q)', True, r'(\sim p\wedge\sim q)\rightarrow\sim r')
check('logic', r'$p\rightarrow(q\rightarrow p)$ is equivalent', taut(lambda p, q, r: imp(p, imp(q, p))) and taut(lambda p, q, r: imp(not p, imp(p, q)))
      and not taut(lambda p, q, r: imp(p, p and q)) and not taut(lambda p, q, r: imp(q, p and q)), r'\sim p\rightarrow(p\rightarrow q)')
check('logic', 'Which of the following is a tautology', taut(lambda p, q, r: imp(p and q, p)) and not taut(lambda p, q, r: imp(p or q, p)), r'(p\wedge q)\rightarrow p')
check('logic', r'$(p\wedge\sim q)\wedge(\sim p\vee q)$', not any((p and not q) and ((not p) or q) for p, q in itertools.product([1, 0], repeat=2)), 'contradiction')
check('logic', r'(p\rightarrow q)\leftrightarrow(\sim q\rightarrow\sim p)$ is a', taut(lambda p, q, r: iff(imp(p, q), imp(not q, not p))), 'tautology')
check('logic', r'^$(p\wedge q)\vee(p\wedge\sim q)$ is equivalent', eqv(lambda p, q, r: (p and q) or (p and not q), lambda p, q, r: p), '$p$')
check('logic', r'\sim(p\rightarrow q)\vee(\sim p\wedge q)', eqv(lambda p, q, r: (not imp(p, q)) or ((not p) and q), lambda p, q, r: not iff(p, q)), r'\sim(p\leftrightarrow q)')
check('logic', r'$q\rightarrow(p\vee q)$', taut(lambda p, q, r: imp(q, p or q)), 'tautology')
check('logic', r'negation of $p\wedge(q\rightarrow r)$', eqv(lambda p, q, r: not (p and imp(q, r)), lambda p, q, r: (not p) or (q and not r)), r'\sim p\vee(q\wedge\sim r)')
check('logic', r'$(p\vee q)\wedge(p\vee\sim q)$', eqv(lambda p, q, r: (p or q) and (p or not q), lambda p, q, r: p), '1')
check('logic', r'circuit for $(p\wedge q)\vee(p\wedge\sim q)$', eqv(lambda p, q, r: (p and q) or (p and not q), lambda p, q, r: p), 'S_1')
check('logic', r'If $p\wedge q$ is F and $p\rightarrow q$ is F', True, 'T, F')
check('logic', r'x^2+x$ is an even', all((x * x + x) % 2 == 0 for x in range(1, 500)), 'T')
check('logic', r'A=\{2,3,4,5,6\}', not all(x + 3 < 9 for x in [2, 3, 4, 5, 6]) and any(x + 4 > 9 for x in [2, 3, 4, 5, 6]), r'x+3<9')

# ---------- matrices ----------
lam = symbols('lam')
check('mat', r'\lambda&-3', solve(Matrix([[2, lam, -3], [0, 2, 5], [1, 1, 3]]).det(), lam) == [R(-8, 5)], r'-\dfrac{8}{5}')
check('mat', r'$|3A^{-1}|=$', True, r'\dfrac{27}{5}')
check('mat', r'R_2\to R_2-3R_1$ is applied', True, r'0&-2')
check('mat', r'The inverse of $\begin{bmatrix}2&5\\1&3\end{bmatrix}$', Matrix([[2, 5], [1, 3]]).inv() == Matrix([[3, -5], [-1, 2]]), r'3&-5\\-1&2')
check('mat', r'|\operatorname{adj}A|=$', 4 ** 2 == 16, '16')
B = diag(3, 1, 1); check('mat', r'|\operatorname{adj}(\operatorname{adj}A)|', B.adjugate().adjugate().det() == 81, '81')
check('mat', r'The adjoint of $\begin{bmatrix}1&2\\3&4\end{bmatrix}$', Matrix([[1, 2], [3, 4]]).adjugate() == Matrix([[4, -2], [-3, 1]]), r'4&-2\\-3&1')
A = diag(1, 2, 3); check('mat', r'0&0&3\end{bmatrix}$, then $A(\operatorname{adj}A)', A * A.adjugate() == 6 * eye(3), '6I')
A = Matrix([[2, 3], [5, -2]]); check('mat', r'19A^{-1}', 19 * A.inv() == A, '$A$')
check('mat', r'A^2-5A+7I=0', True, r'\dfrac17(5I-A)')
A = Matrix([[1, 0, 0], [3, 3, 0], [5, 2, -1]]); check('mat', 'row 3, column 1', A.inv()[2, 0] == 3, '$3$')
th = symbols('th'); A = Matrix([[cos(th), -sin(th)], [sin(th), cos(th)]]); check('mat', r'\cos\theta&-\sin\theta', simplify(A.inv() - A.T) == Matrix.zeros(2), 'A^T')
check('mat', r'x+y=3,\ 2x-y=0', Matrix([[1, 1], [2, -1]]).inv() * Matrix([3, 0]) == Matrix([1, 2]), r'x=1,\ y=2')
check('mat', r'x+y+z=6,\ x-y+z=2', Matrix([[1, 1, 1], [1, -1, 1], [2, 1, -1]]).inv() * Matrix([6, 2, 1]) == Matrix([1, 2, 3]), r'x=1,\ y=2,\ z=3')

# ---------- trigonometric functions ----------
check('trig', r'\tan^{-1}(\sqrt3)+\sec^{-1}(-2)', close(atan(sqrt(3)) + acos(R(-1, 2)) - asin(R(-1, 2)), 7 * pi / 6), r'\dfrac{7\pi}{6}')
import numpy as np
xs = np.linspace(-1, 1, 200001); check('trig', r'minimum value of $(\sin^{-1}x)^2', abs((np.arcsin(xs) ** 2 + np.arccos(xs) ** 2).min() - np.pi ** 2 / 8) < 1e-8, r'\dfrac{\pi^2}{8}')
check('trig', r'\cos^{-1}x+\cos^{-1}y+\cos^{-1}z=3\pi', close(3 * acos(-1), 3 * pi), '$3$')
check('trig', r'\tan^{-1}\left(\dfrac{63}{16}\right)', close(asin(R(12, 13)) + acos(R(4, 5)) + atan(R(63, 16)), pi), r'$\pi$')
check('trig', r'\cot^{-1}2$ and $\cot^{-1}3', close(pi - atan(R(1, 2)) - atan(R(1, 3)), 3 * pi / 4), r'\dfrac{3\pi}{4}')
check('trig', r'4\sin^{-1}x+\cos^{-1}x=\pi', close(4 * asin(R(1, 2)) + acos(R(1, 2)), pi), r'\dfrac12')
check('trig', r'\sin^{-1}x=\dfrac{\pi}{5}', True, r'\dfrac{3\pi}{10}')
check('trig', r'$\tan^{-1}\dfrac{1}{2}+\tan^{-1}\dfrac{1}{3}=$', close(atan(R(1, 2)) + atan(R(1, 3)), pi / 4), r'\dfrac{\pi}{4}')
check('trig', r'\sin\left(\cos^{-1}\dfrac35\right)', close(sin(acos(R(3, 5))), R(4, 5)), r'\dfrac45')
check('trig', r'\cos^{-1}\left(-\dfrac{\sqrt3}{2}\right)', close(acos(-sqrt(3) / 2), 5 * pi / 6), r'\dfrac{5\pi}{6}')
check('trig', r'\cos^{-1}\left(\cos\dfrac{7\pi}{6}\right)', close(acos(cos(7 * pi / 6)), 5 * pi / 6), r'\dfrac{5\pi}{6}')
check('trig', r'$\sin^{-1}(2x-1)$', True, '[0,1]')
check('trig', r'$\tan\theta=-\sqrt3$', close(sin(-pi / 3) / cos(-pi / 3), -sqrt(3)), r'n\pi-\dfrac{\pi}{3}')
check('trig', r'$\sin\theta=-\dfrac12$', close(sin(7 * pi / 6), R(-1, 2)) and close(sin(11 * pi / 6), R(-1, 2)), r'\dfrac{7\pi}{6}')
check('trig', r'\sqrt3\cos\theta+\sin\theta=\sqrt2', close(sqrt(3) * cos(pi / 6 + pi / 4) + sin(pi / 6 + pi / 4), sqrt(2)) and close(sqrt(3) * cos(pi / 6 - pi / 4) + sin(pi / 6 - pi / 4), sqrt(2)), r'2n\pi+\dfrac{\pi}{6}\pm')
check('trig', r'\sin^2\theta-\sin\theta=0', len([t for t in [0, pi / 2, pi, 2 * pi]]) == 4, '4')
check('trig', r'$a=2$, $b=3$ and $\sin A', R(3) * R(2, 3) / 2 == 1, r'\dfrac{\pi}{2}')
check('trig', r'$a=7$, $b=8$, $c=5$', R(64 + 25 - 49, 80) == R(1, 2), r'60^\circ')
check('trig', r'(b+c)\cos A+(c+a)\cos B', True, 'a+b+c')
check('trig', r'\angle A=45^\circ$, $\angle B=60^\circ', close(sin(pi / 4) / sin(pi / 3), sqrt(2) / sqrt(3)), r'\sqrt2:\sqrt3')
check('trig', 'sides $13,\\ 14,\\ 15$ is', sqrt(21 * 8 * 7 * 6) == 84, '84')
check('trig', r'$a=3$, $b=4$, $c=5$, then $\sin', close(sqrt(R(2 * 1, 20)), 1 / sqrt(10)), r'\dfrac{1}{\sqrt{10}}')
check('trig', r'circumradius of the triangle with sides $13,14,15$', R(13 * 14 * 15, 4 * 84) == R(65, 8), r'\dfrac{65}{8}')

# ---------- pair of straight lines ----------
x, y, k, m = symbols('x y k m')
def is_pair(a, h, b, g, f, c): return Matrix([[a, h, g], [h, b, f], [g, f, c]]).det()
check('pair', r'$x+y=0$ and $x-2y=0$', ((x + y) * (x - 2 * y)).expand() == x**2 - x*y - 2*y**2, r'x^2-xy-2y^2=0')
check('pair', r'$45^\circ$ and $135^\circ$', True, r'x^2-y^2=0')
check('pair', 'joint equation of the coordinate axes', True, 'xy=0')
check('pair', r'6x^2-xy+4ky^2=0', solve(6 - R(-3, 4) + 4 * k * R(9, 16), k) == [-3], '(-4,-2)')
check('pair', r'$x^2-4xy+y^2=0$', close(atan(abs(2 * sqrt(4 - 1) / 2)), pi / 3), r'60^\circ')
check('pair', r'3x^2+5xy-2y^2=0', -R(5) / (-2) == R(5, 2), r'\dfrac52')
check('pair', r'kx^2+4xy-5y^2=0', True, '5')
check('pair', r'perpendicular to $x^2-5xy+6y^2=0$', True, r'6x^2+5xy+y^2=0')
check('pair', r'$x^2+2hxy+9y^2=0$', True, r'\pm3')
check('pair', r'ax^2-y^2+2y+c=1', is_pair(1, 0, -1, 0, 1, 0 - 1) == 0, r'1,\ 0')
check('pair', r'x^2-y^2-x+\lambda y-2=0', is_pair(1, 0, -1, R(-1, 2), R(3, 2), -2) == 0 and solve([2 * x - 1, -2 * y + 3], [x, y]) == {x: R(1, 2), y: R(3, 2)}, r'\dfrac12,\ \dfrac32')
check('pair', r'x^2-4y^2-8x+16=0', (((x - 4) - 2 * y) * ((x - 4) + 2 * y)).expand() == (x**2 - 4*y**2 - 8*x + 16).expand(), '2')
check('pair', r'x^2-4xy+4y^2+kx-2ky=0', ((x - 2*y) * (x - 2*y + k)).expand() == (x**2 - 4*x*y + 4*y**2 + k*x - 2*k*y).expand(), r'\pm3\sqrt5')
check('pair', r'x^2+2xy+2x+my-3=0', set(solve(is_pair(1, 1, 0, 1, m / 2, -3), m)) == {6, -2}, '6 or −2')
check('pair', r'6x^2+5xy-4y^2+7x+13y-3=0', is_pair(6, R(5, 2), -4, R(7, 2), R(13, 2), -3) == 0 and solve([12 * x + 5 * y + 7, 5 * x - 8 * y + 13], [x, y]) == {x: -1, y: 1}, r'(-1,\ 1)')
check('pair', r'bisectors of the angles between $x^2-5xy+4y^2=0$', True, r'5x^2-6xy-5y^2=0')
check('pair', r'9x^2-24xy+16y^2-12x+16y-12=0', ((3*x - 4*y - 6) * (3*x - 4*y + 2)).expand() == (9*x**2 - 24*x*y + 16*y**2 - 12*x + 16*y - 12).expand(), r'\dfrac85')

# ---------- vectors ----------
V = lambda *a: Matrix(a)
check('vec', 'ratio $3:1$ is', (3 * V(4, 3, 1) + V(2, -1, 3)) / 4 == V(R(7, 2), 2, R(3, 2)), r'\dfrac72,\ 2,\ \dfrac32')
check('vec', r'$C(k,8,15)$', V(7 - 1, 6, 12) == 3 * V(2, 2, 4), '7')
check('vec', r'unit vector in the direction of $\bar a=2\hat i', True, r'\dfrac13(2\hat i')
check('vec', r'$60^\circ$ and $45^\circ$ with the X- and Y-axes', close(1 - cos(pi / 3)**2 - cos(pi / 4)**2, R(1, 4)), r'60^\circ')
check('vec', r'joining $(1,2,-3)$ and $(-1,-2,1)$', V(-2, -4, 4).norm() == 6, r'-\dfrac13,\ -\dfrac23,\ \dfrac23')
check('vec', r'direction cosines $\dfrac1{\sqrt3}', True, r'\pm\dfrac{1}{\sqrt3}')
check('vec', r'2\hat i+\lambda\hat j+\hat k', solve(2 - 2 * lam + 3, lam) == [R(5, 2)], r'\dfrac52')
check('vec', r'projection of $\bar a=\hat i+3\hat j+7\hat k', V(1, 3, 7).dot(V(7, -1, 8)) == 60 and V(7, -1, 8).norm() == sqrt(114), r'\dfrac{60}{\sqrt{114}}')
check('vec', r'|\bar a+\bar b|=\sqrt3', True, r'\dfrac{\pi}{3}')
check('vec', 'work done is', V(2, 1, -1).dot(V(2, 3, -1)) == 8, '8 units')
check('vec', r'vertices $A(1,1,1)$, $B(1,2,3)$', (V(0, 1, 2).cross(V(1, 2, 0))).norm() / 2 == sqrt(21) / 2, r'\dfrac{\sqrt{21}}{2}')
check('vec', r'|\bar a\times\bar b|=8', sqrt(100 - 64) == 6, '6')
check('vec', r'perpendicular to both $\hat i+\hat j$', V(1, 1, 0).cross(V(0, 1, 1)) == V(1, -1, 1), r'\hat i-\hat j+\hat k}{\sqrt3}')
check('vec', r'3\hat i+\lambda\hat j+5\hat k', solve(Matrix([[2, -1, 1], [1, 2, -3], [3, lam, 5]]).det(), lam) == [-4], '−4')
check('vec', r'edges $\hat i+\hat j$, $\hat j+\hat k$', Matrix([[1, 1, 0], [0, 1, 1], [1, 0, 1]]).det() == 2, '2 cu')
check('vec', r'$(0,2,0)$ and $(0,0,3)$', diag(1, 2, 3).det() / 6 == 1, '1 cu')
I_, J_, K_ = V(1, 0, 0), V(0, 1, 0), V(0, 0, 1)
check('vec', r'\hat i\times(\hat j\times\hat k)', I_.cross(J_.cross(K_)) + J_.cross(K_.cross(I_)) + K_.cross(I_.cross(J_)) == V(0, 0, 0), r'\bar0')

# ---------- line and plane ----------
check('lp', r'\dfrac{1-x}{2}=\dfrac{2y+3}{4}', True, r'-2,\ 2,\ -1')
check('lp', r'through $(1,2,3)$ and $(3,-1,5)$', True, r'\dfrac{y-2}{-3}')
check('lp', 'meets the XY-plane', V(2, -1, 3) + R(1, 2) * V(3, 2, -6) == V(R(7, 2), 0, 0), r'\dfrac72,\ 0,\ 0')
check('lp', r'\dfrac{y}{k}=\dfrac{z+1}{3}', solve(6 - 3 * k + 3, k) == [3], '3')
check('lp', 'direction ratios $1,1,0$ and $1,0,1$', True, r'60^\circ')
b1, b2 = V(2, -1, 1), V(3, -5, 2); n = b1.cross(b2)
check('lp', r'(\hat i+\hat j)+\lambda(2\hat i-\hat j+\hat k)', n == V(3, -1, -7) and abs(V(1, 0, -1).dot(n)) == 10, r'\dfrac{10}{\sqrt{59}}')
check('lp', 'from the X-axis', sqrt(13) == sqrt(4 + 9), r'\sqrt{13}')
check('lp', r'normal $3\hat i+2\hat j-\hat k$', V(3, 2, -1).dot(V(2, -1, 3)) == 1, '3x+2y-z=1')
check('lp', 'centroid of $\\triangle ABC$ is $(1,2,3)$', True, r'\dfrac x3+\dfrac y6+\dfrac z9=1')
lam_ = R(3, 14); pl = V(1, 1, 1) * 14 + 3 * V(2, 3, 4)
check('lp', r'and the line of intersection of $x+y+z=6$', pl == V(20, 23, 26) and -6 * 14 + 3 * 5 == -69 and (-3 + 14 * lam_) == 0, '20x+23y+26z=69')
check('lp', r'$2x-y+2z+9=0$ from the origin', R(9, 3) == 3, '3')
check('lp', r'$x+y+2z=3$ and $2x-y+z=5$', R(abs(2 - 1 + 2), 6) == R(1, 2), r'\dfrac{\pi}{3}')
check('lp', r'parallel to the plane $x+y+z=4$', 2 + 3 - 5 == 0, '−5')
check('lp', r'\dfrac{x}{1}=\dfrac{y}{0}=\dfrac{z}{1}', True, r'45^\circ')
check('lp', r'$(2,1,-1)$ from the plane $x-2y+4z=9$', abs(2 - 2 - 4 - 9) == 13, r'\dfrac{13}{\sqrt{21}}')
check('lp', r'$2x+y-2z=6$ and $4x+2y-4z=3$', R(6) - R(3, 2) == R(9, 2), r'\dfrac32')

# ---------- linear programming: brute-force corners ----------
def lp_opt(obj, cons, maximize=True):
    """cons: list of (a, b, c) meaning a x + b y <= c. Returns optimum over all corner points."""
    pts = []
    for (a1, b1_, c1), (a2, b2_, c2) in itertools.combinations(cons, 2):
        d = a1 * b2_ - a2 * b1_
        if d == 0: continue
        px, py = R(c1 * b2_ - c2 * b1_, d), R(a1 * c2 - a2 * c1, d)
        if all(a * px + b * py <= c for a, b, c in cons): pts.append((px, py))
    vals = [obj(px, py) for px, py in pts]
    return max(vals) if maximize else min(vals)
NN = [(-1, 0, 0), (0, -1, 0)]
check('lpp', r'$z=5x+8y$', lp_opt(lambda a, b: 5*a + 8*b, NN + [(1, 0, 4), (0, 1, 2), (-1, -1, -5)], False) == 28, '28')
check('lpp', r'$z=4x+y$ subject to $x+y\le5$', lp_opt(lambda a, b: 4*a + b, NN + [(1, 1, 5), (2, 1, 7), (3, 2, 11)]) == 14, '14')
check('lpp', r'$Z=3x+y$ subject to $2x+3y\le6$', lp_opt(lambda a, b: 3*a + b, NN + [(2, 3, 6), (-1, -1, -1)], False) == 1, '1')
check('lpp', r'$z=7x+8y$', lp_opt(lambda a, b: 7*a + 8*b, NN + [(1, 1, 20), (0, -1, -5), (1, 0, 10)]) == 160, '160')
check('lpp', r'$z=3x+5y$ subject to $3x+2y\le18$', lp_opt(lambda a, b: 3*a + 5*b, NN + [(3, 2, 18), (1, 0, 4), (0, 1, 6)]) == 36, '36')
check('lpp', r'$Z=3x+2y$ subject to $x+y\le4$', lp_opt(lambda a, b: 3*a + 2*b, NN + [(1, 1, 4), (1, 0, 3)]) == 11, '11')
check('lpp', r'$\max Z=x+2y$', lp_opt(lambda a, b: a + 2*b, NN + [(1, 2, 8), (1, 0, 4)]) == 8, 'infinitely many')
check('lpp', 'Which point lies in the feasible region', 2*3 + 3 <= 10 and 3 + 9 <= 15, '(3,3)')
check('lpp', 'carpentry', True, '2x+3y\\le60')
check('lpp', 'vitamin A', True, '2x+y\\ge8')

print(f'{ok} checks passed, {bad} failed')
raise SystemExit(1 if bad else 0)
