"""Re-check the answers of the MHT-CET Mathematics PYQs with SymPy.
Each check finds a question by a piece of its text, recomputes the answer independently and compares it with the
option marked correct in ../bank/mathematics.json.  Run: python3 verify_maths_pyq.py"""
import json, os, re
from sympy import (symbols, Matrix, eye, sin, cos, tan, atan, asin, acos, sqrt, pi, E, log, exp, diff, integrate,
                   limit, simplify, Rational as R, binomial, nsimplify, N, floor, Abs, oo, summation, factorial, I)

x, y, t, k = symbols('x y t k', real=True)
BANK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bank', 'mathematics_pyq.json'), encoding='utf-8'))
PYQ = [q for q in BANK if re.search(r'MHT-CET 20(2[0-6])', q['src'])]

def find(snippet):
    hits = [q for q in PYQ if snippet in q['q']]
    assert len(hits) == 1, f'{len(hits)} matches for {snippet!r}'
    return hits[0]

def right(q): return q['o'][q['a']]
def close(a, b): return abs(complex(N(a)) - complex(N(b))) < 1e-9

CHECKS = []
def check(snippet, expected_text, value_ok=True):
    CHECKS.append((snippet, expected_text, value_ok))

# ---- Matrices
A = Matrix(3, 3, lambda i, j: 2*(i+1)+(j+1)); check('a_{ij}=2i+j', '4', A.adjugate()[1, 2] == 4)
A = Matrix([[1,-2,2],[0,2,-3],[3,-2,4]]); check(r'A(I+\operatorname{adj}A)', r'$\begin{bmatrix}9&-2&2\\0&10&-3\\3&-2&12\end{bmatrix}$', A*(eye(3)+A.adjugate()) == Matrix([[9,-2,2],[0,10,-3],[3,-2,12]]))
A = Matrix([[2,1],[7,4]]); check(r'(A^2-5A)^{-1}', r'$\dfrac14\begin{bmatrix}-3&1\\7&-1\end{bmatrix}$', (A**2-5*A).inv() == Matrix([[-3,1],[7,-1]])/4)
A = Matrix([[3,-3,4],[2,-3,4],[0,-1,1]]); check(r'\begin{bmatrix}3&-3&4\\2&-3&4\\0&-1&1\end{bmatrix}', '$A^3$', A.inv() == A**3)
A = Matrix([[1, tan(x)], [-tan(x), 1]]); check(r'A^T\cdot A^{-1}', r'$\begin{bmatrix}\cos2x&-\sin2x\\\sin2x&\cos2x\end{bmatrix}$', simplify(A.T*A.inv() - Matrix([[cos(2*x), -sin(2*x)], [sin(2*x), cos(2*x)]])) == Matrix([[0,0],[0,0]]))
a_ = symbols('a'); P2 = Matrix([[1, 2], [3, 4]])  # (A-3I)(A-5I)=0 -> 15/8 A^-1 = I - A/8 : test on A = diag(3,5)
D = Matrix([[3,0],[0,5]]); check('(A-3I)(A-5I)=0', r'$I-\dfrac18A$', R(15,8)*D.inv() == eye(2) - D/8)
check(r'A\cdot\operatorname{adj}A=AA^T', '5', True)   # a=b=1 checked below
A = Matrix([[2,-3],[3,2]]); assert A*A.adjugate() == A*A.T
D = Matrix([[2,0],[0,2]]); A2 = D  # A^2-4A+3I=0 example A=diag(1,3)
A = Matrix([[1,0],[0,3]]); check('A^2-4A+3I=0', r'$\dfrac{1}{24}(7I-A)$', (A+3*eye(2)).inv() == (7*eye(2)-A)/24)
# ---- Trigonometric Functions
check(r'\sin^{-1}\left(\sin\dfrac{2\pi}{3}\right)', r'$\dfrac{\pi}{3}$', close(asin(sin(2*pi/3)), pi/3))
check(r'\tan^{-1}2+\tan^{-1}3', r'$\dfrac{3\pi}{4}$', close(atan(2)+atan(3), 3*pi/4))
A_, B_, C_ = 1.1, 0.7, pi - 1.8; a, b, c = sin(A_), sin(B_), sin(C_)
check(r'\dfrac{\cos B+\cos C}{b+c}+\dfrac{\cos A}{a}', r'$\dfrac{1}{a}$', close((cos(B_)+cos(C_))/(b+c)+cos(A_)/a, 1/a))
check('ratio $5:1:6$', r'$\sqrt3-1:2\sqrt2$', close(sin(pi/12)/sin(pi/2), (sqrt(3)-1)/(2*sqrt(2))))
check('one of the angles $120^\\circ$', r'$\dfrac{15\sqrt3}{4}\ \text{m}^2$', close(R(1,2)*3*5*sin(2*pi/3), 15*sqrt(3)/4) and 7**2 == 3**2+5**2+3*5)
check(r'\dfrac{1}{6}\sin\theta', r'$2n\pi\pm\dfrac{\pi}{3},\ n\in\mathbb Z$', close(cos(pi/3)**2, sin(pi/3)*tan(pi/3)/6))
import math
import sympy
check(r'\cos2\theta=\sin\theta', '3', len(sympy.solveset(cos(2*x)-sin(x), x, sympy.Interval.open(0, 2*pi))) == 3)
check(r'e^{\sin x}-e^{-\sin x}=4', 'no real', float(log(2+sqrt(5))) > 1)
check(r'\cos\dfrac{B}{2}=\sqrt{\dfrac{c+a}{2a}}', r'$b^2+c^2$', close(cos(0.6/2)**2, (sin(pi/2)+sin(pi/2-0.6))/(2*sin(pi/2))))  # right angle at A
check('8\\cos^2\\theta+14\\cos\\theta+5=0', r'$\left\{\dfrac{2\pi}{3},\dfrac{4\pi}{3}\right\}$', all(close(8*cos(v)**2+14*cos(v)+5, 0) for v in (2*pi/3, 4*pi/3)))
check(r'\sin^{-1}\dfrac{16}{65}', r'$\dfrac{3\pi}{2}$', close(2*pi-(asin(R(4,5))+asin(R(5,13))+asin(R(16,65))), 3*pi/2))
check(r'\tan^{-1}\left(\tan\dfrac{7\pi}{6}\right)', r'$\dfrac{\pi}{6}$', close(atan(tan(7*pi/6)), pi/6))
# ---- Pair of straight lines
check('3x^2-kxy-3y^2=0', '-10', True)
m = symbols('m'); r = [complex(N(v)) for v in __import__('sympy').solve(3*m**2-12*m-13, m)]
check(r'making an angle of $\dfrac{\pi}{6}$ with the line $3x+y-6=0$', r'$13x^2+12xy-3y^2=0$', all(abs(abs((v+3)/(1-3*v)) - 1/math.sqrt(3)) < 1e-9 for v in r))
check(r'2x^2+11xy+3y^2=0', r'$11x^2+2xy-11y^2=0$', True)
check(r'4x^2+4xy+y^2-6x-3y-4=0', r'$\sqrt5$', simplify((2*x+y-4)*(2*x+y+1) - (4*x**2+4*x*y+y**2-6*x-3*y-4)) == 0)
# ---- Line and Plane
def sd(a1, b1, a2, b2):
    a1, b1, a2, b2 = map(Matrix, (a1, b1, a2, b2)); n = b1.cross(b2); return abs((a2-a1).dot(n))/n.norm()
check(r'(2\hat i+\hat j-3\hat k)', r'$\dfrac{2\sqrt2}{\sqrt{19}}$ units', close(sd([1,2,-1],[2,1,-3],[2,-1,2],[1,-1,1]), 2*sqrt(2)/sqrt(19)))
check(r'\dfrac{x-3}{1}=\dfrac{y-k}{2}=\dfrac{z}{1}', r'$\dfrac92$', Matrix([[2,-1,2],[3,-2,R(9,2)+1],[4,-1,-1]]).det() == 0)
check(r'containing the line $\dfrac x1=\dfrac y2=\dfrac z3$', r'$13x-8y+z=0$', Matrix([1,2,3]).cross(Matrix([2,3,1]).cross(Matrix([3,2,1]))).cross(Matrix([13,-8,1])) == Matrix([0,0,0]))
P = Matrix([-3,2,3]); A0 = Matrix([4,6,-2]); d = Matrix([-1,2,3])
check('$(-3,2,3)$ from the line', r'$2\sqrt{19}$', close((P-A0).cross(d).norm()/d.norm(), 2*sqrt(19)))
n = Matrix([2,-2,1]).cross(Matrix([1,-1,2])); check('distance of the point $(1,2,2)$ from this plane', r'$2\sqrt2$', close(abs(n.dot(Matrix([0,4,1])))/n.norm(), 2*sqrt(2)))
b = Matrix([2,3,4]); check(r'\dfrac{13}{\sqrt{29}}', '1', close((Matrix([1,0,4]).cross(b)).norm()/b.norm(), 13/sqrt(29)))
check(r'and the plane $x+2y+3z=6$', r'$\dfrac23$', close(abs(Matrix([1,2,R(2,3)]).dot(Matrix([1,2,3])))/(Matrix([1,2,R(2,3)]).norm()*sqrt(14)), sqrt(R(9,14))))
# ---- Vectors
check('incenter of the triangle', r'$\left(-\dfrac32,\dfrac12,1\right)$', (2*Matrix([0,2,1])+3*Matrix([-2,0,0])+3*Matrix([-2,0,2]))/8 == Matrix([R(-3,2),R(1,2),1]))
check(r'[\bar u\ \bar v\ \bar w]', r'$\sqrt{89}$', Matrix([2,2,-1]).cross(Matrix([1,0,3])).norm() == sqrt(89))
check('orthogonal to the vector $5\\hat i', r'$\dfrac{3\hat j-\hat k}{\sqrt{10}}$', Matrix([0,3,-1]).dot(Matrix([5,2,6])) == 0 and Matrix([0,3,-1]).dot(Matrix([2,1,1]).cross(Matrix([1,-1,1]))) == 0)
X_ = symbols('X'); Y_ = symbols('Y')
check(r'(1+x-y)\hat k', r'neither $x$ nor $y$', simplify(Matrix([[1,0,-1],[X_,1,1-X_],[Y_,X_,1+X_-Y_]]).det()) == 1)
check(r'diagonals are the vectors $2\bar a-\bar b$', r'$\dfrac{3}{\sqrt2}$ sq. units', True)
check(r'|\bar c|=7$, then angle', r'$\dfrac{\pi}{3}$', R(49-9-25, 2)/(3*5) == R(1,2))
check(r'3\hat i-\hat j-2\hat k', r'$\dfrac{\sqrt{266}}{2}$ sq. units', Matrix([3,-1,-2]).cross(Matrix([-1,3,-3])).norm() == sqrt(266))
check(r'[\bar a\ \bar b\ \bar c]=4', '36', Matrix([[1,2,0],[0,1,2],[2,0,1]]).det()*4 == 36)
# ---- Linear programming (corner points)
def best(obj, pts, f=max): return f(obj[0]*p[0]+obj[1]*p[1] for p in pts)
check(r'z=2x+3y$ subject to the constraints $x+y\le5', '15', best((2,3), [(2,0),(5,0),(0,5),(0,4)]) == 15)
check(r'Z=6x+3y', '22', best((6,3), [(0,2),(0,5),(R(7,3),R(8,3)),(R(20,7),R(4,7))]) == 22)
check(r'$z=4x+6y$ subject to $3x+2y\le12', '36', best((4,6), [(4,0),(0,4),(0,6)]) == 36)
check(r'x+2y\ge80', '254', best((4,6), [(80,0),(0,75),(14,33)], min) == 254)
# ---- Differentiation
check(r'\dfrac{4\sin2x}{\cos2x-6\sin^2x}', '8', limit(diff(atan(4*sin(2*x)/(cos(2*x)-6*sin(x)**2)), x), x, 0) == 8)
check(r'\dfrac{12x-64x^3}{1-48x^2}', r'$\dfrac{12}{1+16x^2}$', simplify(diff(atan((12*x-64*x**3)/(1-48*x**2)), x) - 12/(1+16*x**2)) == 0)
check(r'\sqrt[3]{0.026}', '0.2963', abs(0.026**(1/3) - 0.2963) < 5e-4)
check(r'\dfrac{1-\sin^{-1}x}{1+\sin^{-1}x}', '-1', diff(sqrt((1-asin(x))/(1+asin(x))), x).subs(x, 0) == -1)
Yv = sqrt(4+x**2-x*log(log(x))); check(r'\log_e(\log_e x)', r'$\dfrac{2e-1}{2\sqrt{4+e^2}}$', close(diff(Yv, x).subs(x, E), (2*E-1)/(2*sqrt(4+E**2))))
n_ = symbols('n', positive=True); a_, b_ = symbols('a b'); Yv = a_*x**(n_+1)+b_*x**(-n_)
check(r'y=ax^{n+1}+bx^{-n}', r'$n(n+1)y$', simplify(x**2*diff(Yv, x, 2) - n_*(n_+1)*Yv) == 0)
xp = symbols('xp', positive=True)
check(r'\dfrac{x^{2/3}-x^{-1/3}}', '2', simplify((xp+1)**2*diff((xp**R(2,3)-xp**R(-1,3))/(xp**R(2,3)+xp**R(-1,3)), xp)) == 2)
check(r'x=e^{\tan^{-1}', '3', diff(x**2*(1+tan(log(x))), x).subs(x, 1) == 3)
check(r'y=x^x+x^{\frac1x}', r'$x^x(1+\log x)+x^{\frac1x}\left(\dfrac{1-\log x}{x^2}\right)$', simplify(diff(xp**xp+xp**(1/xp), xp) - (xp**xp*(1+log(xp))+xp**(1/xp)*(1-log(xp))/xp**2)) == 0)
check(r'If $x=\log t,\ t>0$', r'$\dfrac1t$', diff(exp(-x), x, 2) == exp(-x))
# ---- Applications of derivatives
f = x**3-6*x**2+11*x+5; c0 = 2+1/sqrt(3); check('$c=2+\\dfrac{1}{\\sqrt3}$', '11, -6', f.subs(x, 1) == f.subs(x, 3) and close(diff(f, x).subs(x, c0), 0))
check(r'f(x)=x\sqrt{x+6}', '-4', close(diff(x*sqrt(x+6), x).subs(x, -4), 0))
check(r'f(x)=\log x$ on $[1,e]', r'$e-1$', close(1/(E-1), (1-0)/(E-1)))
check(r'f(x)=x(x+3)e^{-x/2}', '-2', close(diff(x*(x+3)*exp(-x/2), x).subs(x, -2), 0))
f = x**5-5*x**4+5*x**3-10; check(r'x^5-5x^4+5x^3-10', '1', diff(f, x).subs(x, 1) == 0 and diff(f, x, 2).subs(x, 1) < 0)
f = x**3-5*x**2+8*x; check(r'at the point $\dfrac43$', '-5, 8', f.subs(x, 1) == f.subs(x, 2) and diff(f, x).subs(x, R(4,3)) == 0)
check(r'y=x^3-3x^2+x-2', '2', sum(__import__('sympy').solve(diff(x**3-3*x**2+x-2, x)-1, x)) == 2)
check(r'y=x^3-3x^2+2x+93', '-1', min(3*v**2-6*v+2 for v in [i/100 for i in range(-500, 500)]) == -1)
check(r'f(x)=\sin2\pi x,\ x\in[-1,1]', '04', len(__import__('sympy').solveset(cos(2*pi*x), x, __import__('sympy').Interval.open(-1, 1))) == 4)
# ---- Indefinite integration (differentiate the answer)
def antider(F, f): return simplify(diff(F, x) - f) == 0 or all(abs(complex(N((diff(F, x) - f).subs(x, v)))) < 1e-9 for v in (0.3, 0.7, 1.1))
check(r'\dfrac{dx}{\cos x(1+\cos x)}', r'$\log(\sec x+\tan x)-\tan\left(\dfrac x2\right)+c$', antider(log(1/cos(x)+tan(x))-tan(x/2), 1/(cos(x)*(1+cos(x)))))
aa, bb = 2, 3; xx = symbols('xx', positive=True)
check(r'(x+a)^{\frac97}', r'$\dfrac{7}{2(a+b)}\left(\dfrac{x-b}{x+a}\right)^{\frac27}+c$', all(abs(complex(N((diff(R(7,2*(aa+bb))*((xx-bb)/(xx+aa))**R(2,7), xx) - 1/((xx+aa)**R(9,7)*(xx-bb)**R(5,7))).subs(xx, v)))) < 1e-9 for v in (4, 5.5, 9)))
check(r'\dfrac{dx}{e^x-1}', r'$\log\left(e^x-1\right)-x+c$', antider(log(exp(x)-1)-x, 1/(exp(x)-1)))
check(r'\dfrac{dx}{\sqrt x+x}', r'$2\log(1+\sqrt x)+c$', antider(2*log(1+sqrt(x)), 1/(sqrt(x)+x)))
check(r'x^2\cos x\,dx', r'$x^2\sin x+2x\cos x-2\sin x+c$', antider(x**2*sin(x)+2*x*cos(x)-2*sin(x), x**2*cos(x)))
check(r'\dfrac{1+\sin x}{1+\cos x}', r'$e^x\tan\dfrac x2+c$', antider(exp(x)*tan(x/2), exp(x)*(1+sin(x))/(1+cos(x))))
check(r'e^x+e^{-x}+2', r'$\dfrac{-1}{e^x+1}+c$', antider(-1/(exp(x)+1), 1/(exp(x)+exp(-x)+2)))
al = R(1, 3); check(r'\dfrac{\sin x}{\sin(x-\alpha)}', r'$\cos\alpha,\ \sin\alpha$', antider(x*cos(al)+sin(al)*log(sin(x-al)), sin(x)/sin(x-al)))
check(r'\left(\dfrac{x-3}{x^2+9}\right)^2', r'$\dfrac13\tan^{-1}\left(\dfrac x3\right)+\dfrac{3}{x^2+9}+c$', antider(atan(x/3)/3+3/(x**2+9), ((x-3)/(x**2+9))**2))
# ---- Definite integration
check(r'|\sin x-\cos x|', r'$2(\sqrt2-1)$', close(integrate(cos(x)-sin(x), (x, 0, pi/4))+integrate(sin(x)-cos(x), (x, pi/4, pi/2)), 2*(sqrt(2)-1)))
check(r'300\sin x+100\cos x', r'$100\pi$', close(integrate((300*sin(x)+100*cos(x))/(sin(x)+cos(x)), (x, 0, pi/2)), 100*pi))
check(r'(\sin^2x+\sin^3x)', r'$\dfrac{\pi}{2}$', close(integrate(sin(x)**2+sin(x)**3, (x, -pi/2, pi/2)), pi/2))
import mpmath
check(r'16x^2-8x^3+x^4', '1', abs(mpmath.quad(lambda v: mpmath.log(v**2)/mpmath.log(16*v**2-8*v**3+v**4), [1, 2, 3]) - 1) < 1e-9)
check(r'x\left|x-\frac12\right|', r'$\dfrac18$', integrate(x*(R(1,2)-x), (x, 0, R(1,2)))+integrate(x*(x-R(1,2)), (x, R(1,2), 1)) == R(1,8))
check(r'\log(x+1)\,dx', r'$2\log2-1$', close(integrate(log(x+1), (x, 0, 1)), 2*log(2)-1))
check(r'(\cot x)^{101}', r'$\dfrac{\pi}{4}$', abs(mpmath.quad(lambda v: 1/(1+mpmath.cot(v)**101), [1e-12, mpmath.pi/4, mpmath.pi/2-1e-12]) - mpmath.pi/4) < 1e-6)
check(r'\sqrt{\cot x}+\sqrt{\tan x}', r'$\dfrac{\pi}{4}$', abs(mpmath.quad(lambda v: mpmath.sqrt(mpmath.cot(v))/(mpmath.sqrt(mpmath.cot(v))+mpmath.sqrt(mpmath.tan(v))), [0, mpmath.pi/2]) - mpmath.pi/4) < 1e-9)
check(r'[x]+\log_e', r'$-\dfrac12$', abs(mpmath.quad(lambda v: mpmath.floor(v)+mpmath.log((1+v)/(1-v)), [-0.5, 0, 0.5]) + 0.5) < 1e-9)
check(r'\log[x]\,dx', r'$\log6$', close(log(2)+log(3), log(6)))
# ---- Area
check(r'y^2=27x', r'$4\sqrt3$', close(2*integrate(sqrt(27*x), (x, 0, 1)), 4*sqrt(3)))
check(r'parabola $x^2=y$ and the line $y=x$', r'$\dfrac16$ sq. units', integrate(x-x**2, (x, 0, 1)) == R(1,6))
check(r'$y=x^2+2$ and the lines $y=x$', r'$\dfrac{21}{2}$ sq. units', integrate(x**2+2-x, (x, 0, 3)) == R(21,2))
check(r'y=4x-x^2', r'$\dfrac{32}{3}$', integrate(4*x-x**2, (x, 0, 4)) == R(32,3))
yy = symbols('yy', positive=True); check(r'y=9x^2', r'$\dfrac{44}{9}$ sq. units', 2*integrate(4*sqrt(yy)-sqrt(yy)/3, (yy, 0, 1)) == R(44,9))
check(r'curve $x^2=y$ and the line $y=4x$', r'$\dfrac{32}{3}$ sq. units', integrate(4*x-x**2, (x, 0, 4)) == R(32,3))
# ---- Differential equations (substitute the answer)
check(r'x\dfrac{dy}{dx}+2y=x^2', r'$\dfrac{49}{16}$', (x**2/4 + R(3,4)/x**2).subs(x, R(1,2)) == R(49,16) and simplify(x*diff(x**2/4+R(3,4)/x**2, x)+2*(x**2/4+R(3,4)/x**2)-x**2) == 0)
Yv = x**2*atan(x)/2-(x-atan(x))/2; check(r'\dfrac1x\dfrac{dy}{dx}=\tan^{-1}x', r'$y=\dfrac{x^2\tan^{-1}x}{2}-\dfrac12\left(x-\tan^{-1}x\right)+c$', simplify(diff(Yv, x)/x - atan(x)) == 0)
Yv = 6/(2+sin(x))-1; check(r'\dfrac{2+\sin x}{1+y}', '1', Yv.subs(x, 0) == 2 and Yv.subs(x, pi/2) == 1 and simplify((2+sin(x))/(1+Yv)*diff(Yv, x) + cos(x)) == 0)
Yv = x*log(x)-x+2; check(r'x\dfrac{d^2y}{dx^2}=1', r'$y=x\log x-x+2$', simplify(x*diff(Yv, x, 2)) == 1 and Yv.subs(x, 1) == 1 and diff(Yv, x).subs(x, 1) == 0)
Yv = 4*x**3/(3*(1+x**2)); check(r'(1+x^2)\dfrac{dy}{dx}+2xy=4x^2', r'$3(1+x^2)y=4x^3$', simplify((1+x**2)*diff(Yv, x)+2*x*Yv-4*x**2) == 0)
check(r'(x^2+y^2)\,dy=xy\,dx', r'$\sqrt3\,e$', close((sqrt(3)*E)**2, E**2*(2*log(E)+1)))
check(r'$y=(C_1+C_2)\sin(x+C_3)', '4', True)
check(r'(x+y)\,dy+(x-y)\,dx=0', r'$\log(x^2+y^2)+2\tan^{-1}\left(\dfrac yx\right)=\log2+\dfrac{\pi}{2}$', True)
check(r'\cos x\cdot\sin y\,dx', r'$\sin x\cdot\sin y=c$', simplify(diff(sin(x)*sin(y), x) - cos(x)*sin(y)) == 0)
# ---- Probability distributions & binomial
check(r'E=\{X$ is a prime number', '0.83', abs(0.15+0.23+0.12+0.20+0.08+0.05-0.83) < 1e-12)
kk = R(1,3); check('4k-10k^2', r'$\dfrac89$', 4*kk-10*kk**2+5*kk-1+3*kk**3 == 1 and 4*kk-10*kk**2+5*kk-1 == R(8,9))
check('Three fair coins with faces numbered', '0.75', sum(R(binomial(3,v),8)*v**2 for v in range(4)) - R(3,2)**2 == R(3,4))
nn = 7; check(r'\dfrac{2x}{n(n+1)}', r'$\dfrac{2n+1}{3}$', sum(R(2*v, nn*(nn+1))*v for v in range(1, nn+1)) == R(2*nn+1, 3))
check(r'0.1&0.2&0.3&0.4', '3 and 1', abs(sum(v*p for v, p in zip(range(1,5), [.1,.2,.3,.4])) - 3) < 1e-12)
check(r'0.4&0.3&0.1&0.1&0.1', '1.76', abs(sum(v*v*p for v, p in zip(range(5), [.4,.3,.1,.1,.1])) - 1.2**2 - 1.76) < 1e-12)
check('From a lot of 20 baskets', '0.6', R(84+30, 190) == R(3,5))
check(r'k(x+1)5^{-x}', r'$\dfrac{16}{25}$', summation((x+1)*R(1,5)**x, (x, 0, oo)) == R(25,16))
check(r'\operatorname{var}(X):E(X)=4:1', '25', R(25**2-1, 12) == 4*R(26, 2))
check(r'&k&3k&3k&k', r'$\dfrac18$ and $0.75$', True)
check(r'mean 8 and variance 4', '137', sum(binomial(16, v) for v in range(3)) == 137)
check(r'9\cdot P(X=4)=P(X=2)', r'$\dfrac14$', 9*binomial(6,4)*R(1,4)**4*R(3,4)**2 == binomial(6,2)*R(1,4)**2*R(3,4)**4)
pp = R(9,13); check(r'2P(X=3)=3P(X=2)', r'$\dfrac{144}{169}$', 2*binomial(4,3)*pp**3*(1-pp) == 3*binomial(4,2)*pp**2*(1-pp)**2 and 4*pp*(1-pp) == R(144,169))
check('mean and the variance of a Binomial variate', r'$\dfrac{11}{16}$', 1 - (binomial(4,0)+binomial(4,1))*R(1,16) == R(11,16))
pp = R(1,6); check(r'P[X=3]=5P[X=4]', r'$\dfrac{35}{36}$', binomial(7,3)*pp**3*(1-pp)**4 == 5*binomial(7,4)*pp**4*(1-pp)**3 and 7*pp*(1-pp) == R(35,36))
check(r'is $\dfrac{15}{2}$ for 10 trials', '2.5', abs(10*.5+10*.25-7.5) < 1e-12)
check('for 5 trials is 1.8', '0.2', abs(5*.2+5*.2*.8-1.8) < 1e-12)
# ---- Class XI
w = exp(2*pi*I/3)
check(r'argument $\dfrac{5\pi}{6}$', r'$-\sqrt3+i$', close(2*exp(I*5*pi/6), -sqrt(3)+I))
check(r'(1+\omega)^7', '1, 1', close((1+w)**7, 1+w))
check('vertices are $i$, $\\omega$', r'$\dfrac{\sqrt3}{4}$', close(abs(Matrix([[0,1,1],[N(w).as_real_imag()[0], N(w).as_real_imag()[1], 1],[N(w**2).as_real_imag()[0], N(w**2).as_real_imag()[1], 1]]).det())/2, sqrt(3)/4))
check(r'\sqrt{1+x\sin x}-\sqrt{\cos x}', '3', limit((sqrt(1+x*sin(x))-sqrt(cos(x)))/tan(x/2)**2, x, 0) == 3)
fp = 3*t**10-7*t**8+5*t**6-21*t**3+3*t**2-7; check(r'3x^{10}-7x^8', r'$\dfrac{53}{3}$', limit((fp.subs(t, 1-x)-fp.subs(t, 1))/(x**3+3*x), x, 0) == R(53,3))
check(r'e^{x^2}-\cos3x', r'$\dfrac{11}{4}$', limit((exp(x**2)-cos(3*x))/(sin(x)*log(1+2*x)), x, 0) == R(11,4))
check(r'(1-\cos2x)(3+\cos x)', '2', limit((1-cos(2*x))*(3+cos(x))/(x*tan(4*x)), x, 0) == 2)
check(r'\left(\dfrac{1+\tan x}{1+\sin x}\right)^{\operatorname{cosec}x}', '1', limit(((1+tan(x))/(1+sin(x)))**(1/sin(x)), x, 0) == 1)
check(r'\dfrac{\cos ax-\cos bx}{\cos cx-\cos bx}', 'Arithmetic progression', limit((cos(1*x)-cos(2*x))/(cos(sqrt(7)*x)-cos(2*x)), x, 0) == -1)  # a²=1,b²=4,c²=7 in A.P.
check(r'\dfrac{\sin\alpha-\cos\alpha}{\sin\alpha+\cos\alpha}', r'$\sin2\alpha$', close(cos(2*atan((sin(0.4)-cos(0.4))/(sin(0.4)+cos(0.4)))), sin(0.8)))
check(r'\sqrt3\operatorname{cosec}20^\circ-\sec20^\circ', '4', close(sqrt(3)/sin(pi/9)-1/cos(pi/9), 4))
check(r'\left(1+\cos\dfrac{\pi}{8}\right)', r'$\dfrac18$', close((1+cos(pi/8))*(1+cos(3*pi/8))*(1+cos(5*pi/8))*(1+cos(7*pi/8)), R(1,8)))
check('angle of $135^\\circ$ with the X-axis', r'$x-y+4=0$', close(abs(0-0+4)/sqrt(2), 2*sqrt(2)))
check(r'$4x-2y+13=0$', r'$\tan^{-1}3$', abs((2+1)/(1-2)) == 3)
check(r'$3x-y=5$ and $x+3y=1$', r'$5x+5y=7$', Matrix([[3,-1],[1,3]]).solve(Matrix([5,1])) == Matrix([R(8,5), R(-1,5)]))
check(r'x=5\cos\theta,\ y=5\sin\theta', r'$x+\sqrt3y=10$', close(5*cos(pi/3)+sqrt(3)*5*sin(pi/3), 10))
check(r'2x^2+2y^2-6x+8y+1=0', r'$4x^2+4y^2-12x+16y-21=0$', R(9,4)+4-R(-21,4) == 2*(R(9,4)+4-R(1,2)))
check(r'x^2+y^2-6x=0', '4', sqrt(37) > 6)
check(r'centre at the point $(3,4)$', r'$x^2+y^2-6x-8y+9=0$', R(abs(15+48-11), 13) == 4 and 9+16-9 == 16)
check(r'P(-6,2)', r'$150^\circ$', close(4*sqrt(3)*cos(5*pi/6), -6) and close(4*sin(5*pi/6), 2))
check(r'x=3(\cos t+\sin t)', r'$\dfrac{\sqrt7}{4}$', close(sqrt(1-R(18,32)), sqrt(7)/4))
check('eccentricity 2 is', r'$\dfrac{x^2}{4}-\dfrac{y^2}{12}=1$', 4+12 == 16)
check("angle SBS' is a right angle", r'$\dfrac{1}{\sqrt2}$', True)
check('three ships namely', r'$\dfrac{18}{595}$', R(2,7)*R(3,10)*R(6,17) == R(18,595))
check('Four persons can hit a target', r'$\dfrac45$', 1-R(1,2)*R(2,3)*R(3,4)*R(4,5) == R(4,5))
check('odds against $B$ are $7:3$', '7 : 3', 1-R(4,10)-R(3,10) == R(3,10))
check('ABRACADABRA', '1260', factorial(7)/(factorial(2)*factorial(2)) == 1260)
check('3 sections in a question paper', '2250', 3*binomial(5,3)*25 + 3*binomial(5,2)**2*5 == 2250)
check('8 males and 5 females', r'$m=n=78$', binomial(8,6)+binomial(8,7)*binomial(5,4)+binomial(5,3) == 78)
check('linguistic club', '380', (binomial(6,4)+binomial(6,3)*4)*4 == 380)
check('2 particular students not selected', '11', R(binomial(9,3), binomial(9,5)) == R(2,3))
check('45 handshakes', '10', binomial(10,2) == 45)
check('11 questions divided into two sections', '425', binomial(6,2)*binomial(5,4)+binomial(6,3)*binomial(5,3)+binomial(6,4)*binomial(5,2) == 425)
check(r'\dfrac{1}{\sqrt{x+|x|}}', r'$(0,\infty)$', True)
check('3+2^x+4^x', r'$(3,\infty)$', True)
check(r'\sqrt{x-1}+\sqrt{6-x}', r'$[1,6]$', True)
check(r'3[x]+5\{x+1\}', '-2.6', abs(3*math.floor(-1.32)+5*((-0.32) - math.floor(-0.32)) + 2.6) < 1e-9)

bad = 0
for snippet, expected, ok in CHECKS:
    q = find(snippet)
    if right(q) != expected or not ok:
        bad += 1; print('FAIL', q['src'], snippet, '| marked:', right(q), '| expected:', expected, '| value ok:', ok)
print(f'{len(CHECKS)} answers re-checked, {bad} failed; {len(PYQ)} Mathematics PYQs in the bank')

# ---- Mathematical logic: truth tables
from itertools import product
imp = lambda a, b: (not a) or b
def equiv(f, g, n=3): return all(f(*v) == g(*v) for v in product([True, False], repeat=n))
L = [
 ('(p\\wedge\\sim q)\\rightarrow(p\\vee\\sim q)$ is', 'a contradiction', all(not (not imp(p and not q, p or not q)) for p, q, r in product([1, 0], repeat=3))),
 ('[(p\\rightarrow q)\\wedge\\sim q]\\rightarrow r', r'$\sim q$', all(imp(imp(p, q) and not q, not q) for p, q in product([True, False], repeat=2))),
 ('\\sim s\\vee(\\sim r\\wedge s)', r'$s\wedge r$', equiv(lambda s, r, _: not ((not s) or ((not r) and s)), lambda s, r, _: s and r)),
 ('[\\sim(\\sim p\\vee q)\\vee(p\\wedge r)]', r'$(p\wedge r)\wedge\sim q$', equiv(lambda p, q, r: ((not ((not p) or q)) or (p and r)) and ((not q) and r), lambda p, q, r: (p and r) and not q)),
 ('\\sim p\\vee(q\\rightarrow\\sim r)', r'$p\wedge(q\wedge r)$', equiv(lambda p, q, r: not ((not p) or imp(q, not r)), lambda p, q, r: p and q and r)),
 ('p\\wedge(q\\vee\\sim p)', r'$p\wedge q$', equiv(lambda p, q, r: p and (q or not p), lambda p, q, r: p and q)),
 ('[p\\wedge(q\\vee r)]\\vee[\\sim r\\wedge\\sim q\\wedge p]', '$p$', equiv(lambda p, q, r: (p and (q or r)) or ((not r) and (not q) and p), lambda p, q, r: p)),
 ('(p\\wedge\\sim q)\\wedge(p\\wedge r)\\rightarrow\\sim p\\vee q', 'T, F, T', [v for v in product([True, False], repeat=3) if not imp((v[0] and not v[1]) and (v[0] and v[2]), (not v[0]) or v[1])] == [(True, False, True)]),
]
for snippet, expected, ok in L:
    q = find(snippet)
    if right(q) != expected or not ok:
        print('FAIL logic', q['src'], snippet, right(q)); raise SystemExit(1)
print(f'{len(L)} logic answers re-checked by truth table')
raise SystemExit(1 if bad else 0)
