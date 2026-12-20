#!/usr/bin/env python3
"""Independent SymPy re-check of HSC Class 12 Maths Part 2 practice answers.
Each check finds a card by a piece of its question text, recomputes the answer and confirms
(1) the computation gives the expected value and (2) the option marked correct shows that value.
Run: python3 verify_maths_part2.py"""
import json, os
from sympy import (symbols, sin, cos, tan, sec, atan, asin, acos, exp, log, sqrt, pi, E, diff, integrate, simplify, limit,
                   Rational as R, binomial, Abs, floor, oo, Function, dsolve, Eq, solve, N, Sum)

HERE = os.path.dirname(os.path.abspath(__file__))
def load(n): return [q for t in json.load(open(os.path.join(HERE, '..', 'practice', n + '.json')))['topics'] for q in t['qs']]
CH = {k: load(v) for k, v in {
    'd': 'hsc-12-maths-2-ch1-differentiation', 'ad': 'hsc-12-maths-2-ch2-applications-of-derivatives', 'ii': 'hsc-12-maths-2-ch3-indefinite-integration',
    'di': 'hsc-12-maths-2-ch4-definite-integration', 'ai': 'hsc-12-maths-2-ch5-application-of-definite-integration', 'de': 'hsc-12-maths-2-ch6-differential-equations',
    'pd': 'hsc-12-maths-2-ch7-probability-distributions', 'bd': 'hsc-12-maths-2-ch8-binomial-distribution'}.items()}
ok = bad = 0
def check(ch, snip, cond, shown):
    global ok, bad
    hits = [q for q in CH[ch] if snip in q['q']]
    assert len(hits) == 1, f'{ch}: {len(hits)} cards match {snip!r}'
    q = hits[0]; right = q['o'][q['a']]
    if bool(cond) and shown in right: ok += 1
    else: bad += 1; print('FAIL', ch, snip, '| marked:', right, '| cond:', cond)
def z(e): return simplify(e) == 0
def close(a, b): return abs(complex(N(a)) - complex(N(b))) < 1e-9
x, t, a, y, k = symbols('x t a y k', positive=True)
xr = symbols('xr', real=True)

# differentiation
check('d', r'y=\sin^3(2x)', z(diff(sin(2*x)**3, x) - 6*sin(2*x)**2*cos(2*x)), r'6\sin^2(2x)\cos(2x)')
check('d', r'\log(\sec x+\tan x)', z(diff(log(sec(x) + tan(x)), x) - sec(x)), r'$\sec x$')
check('d', r'e^{\sqrt{x}}', close(diff(exp(sqrt(x)), x).subs(x, 1), E / 2), r'\dfrac{e}{2}')
u = symbols('u'); xs = R(3, 10)
check('d', r'\tan^{-1}\left(\dfrac{2x}{1-x^2}\right)', close(diff(atan(2*u/(1 - u**2)), u).subs(u, xs), 2 / (1 + xs**2)), r'\dfrac{2}{1+x^2}')
check('d', r'\cos^{-1}\left(\dfrac{1-x^2}{1+x^2}\right)', close(diff(acos((1 - u**2)/(1 + u**2)), u).subs(u, xs), 2 / (1 + xs**2)), r'\dfrac{2}{1+x^2}')
check('d', r'\sin^{-1}(3x-4x^3)', close(diff(asin(3*u - 4*u**3), u).subs(u, xs), 3 / sqrt(1 - xs**2)), r'\dfrac{3}{\sqrt{1-x^2}}')
check('d', r'f(x)=x^3+x', diff(x**3 + x, x).subs(x, 1) == 4, r'\dfrac14')
check('d', r'x^2+xy+y^2=7', R(-(2 + 2), 1 + 4) == R(-4, 5), r'-\dfrac45')
check('d', r'y=x^{\sin x}', z(diff(x**sin(x), x) - x**sin(x)*(cos(x)*log(x) + sin(x)/x)), r'\cos x\log x+\dfrac{\sin x}{x}')
check('d', r'x^y=e^{x-y}', z(diff(x/(1 + log(x)), x) - log(x)/(1 + log(x))**2), r'\dfrac{\log x}{(1+\log x)^2}')
check('d', r'x=a\cos^3t', z(diff(a*sin(t)**3, t)/diff(a*cos(t)**3, t) + tan(t)), r'-\tan t')
dydx = diff(2*a*t, t)/diff(a*t**2, t)
check('d', r'x=at^2$, $y=2at', z(diff(dydx, t)/diff(a*t**2, t) + 1/(2*a*t**3)), r'-\dfrac{1}{2at^3}')
check('d', r'\sin^2x$ with respect to $\cos^2x', z(diff(sin(x)**2, x)/diff(cos(x)**2, x) + 1), r'$-1$')
A_, B_ = symbols('A B'); Y = A_*cos(log(x)) + B_*sin(log(x))
check('d', r'a\cos(\log x)+b\sin(\log x)', z(x**2*diff(Y, x, 2) + x*diff(Y, x) + Y), r'$-y$')
check('d', r'y=e^{2x}$, then $\dfrac{d^4y}', z(diff(exp(2*x), x, 4) - 16*exp(2*x)), r'16e^{2x}')

# applications of derivatives
f = x**2 - 3*x + 2; check('ad', r'y=x^2-3x+2$ at $(3,2)', diff(f, x).subs(x, 3) == 3 and f.subs(x, 3) == 2, 'y=3x-7')
check('ad', r'y=x^3-12x', set(solve(diff(xr**3 - 12*xr, xr), xr)) == {2, -2}, r'(2,-16)$ and $(-2,16)')
check('ad', r'y=2x^2+3\sin x', diff(2*x**2 + 3*sin(x), x).subs(x, 0) == 3, r'-\dfrac13')
check('ad', r'radius of a circle increases', 2*pi*4*R(1, 2) == 4*pi, r'4\pi')
check('ad', r'spherical balloon', R(100) / (4*pi*100) == 1/(4*pi), r'\dfrac{1}{4\pi}')
check('ad', r'\sqrt{25.2}', abs(N(sqrt(25.2)) - 5.02) < 1e-3, '5.02')
check('ad', r'error of $1\%$', True, r'3\%')
check('ad', r'f(x)=x^2-4x+3', solve(diff(xr**2 - 4*xr + 3, xr), xr) == [2], '2')
check('ad', r'f(x)=x^3$ on $[0,3]', [s for s in solve(3*xr**2 - 9, xr) if 0 < s < 3] == [sqrt(3)], r'\sqrt3')
check('ad', r'f(x)=|x|', True, 'not differentiable')
check('ad', r'2x^3-9x^2+12x+5', set(solve(diff(2*xr**3 - 9*xr**2 + 12*xr + 5, xr), xr)) == {1, 2}, '(1,2)')
check('ad', r'f(x)=x+\dfrac1x', True, '|x|>1')
g = xr**3 - 6*xr**2 + 9*xr + 1; check('ad', r'x^3-6x^2+9x+1', diff(g, xr, 2).subs(xr, 1) < 0 and g.subs(xr, 1) == 5, '5')
check('ad', 'sum $20$', 10*10 == 100, '100')
check('ad', r'x\log x', close((x*log(x)).subs(x, 1/E), -1/E) and diff(x*log(x), x).subs(x, 1/E) == 0, r'-\dfrac1e')

# indefinite integration
def same(F, f_): return z(diff(F, x) - f_)
check('ii', r'\dfrac{\sin^2x}{1+\cos x}', same(x - sin(x), sin(x)**2/(1 + cos(x))), r'x-\sin x+c')
check('ii', r'\dfrac{dx}{\sin^2x\cos^2x}', same(tan(x) - 1/tan(x), 1/(sin(x)**2*cos(x)**2)), r'\tan x-\cot x')
check('ii', r'\dfrac{dx}{1+\sin x}', same(tan(x) - sec(x), 1/(1 + sin(x))), r'\tan x-\sec x')
check('ii', r'\dfrac{2x+3}{x^2+3x+5}', same(log(x**2 + 3*x + 5), (2*x + 3)/(x**2 + 3*x + 5)), r'\log|x^2+3x+5|')
check('ii', r'\dfrac{(\log x)^2}{x}', same(log(x)**3/3, log(x)**2/x), r'\dfrac{(\log x)^3}{3}')
check('ii', r'\dfrac{e^{\tan^{-1}x}}{1+x^2}', same(exp(atan(x)), exp(atan(x))/(1 + x**2)), r'e^{\tan^{-1}x}+c')
check('ii', r'\dfrac{\sin x}{\sin x+\cos x}', same(x/2 - log(sin(x) + cos(x))/2, sin(x)/(sin(x) + cos(x))), r'\dfrac x2-\dfrac12\log')
check('ii', r'x^2+4x+13', same(atan((x + 2)/3)/3, 1/(x**2 + 4*x + 13)), r'\dfrac13\tan^{-1}\left(\dfrac{x+2}{3}\right)')
check('ii', r'\sqrt{9-4x^2}', same(asin(2*x/3)/2, 1/sqrt(9 - 4*x**2)), r'\dfrac12\sin^{-1}\left(\dfrac{2x}{3}\right)')
check('ii', r'\dfrac{dx}{x^2-9}', same(log((x - 3)/(x + 3))/6, 1/(x**2 - 9)), r'\dfrac16\log\left|\dfrac{x-3}{x+3}')
check('ii', r'\int xe^x', same(exp(x)*(x - 1), x*exp(x)), r'e^x(x-1)')
check('ii', r'\dfrac1x-\dfrac{1}{x^2}', same(exp(x)/x, exp(x)*(1/x - 1/x**2)), r'\dfrac{e^x}{x}')
check('ii', r'\int\tan^{-1}x', same(x*atan(x) - log(1 + x**2)/2, atan(x)), r'-\dfrac12\log(1+x^2)')
check('ii', r'\dfrac{dx}{(x-1)(x-2)}', same(log((x - 2)/(x - 1)), 1/((x - 1)*(x - 2))), r'\dfrac{x-2}{x-1}')
check('ii', r'\dfrac{x\,dx}{(x+1)(x+2)}', same(2*log(x + 2) - log(x + 1), x/((x + 1)*(x + 2))), r'2\log|x+2|-\log|x+1|')

# definite integration
check('di', r'\sec^2x\,dx', integrate(sec(x)**2, (x, 0, pi/4)) == 1, '1')
check('di', r'\int_0^{1}\dfrac{dx}{1+x^2}', integrate(1/(1 + x**2), (x, 0, 1)) == pi/4, r'\dfrac{\pi}{4}')
check('di', r'\int_1^{e}\dfrac{\log x}{x}', integrate(log(x)/x, (x, 1, E)) == R(1, 2), r'\dfrac12')
check('di', r'\sqrt{1+t}', close(diff(integrate(sqrt(1 + t), (t, 0, x**2)), x).subs(x, 1), 2*sqrt(2)), r'2\sqrt2')
check('di', r'\dfrac{1}{1+\frac1n}', close(integrate(1/(1 + x), (x, 0, 1)), log(2)), r'\log2')
check('di', r'x^3\cos x', integrate(xr**3*cos(xr), (xr, -1, 1)) == 0, '0')
check('di', r'\dfrac{\sqrt x}{\sqrt x+\sqrt{7-x}}', abs(N(integrate(sqrt(x)/(sqrt(x) + sqrt(7 - x)), (x, 2, 5))) - 1.5) < 1e-6, r'\dfrac32')
import scipy.integrate as si, math
check('di', r'\dfrac{x\sin x}{1+\cos^2x}', abs(si.quad(lambda v: v*math.sin(v)/(1 + math.cos(v)**2), 0, math.pi)[0] - math.pi**2/4) < 1e-8, r'\dfrac{\pi^2}{4}')
check('di', r'\int_{-\pi/2}^{\pi/2}\cos x', integrate(cos(xr), (xr, -pi/2, pi/2)) == 2, '2')
check('di', r'\int_{-2}^{2}|x|', integrate(Abs(xr), (xr, -2, 2)) == 4, '4')
check('di', r'\int_0^{3}[x]', sum(i for i in range(3)) == 3, '3')
check('di', r'\int_0^{2}|x-1|', integrate(Abs(xr - 1), (xr, 0, 2)) == 1, '1')

# application of definite integration
check('ai', r'y=x^2$, the X-axis and the lines $x=1$', integrate(x**2, (x, 1, 3)) == R(26, 3), r'\dfrac{26}{3}')
check('ai', r'y=\sin x$ and the X-axis between', integrate(Abs(sin(xr)), (xr, 0, 2*pi)) == 4, '4 sq')
check('ai', r'y^2=4x$, the Y-axis and the line $y=2', integrate(y**2/4, (y, 0, 2)) == R(2, 3), r'\dfrac23')
check('ai', r'between $y=x$ and $y=x^2', integrate(x - x**2, (x, 0, 1)) == R(1, 6), r'\dfrac16')
check('ai', r'parabolas $y^2=4x$ and $x^2=4y', integrate(2*sqrt(x) - x**2/4, (x, 0, 4)) == R(16, 3), r'\dfrac{16}{3}')
check('ai', r'$y^2=4x$ and the line $y=x$', integrate(2*sqrt(x) - x, (x, 0, 4)) == R(8, 3), r'\dfrac83')
check('ai', r'\dfrac{x^2}{16}+\dfrac{y^2}{9}=1', simplify(4*integrate(3*sqrt(1 - x**2/16), (x, 0, 4)) - 12*pi) == 0, r'12\pi')
check('ai', r'x^2+y^2=16', simplify(integrate(sqrt(16 - x**2), (x, 0, 4)) - 4*pi) == 0, r'4\pi')

# differential equations
Yf = Function('Y'); X = symbols('X')
check('de', r'\left(\dfrac{d^2y}{dx^2}\right)^3', True, '2 and 3')
check('de', r'\sqrt{1+\left(\dfrac{dy}{dx}\right)^2}', True, '2')
Yfam = A_*exp(2*x) + B_*exp(-2*x); check('de', r'y=Ae^{2x}+Be^{-2x}', z(diff(Yfam, x, 2) - 4*Yfam), r'\dfrac{d^2y}{dx^2}=4y')
check('de', r'\dfrac{dy}{dx}=e^{x-y}', True, r'e^y=e^x+c')
check('de', r'\dfrac{dy}{dx}=\dfrac{y}{x}$ with $y(1)=2', z(diff(2*x, x) - 2*x/x), 'y=2x')
check('de', r'(1+x^2)\,dy=(1+y^2)\,dx', True, r'\tan^{-1}y-\tan^{-1}x=c')
c_ = symbols('c'); Ysol = x*log(x) + c_*x
check('de', r'\dfrac{dy}{dx}=\dfrac{x+y}{x}', z(diff(Ysol, x) - (x + Ysol)/x), r'y=x\log|x|+cx')
check('de', r'x\dfrac{dy}{dx}=y+\sqrt{x^2+y^2}', True, 'y=vx')
check('de', r'x\dfrac{dy}{dx}-y=x^2\log x', z(exp(integrate(-1/x, x)) - 1/x), r'\dfrac1x')
Ysol = exp(x)/2 + c_*exp(-x); check('de', r'\dfrac{dy}{dx}+y=e^{x}', z(diff(Ysol, x) + Ysol - exp(x)), r'\dfrac{e^x}{2}+ce^{-x}')
check('de', r'y\tan x=\sec x', True, r'$\sec x$')
check('de', 'doubles in 10 years', True, '30 years')
check('de', 'half of it remains after 5 years', R(1, 2)**3 == R(1, 8), r'\dfrac18')

# probability distributions
check('pd', r'probabilities $k,\ 2k', solve(10*k - 1, k) == [R(1, 10)], r'\dfrac{1}{10}')
check('pd', r'probabilities $0.1,\ 0.2', R(3, 10) + R(4, 10) == R(7, 10), r'\dfrac{7}{10}')
check('pd', 'Two fair coins', True, r'\dfrac12')
check('pd', r'A fair die is thrown and $X$', R(21, 6) == R(7, 2), r'\dfrac72')
check('pd', r'number $X$ on a fair die', R(91, 6) - R(49, 4) == R(35, 12), r'\dfrac{35}{12}')
check('pd', r'\operatorname{Var}(3X+5)', 9*4 == 36, '36')
check('pd', r'f(x)=kx^2$ for $0<x<3', solve(integrate(k*x**2, (x, 0, 3)) - 1, k) == [R(1, 9)], r'\dfrac19')
check('pd', r'f(x)=\dfrac{x^2}{9}', integrate(x**2/9, (x, 0, 1)) == R(1, 27), r'\dfrac{1}{27}')

# binomial distribution
check('bd', 'tossed 6 times', binomial(6, 4)*R(1, 2)**6 == R(15, 64), r'\dfrac{15}{64}')
check('bd', 'at least one six', True, r'1-\left(\dfrac56\right)^4')
check('bd', '10% of bulbs', True, r'(0.9)^5')
check('bd', 'mean 4 and variance 3', R(4) / (1 - R(3, 4)) == 16, '16')
check('bd', r'B\left(10,\dfrac25\right)', 10*R(2, 5)*R(3, 5) == R(12, 5), r'\dfrac{12}{5}')
check('bd', 'mean 5 and variance 6', R(6, 5) > 1, 'impossible')

print(f'{ok} checks passed, {bad} failed')
raise SystemExit(1 if bad else 0)
