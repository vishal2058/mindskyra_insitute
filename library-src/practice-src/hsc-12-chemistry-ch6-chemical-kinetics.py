#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 6 – Chemical Kinetics (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from math import log, log10
from _chem12 import Chapter, n
C = Chapter('hsc-12-chemistry-ch6-chemical-kinetics', 'Chemical Kinetics')
C.dsl(r"""
K rate :: Rate is the change in concentration per unit time. To get one single rate for the reaction, divide the rate of each substance by its coefficient. Reactants get a minus sign because they are used up.
K law :: The rate law shows how rate depends on concentration: rate $=k[\text{A}]^x[\text{B}]^y$. The powers x and y come from experiment, not from the balanced equation. Order = x + y.
K unit :: The unit of k tells the order: $(\text{mol dm}^{-3})^{1-n}\,\text{s}^{-1}$. Only first order has no concentration unit in k.
K mol :: Molecularity is the number of molecules that take part in one elementary step. It is a whole number and is only for a single step. Order is experimental and may be zero or a fraction.
K rds :: In a reaction of several steps, the slowest step decides the rate. An intermediate must not appear in the final rate law; replace it using the fast equilibrium step.
K first :: In a first-order reaction the concentration falls by the same fraction in equal times. Rate is directly proportional to the concentration left.
K half :: The half-life of a first-order reaction does not depend on the starting amount. After n half-lives, $(1/2)^n$ of the reactant is left.
K zero :: In a zero-order reaction the rate does not depend on concentration. Equal amounts react in equal times, and half-life is proportional to the starting concentration.
K arr :: Arrhenius: $k=Ae^{-E_a/RT}$. A higher temperature or a lower activation energy makes k larger, because more molecules have enough energy to react.
K cat :: A catalyst gives a new path with lower activation energy. It speeds up the forward and reverse reactions equally and does not change ΔH or K.
K graph :: Compare the integrated equation with the straight-line form y = mx + c to read the slope.

# rate | Rate of Reaction
N <p>For {aA + bB -> cC + dD}:</p><p>$\text{rate}=-\dfrac1a\dfrac{d[A]}{dt}=-\dfrac1b\dfrac{d[B]}{dt}=\dfrac1c\dfrac{d[C]}{dt}=\dfrac1d\dfrac{d[D]}{dt}$</p><ul><li>Unit: mol dm⁻³ s⁻¹ (same for every order).</li><li>Average rate is over a time interval; instantaneous rate is at one moment (slope of the tangent).</li></ul>
F Rate of reaction :: \text{rate}=-\dfrac1a\dfrac{d[\text{A}]}{dt}=\dfrac1c\dfrac{d[\text{C}]}{dt}
F Link two substances :: \dfrac{\text{rate of A}}{a}=\dfrac{\text{rate of C}}{c}
M Write the balanced equation and note both coefficients.
M Divide each rate by its own coefficient and make them equal.
M Solve for the unknown rate.
T Quick check: the substance with the bigger coefficient changes faster.
Q 260519E | For {N2(g) + 3H2(g) -> 2NH3(g)}, the rate of reaction is equal to
= $-\dfrac13\dfrac{d[\text{H}_2]}{dt}$
- $-3\dfrac{d[\text{H}_2]}{dt}$ || $2\dfrac{d[\text{NH}_3]}{dt}$ || $-\dfrac12\dfrac{d[\text{N}_2]}{dt}$
c @rate
> Coefficients: {N2} 1, {H2} 3, {NH3} 2.
> $\text{rate}=-\dfrac{d[\text{N}_2]}{dt}=-\dfrac13\dfrac{d[\text{H}_2]}{dt}=+\dfrac12\dfrac{d[\text{NH}_3]}{dt}$
> Only $-\dfrac13\dfrac{d[\text{H}_2]}{dt}$ matches.
! Divide by the coefficient, do not multiply.
Q 260415E | For {2A -> 3C + D}, the rate of reaction is represented as
= $-\dfrac12\dfrac{d[\text{A}]}{dt}$
- $-\dfrac{d[\text{A}]}{dt}$ || $3\dfrac{d[\text{C}]}{dt}$ || $-\dfrac{d[\text{D}]}{dt}$
c @rate
> A is a reactant with coefficient 2: $-\dfrac12\dfrac{d[\text{A}]}{dt}$.
> C is a product with coefficient 3: $+\dfrac13\dfrac{d[\text{C}]}{dt}$. D: $+\dfrac{d[\text{D}]}{dt}$.
> So the first expression is correct.
Q 260520M | Which statement is NOT true for {4A + B -> 2C + 2D}?
= C forms at the same rate at which A disappears
- A disappears at four times the rate of B || C and D form at equal rates || D forms at half the rate at which A disappears
c @rate
> Let the rate of reaction be r. Then A disappears at 4r, B at r, C and D form at 2r each.
> A = 4 × B: true. C = D: true. D = 2r is half of A = 4r: true.
> C forms at 2r but A disappears at 4r. These are not equal, so the first statement is not true.

# law | Rate Law, Order & Molecularity
N <table><tr><th>Order</th><th>Unit of k</th><th>Example</th></tr><tr><td>0</td><td>mol dm⁻³ s⁻¹</td><td>{NH3} on hot Pt, photochemical {H2 + Cl2}</td></tr><tr><td>1</td><td>s⁻¹</td><td>{N2O5}, {H2O2}, radioactive decay</td></tr><tr><td>3/2</td><td>(mol dm⁻³)⁻½ s⁻¹</td><td>{CH3CHO} decomposition</td></tr><tr><td>2</td><td>mol⁻¹ dm³ s⁻¹</td><td>{NO2} decomposition, {H2 + I2}</td></tr></table><p><b>Pseudo-first-order:</b> one reactant (often water) is in large excess, so its concentration does not change. Example: acid hydrolysis of an ester.</p>
F Rate law :: \text{rate}=k[\text{A}]^x[\text{B}]^y
F Overall order :: n=x+y
F Unit of k :: (\text{mol dm}^{-3})^{1-n}\,\text{s}^{-1}
F Change of concentration :: \dfrac{r_2}{r_1}=\left(\dfrac{[\text{A}]_2}{[\text{A}]_1}\right)^x
M To find an order: how many times does concentration change, and how many times does the rate change?
M Write (change in concentration)$^x$ = change in rate, and solve for x.
M To find k: put the values in the rate law and check the unit.
T Doubling the concentration: rate ×1 → order 0, ×2 → order 1, ×4 → order 2, ×8 → order 3.
Q 260519M | The rate law of a reaction is rate $=k[\text{A}]^2[\text{B}]^0$. The overall order is
= 2
- 0 || 1 || 3
c @law
f $n=x+y$
> The power of [A] is 2 and the power of [B] is 0.
> Overall order $=2+0=2$. The concentration of B has no effect on the rate.
Q 260515E | A reaction is second order in a reactant. If the concentration of the reactant is doubled, the rate becomes
= 4 times
- 2 times || 8 times || half
c @law
f $r=k[\text{A}]^2$
> $\dfrac{r_2}{r_1}=\left(\dfrac{2[\text{A}]}{[\text{A}]}\right)^2=2^2=4$
Q 260515E | For {A + B -> 2AB} the rate law is rate $=k[\text{A}][\text{B}]^{1/2}$. Which statement is true?
= The overall order is 1.5
- The order in B is 1 || The overall order is 2 || Making [B] four times makes the rate four times
c @law
> Order in A = 1, order in B = ½. Overall $=1+\dfrac12=1.5$.
> If [B] becomes 4 times, rate becomes $4^{1/2}=2$ times, not 4.
Q 260514M | For {A + B -> C + D}, doubling [A] doubles the rate and making [B] nine times triples the rate. The overall order is
= 1.5
- 1 || 2 || 3
c @law
f $\left(\text{change in conc.}\right)^x=\text{change in rate}$
> For A: $2^x=2$, so $x=1$.
> For B: $9^y=3$. Since $9^{1/2}=3$, $y=\dfrac12$.
> Overall order $=1+\dfrac12=1.5$.
Q 260513E | For the reaction A → products, $k=6.09\times10^{-3}\ \text{h}^{-1}$. The order of the reaction is
= 1
- 0 || 2 || 3
c @unit
> The unit of k is h⁻¹, which is only time⁻¹. There is no concentration unit.
> Put n = 1 in $(\text{mol dm}^{-3})^{1-n}\,\text{time}^{-1}$: it gives time⁻¹. So the order is 1.
Q 260420E | For the elementary reaction {2NO2 -> 2NO + O2}, rate $=k[\text{NO}_2]^2$. Its order and molecularity are respectively
= 2 and 2
- 2 and 1 || 1 and 2 || 2 and 3
c @mol
> The power in the rate law is 2, so order = 2.
> It is an elementary step in which 2 molecules of {NO2} collide, so molecularity = 2.
Q 260513M | The rate of {A + B ->} products is $3.6\times10^{-2}\ \text{mol dm}^{-3}\text{s}^{-1}$ when [A] = [B] = 0.2 M. It is first order in A and second order in B. The rate constant is
= $4.5\ \text{mol}^{-2}\text{dm}^6\text{s}^{-1}$
- $0.9\ \text{mol}^{-2}\text{dm}^6\text{s}^{-1}$ || $0.18\ \text{mol}^{-2}\text{dm}^6\text{s}^{-1}$ || $9.0\ \text{mol}^{-2}\text{dm}^6\text{s}^{-1}$
c @law
f $k=\dfrac{\text{rate}}{[\text{A}][\text{B}]^2}$
> $[\text{A}][\text{B}]^2=0.2\times(0.2)^2=0.008$
> $k=\dfrac{3.6\times10^{-2}}{8\times10^{-3}}=4.5$
> Order = 3, so the unit is mol⁻² dm⁶ s⁻¹.
Q 260415E | For {A + B -> P}, the rate is $4\times10^{-2}\ \text{mol dm}^{-3}\text{s}^{-1}$ at [A] = 0.2 M and [B] = 0.1 M. It is first order in A and second order in B. The value of k (in mol⁻² dm⁶ s⁻¹) is
= 20
- 2 || 10 || 200
c @law
f $k=\dfrac{\text{rate}}{[\text{A}][\text{B}]^2}$
> $[\text{A}][\text{B}]^2=0.2\times(0.1)^2=2\times10^{-3}$
> $k=\dfrac{4\times10^{-2}}{2\times10^{-3}}=20$
! 2 comes from forgetting to square [B].
Q 260515E | {2NO + Br2 -> 2NOBr} takes place as: {NO + Br2 <=> NOBr2} (fast), {NOBr2 + NO -> 2NOBr} (slow). The rate law is
= rate $=k[\text{NO}]^2[\text{Br}_2]$
- rate $=k[\text{NO}][\text{Br}_2]$ || rate $=k[\text{NOBr}_2][\text{NO}]^2$ || rate $=k[\text{NO}][\text{Br}_2]^2$
c @rds
> Slow step decides: rate $=k_2[\text{NOBr}_2][\text{NO}]$.
> {NOBr2} is an intermediate. From the fast equilibrium: $[\text{NOBr}_2]=K[\text{NO}][\text{Br}_2]$.
> Substitute: rate $=k_2K[\text{NO}][\text{Br}_2][\text{NO}]=k[\text{NO}]^2[\text{Br}_2]$.
! Never leave an intermediate in the final rate law.
Q 260512E | Which of the following is a pseudo-first-order reaction?
= Acid hydrolysis of methyl acetate in excess water
- Decomposition of {N2O5} || Decomposition of {H2O2} || {2HI -> H2 + I2}
c A reaction is pseudo-first-order when its true order is higher but one reactant is in such large excess that its concentration stays constant.
> True rate law: rate $=k'[\text{ester}][\text{H}_2\text{O}]$, second order.
> Water is the solvent, so [{H2O}] is constant and rate $=k[\text{ester}]$: it behaves as first order.
> {N2O5} and {H2O2} are true first-order reactions.
Q 260419M | Which of the following is an elementary reaction?
= {O3 -> O2 + O}
- {2H2O2 -> 2H2O + O2} || {2N2O5 -> 4NO2 + O2} || {2NO2Cl -> 2NO2 + Cl2}
c An elementary reaction takes place in a single step and cannot be broken into simpler steps.
> {O3 -> O2 + O} is one single step: one ozone molecule breaks up. Its molecularity is 1.
> The other three are overall equations of reactions that take place in more than one step.
Q 260418E | Which of the following is an example of a fractional-order reaction?
= {CH3CHO -> CH4 + CO}
- {2N2O5 -> 4NO2 + O2} || {2H2O2 -> 2H2O + O2} || {2NO2 -> 2NO + O2}
c @law
> {N2O5} and {H2O2}: order 1. {NO2}: order 2.
> Decomposition of acetaldehyde: rate $=k[\text{CH}_3\text{CHO}]^{3/2}$, order 1.5.

# first | First-Order Reactions & Half-life
N <p>$k=\dfrac{2.303}{t}\log\dfrac{[A]_0}{[A]_t}$. Any unit can be used for the amounts (M, g, mmHg, %), because it is a ratio.</p>
N <h4>Shortcuts worth learning</h4><table><tr><th>Completion</th><th>Time</th></tr><tr><td>50%</td><td>$t_{1/2}$</td></tr><tr><td>75%</td><td>$2\,t_{1/2}$</td></tr><tr><td>87.5%</td><td>$3\,t_{1/2}$</td></tr><tr><td>90%</td><td>$2.303/k$</td></tr><tr><td>99%</td><td>$2\times t_{90}$</td></tr><tr><td>99.9%</td><td>$3\times t_{90}\approx10\,t_{1/2}$</td></tr></table>
F Integrated law :: k=\dfrac{2.303}{t}\log\dfrac{[A]_0}{[A]_t}
F Half-life :: t_{1/2}=\dfrac{0.693}{k}
F After n half-lives :: [A]_t=\dfrac{[A]_0}{2^n}
F Rate :: \text{rate}=k[A]
M Find k: from $t_{1/2}$ use $0.693/t_{1/2}$.
M Find the ratio $[A]_0/[A]_t$. “x% complete” means $(100-x)$ is left.
M If the ratio is 2, 4, 8, 16, count half-lives. No log is needed.
M Otherwise use the integrated law with log.
T “20% complete” → ratio 100/80. “Falls to 20%” → ratio 100/20. Read these words slowly.
Q 260519M | For a first-order reaction, the graph of rate against concentration of reactant is
= a straight line passing through the origin
- a straight line parallel to the concentration axis || a curve rising steeply || a straight line with negative slope
c @graph
f $\text{rate}=k[\text{A}]$
> Compare rate $=k[\text{A}]$ with $y=mx+c$: slope = k, intercept = 0.
> So it is a straight line through the origin. A line parallel to the axis is for zero order.
Q 260514E | For a first-order reaction, the slope of the graph of $\log\dfrac{[A]_0}{[A]_t}$ against t is
= $\dfrac{k}{2.303}$
- $k$ || $-\dfrac{k}{2.303}$ || $2.303\,k$
c @graph
f $\log\dfrac{[A]_0}{[A]_t}=\dfrac{k}{2.303}\,t$
> Rearrange $k=\dfrac{2.303}{t}\log\dfrac{[A]_0}{[A]_t}$ to get the form above.
> Compare with $y=mx$: slope $=\dfrac{k}{2.303}$.
! The slope is negative only when you plot $\log[A]_t$ against t.

# zero | Zero-Order Reactions
N <p>$[A]_t=[A]_0-kt$. The graph of $[A]_t$ against t is a straight line of slope −k. The reaction finishes completely in time $[A]_0/k$.</p>
F Integrated law :: k=\dfrac{[A]_0-[A]_t}{t}
F Half-life :: t_{1/2}=\dfrac{[A]_0}{2k}
F Rate :: \text{rate}=k
M Find k from the half-life: $k=[A]_0/2t_{1/2}$.
M Then time = change in concentration ÷ k.
T In zero order the half-life <b>decreases</b> as the reaction goes on, because it depends on $[A]_0$.
Q 260514E | The correct half-life relation for a zero-order reaction is
= $t_{1/2}=\dfrac{[A]_0}{2k}$
- $t_{1/2}=\dfrac{0.693}{k}$ || $t_{1/2}=\dfrac{1}{k[A]_0}$ || $t_{1/2}=\dfrac{2k}{[A]_0}$
c @zero
f $[A]_t=[A]_0-kt$
> At $t=t_{1/2}$, $[A]_t=\dfrac{[A]_0}{2}$.
> $\dfrac{[A]_0}{2}=[A]_0-k\,t_{1/2}$, so $k\,t_{1/2}=\dfrac{[A]_0}{2}$
> $t_{1/2}=\dfrac{[A]_0}{2k}$

# temperature | Temperature, Activation Energy & Catalysis
N <p>Molecules react only when they collide with enough energy (at least $E_a$) and in the correct direction. A rise of 10 K roughly doubles or triples the rate.</p><p>The graph of $\log k$ against $1/T$ is a straight line of slope $-\dfrac{E_a}{2.303R}$.</p>
F Arrhenius equation :: k=Ae^{-E_a/RT}
F Log form :: \log k=\log A-\dfrac{E_a}{2.303RT}
F Two temperatures :: \log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303R}\left(\dfrac{T_2-T_1}{T_1T_2}\right)
F Heat of reaction :: \Delta H=E_a(\text{forward})-E_a(\text{reverse})
M Write $T_1$, $T_2$ in kelvin and the ratio $k_2/k_1$.
M Work out $\dfrac{T_1T_2}{T_2-T_1}$ first.
M $E_a=2.303R\times\log\dfrac{k_2}{k_1}\times\dfrac{T_1T_2}{T_2-T_1}$, with $2.303R=19.15$ J.
T Your answer comes in joule. Divide by 1000 for kJ.
Q 260515M | Which of the following is the correct Arrhenius equation?
= $k=Ae^{-E_a/RT}$
- $k=Ae^{E_a/RT}$ || $k=Ae^{-RT/E_a}$ || $A=ke^{-E_a/RT}$
c @arr
> k must <b>increase</b> when T increases and <b>decrease</b> when $E_a$ is larger.
> $-E_a/RT$ becomes less negative as T rises, so k rises: $k=Ae^{-E_a/RT}$ is correct.
Q 260416E | In $k=Ae^{-E_a/RT}$, the rate of reaction increases if which quantity decreases?
= $E_a$
- T || A || both T and A
c @arr
> A smaller $E_a$ makes the power $-E_a/RT$ less negative, so k becomes larger.
> A decrease in T or in A makes k smaller.
Q 260520M | The role of {MnO2} in the thermal decomposition of {KClO3} is that it
= acts as a catalyst and lowers the activation energy
- acts as an oxidising agent || shifts the equilibrium to the product side || increases the activation energy
c @cat
> {2KClO3 ->[MnO2] 2KCl + 3O2}. {MnO2} is recovered unchanged at the end.
> So it is a catalyst: it provides a path of lower activation energy.
""")
s_ = r'\text{s}'; mi = r'\text{min}'; ks = r'\text{s}^{-1}'; km = r'\text{min}^{-1}'; cm = r'\text{mol dm}^{-3}'; cr = r'\text{mol dm}^{-3}\text{s}^{-1}'
I = r'$k=\dfrac{2.303}{t}\log\dfrac{[A]_0}{[A]_t}$'; H = r'$t_{1/2}=\dfrac{0.693}{k}$'
def num(t, codes, q, v, u, w, c, f, s, trap=None, sig=3): C.num(t, codes, q, v, u, w, c, f, s, trap, sig)
# rate
num('rate', '260512E', 'In {2N2O5 -> 4NO2 + O2}, {NO2} is formed at 0.025 mol L⁻¹ s⁻¹. The rate of reaction is', .00625, r'\text{mol L}^{-1}\text{s}^{-1}', [.1, .0125, .05], '@rate', r'$\text{rate}=\dfrac14\dfrac{d[\text{NO}_2]}{dt}$', ['Coefficient of {NO2} is 4.', r'$\text{rate}=\dfrac{0.025}{4}=6.25\times10^{-3}$'], 'Multiplying by 4 gives 0.1, the opposite mistake.')
num('rate', '260420M', '{2N2O5 -> 4NO2 + O2}. If {N2O5} disappears at 0.06 mol dm⁻³ s⁻¹, the rate of formation of {O2} is', .03, cr, [.06, .12, .015], '@rate', r'$\dfrac12\left(-\dfrac{d[\text{N}_2\text{O}_5]}{dt}\right)=\dfrac{d[\text{O}_2]}{dt}$', ['Coefficients: {N2O5} 2, {O2} 1.', r'$\dfrac{d[\text{O}_2]}{dt}=\dfrac{0.06}{2}=0.03$'])
num('rate', '260419E', r'In {3I- + S2O8^2- -> I3- + 2SO4^2-}, {SO4^2-} forms at $2.2\times10^{-2}$ mol dm⁻³ s⁻¹. The rate of consumption of {I-} is', .033, cr, [.022, .011, .0147], '@rate', r'$\dfrac13\left(-\dfrac{d[\text{I}^-]}{dt}\right)=\dfrac12\dfrac{d[\text{SO}_4^{2-}]}{dt}$', ['Coefficients: {I-} 3, {SO4^2-} 2.', r'$-\dfrac{d[\text{I}^-]}{dt}=\dfrac32\times2.2\times10^{-2}$', r'$=3.3\times10^{-2}$'], 'If you turn the fraction over you get 0.0147. {I-} has the larger coefficient, so its rate must be larger.')
# rate law numbers
num('law', '260512M', r'For {2A ->} products, rate $=k[\text{A}]^2$. The rate is $6.5\times10^{-6}$ mol L⁻¹ s⁻¹ when [A] $=2\times10^{-3}$ M. The rate constant is', 1.625, r'\text{L mol}^{-1}\text{s}^{-1}', [3.25e-3, 13, .8125], '@law', r'$k=\dfrac{\text{rate}}{[\text{A}]^2}$', [r'$[\text{A}]^2=(2\times10^{-3})^2=4\times10^{-6}$', r'$k=\dfrac{6.5\times10^{-6}}{4\times10^{-6}}=1.625$'], sig=4)
for codes, c0 in [('260418M', 5e-3), ('260417E', 2e-3)]:
    num('law', codes, rf'For {{2NOBr -> 2NO + Br2}}, rate $=k[\text{{NOBr}}]^2$ and $k=1.62$ M⁻¹ s⁻¹. The rate when [NOBr] $={n(c0)}$ M is' if c0 < .001 else rf'For {{2NOBr -> 2NO + Br2}}, rate $=k[\text{{NOBr}}]^2$ and $k=1.62$ M⁻¹ s⁻¹. The rate when [NOBr] $={c0 * 1000:g}\times10^{{-3}}$ M is', 1.62 * c0 ** 2, r'\text{M s}^{-1}', [1.62 * c0, 3.24 * c0, 1.62 * c0 ** 2 * 2], '@law', r'$\text{rate}=k[\text{NOBr}]^2$', [rf'$[\text{{NOBr}}]^2=({c0 * 1000:g}\times10^{{-3}})^2={n(c0 ** 2)}$', rf'$\text{{rate}}=1.62\times{n(c0 ** 2)}={n(1.62 * c0 ** 2)}$'], 'Do not forget to square the concentration.')
num('law', '260416E', 'For a reaction rate $=k[\\text{A}]^2[\\text{B}]$ with $k=6.0$ M⁻² s⁻¹ at 300 K. The rate when [A] = 1 M and [B] = 0.2 M is', 1.2, r'\text{M s}^{-1}', [.24, 6, 2.4], '@law', r'$\text{rate}=k[\text{A}]^2[\text{B}]$', [r'$\text{rate}=6.0\times(1)^2\times0.2$', r'$=1.2\ \text{M s}^{-1}$'])
num('law', '260420E', r'For the first-order reaction {A -> B} the rate is $5.4\times10^{-6}$ mol dm⁻³ s⁻¹ when [A] = 0.3 M. The rate constant is', 1.8e-5, ks, [1.62e-6, 6e-5, 5.4e-6], '@first', r'$k=\dfrac{\text{rate}}{[\text{A}]}$', [r'$k=\dfrac{5.4\times10^{-6}}{0.3}$', r'$k=1.8\times10^{-5}\ \text{s}^{-1}$'])
num('law', '260416M', r'For {2N2O5 -> 4NO2 + O2} (first order), $k=3.0\times10^{-5}$ s⁻¹ and the rate is $2.4\times10^{-5}$ mol L⁻¹ s⁻¹. The concentration of {N2O5} is', .8, r'\text{mol L}^{-1}', [1.25, .4, 7.2e-10], '@first', r'$[\text{N}_2\text{O}_5]=\dfrac{\text{rate}}{k}$', [r'$[\text{N}_2\text{O}_5]=\dfrac{2.4\times10^{-5}}{3.0\times10^{-5}}$', r'$=0.8\ \text{mol L}^{-1}$'])
# first order
num('first', '260512M', r'The rate constant of a first-order reaction is $3.0\times10^{-2}$ s⁻¹. Its half-life is', 23.1, s_, [33.3, .0208, 76.8], '@half', H, [r'$t_{1/2}=\dfrac{0.693}{3.0\times10^{-2}}$', '$=23.1$ s'])
num('first', '260419M', 'The decomposition of {H2O2} is first order with $k=0.0204$ min⁻¹. Its half-life is', .693 / .0204, mi, [49, 14.1, 113], '@half', H, [r'$t_{1/2}=\dfrac{0.693}{0.0204}$', '$=34.0$ min'])
num('first', '260420M', 'The half-life of a first-order reaction is 1 min 40 s. Its rate constant is', .00693, ks, [.495, .01, .0693], '@half', r'$k=\dfrac{0.693}{t_{1/2}}$', ['1 min 40 s $=60+40=100$ s', r'$k=\dfrac{0.693}{100}=6.93\times10^{-3}\ \text{s}^{-1}$'], 'Do not write 1 min 40 s as 1.4 min.')
num('first', '260514E', 'A first-order reaction has half-life 69.3 s. Its rate when [A] = 0.1 M is', 1e-3, r'\text{M s}^{-1}', [1e-2, 6.93, 1e-4], '@half', r'$k=\dfrac{0.693}{t_{1/2}},\quad\text{rate}=k[\text{A}]$', [r'$k=\dfrac{0.693}{69.3}=0.01\ \text{s}^{-1}$', r'$\text{rate}=0.01\times0.1=10^{-3}\ \text{M s}^{-1}$'], '0.01 is k, not the rate.')
num('first', '260520M', 'A first-order reaction has $t_{1/2}=13.86$ min. The time for the reactant to fall to 20% of its initial concentration is', 2.303 / .05 * log10(5), mi, [2.303 / .05 * log10(1.25), 27.72, 20], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', [r'$k=\dfrac{0.693}{13.86}=0.05\ \text{min}^{-1}$', r'Left = 20%, so $\dfrac{[A]_0}{[A]_t}=\dfrac{100}{20}=5$', r'$t=\dfrac{2.303}{0.05}\log5=46.06\times0.699=32.2$ min'], '“Falls <b>to</b> 20%” is not “falls <b>by</b> 20%”. The second one gives 4.46 min.')
num('first', '260519E', r'A first-order reaction has $k=2.2\times10^{-5}$ s⁻¹ at 320 °C. The time for 15% completion is', 2.303 / 2.2e-5 * log10(100 / 85), s_, [2.303 / 2.2e-5 * log10(100 / 15), 31500, 3694], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', ['15% complete means 85% is left.', r'$\log\dfrac{100}{85}=0.0706$', r'$t=\dfrac{2.303}{2.2\times10^{-5}}\times0.0706=7.39\times10^3$ s'], 'Use 85 (left), not 15 (reacted).')
num('first', '260514M', 'A first-order reaction is 15% complete in 20 minutes. Its rate constant is', 2.303 / 20 * log10(100 / 85), km, [.0949, .0347, 8.13e-4], '@first', I, ['Left = 85%.', r'$\log\dfrac{100}{85}=0.0706$', r'$k=\dfrac{2.303}{20}\times0.0706=8.13\times10^{-3}\ \text{min}^{-1}$'])
num('first', '260514M', 'The half-life of a first-order reaction is 600 s. The time for 20% of the reaction is', 2.303 / .001155 * log10(1.25), s_, [1393, 240, 120], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', [r'$k=\dfrac{0.693}{600}=1.155\times10^{-3}\ \text{s}^{-1}$', r'Left = 80%: $\log\dfrac{100}{80}=0.0969$', r'$t=\dfrac{2.303}{1.155\times10^{-3}}\times0.0969=193$ s. It is less than one half-life: sensible.'])
num('first', '260515M', '1 g of a reactant decomposes by a first-order reaction of half-life 10 min. The amount left after 30 min is', .125, r'\text{g}', [.25, .333, .0625], '@half', r'$[A]_t=\dfrac{[A]_0}{2^n}$', [r'Number of half-lives $n=\dfrac{30}{10}=3$', r'$\dfrac{1}{2^3}=\dfrac18=0.125$ g'])
C.add('first', '260515M', 'The time for 99% completion of a first-order reaction is t. The time for 99.9% completion is', '1.5t', ['2t', '3t', '10t'], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', [r'99%: ratio $=\dfrac{100}{1}=100$, log = 2', r'99.9%: ratio $=\dfrac{100}{0.1}=1000$, log = 3', r'$\dfrac{t_{99.9}}{t_{99}}=\dfrac32=1.5$'])
C.add('first', '260417M', 'The time for 90% completion of a first-order reaction is t. The time for 99.9% completion is', '3t', ['2t', '1.5t', '9t'], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', ['90%: ratio = 10, log = 1', '99.9%: ratio = 1000, log = 3', 'So the time is 3 times: 3t.'])
num('first', '260513M', r'A first-order reaction has $k=4.606\times10^{-3}$ s⁻¹. The time to reduce 2.0 g of reactant to 0.2 g is', 500, s_, [217, 1000, 150], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', [r'Ratio $=\dfrac{2.0}{0.2}=10$, $\log10=1$', r'$t=\dfrac{2.303}{4.606\times10^{-3}}=500$ s'])
num('first', '260512E', r'A first-order reaction has $k=40$ s⁻¹. The time to reduce the concentration to $\dfrac1{20}$ of its initial value is', log(20) / 40, s_, [.0326, .5, .0173], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', ['Ratio = 20, $\\log20=1.301$', r'$t=\dfrac{2.303\times1.301}{40}=0.0749$ s'])
num('first', '260513E', r'For a first-order reaction the slope of $\log\dfrac{[A]_0}{[A]_t}$ against t is $8.5\times10^{-3}$ s⁻¹. The rate constant is', .0085 * 2.303, ks, [.0085, .00369, .0123], '@graph', r'$\text{slope}=\dfrac{k}{2.303}$', [r'$k=2.303\times\text{slope}$', r'$k=2.303\times8.5\times10^{-3}=1.96\times10^{-2}\ \text{s}^{-1}$'])
num('first', '260419E', 'A first-order reaction has half-life 900 s and initial concentration 0.08 mol dm⁻³. The concentration after 35 min is', .08 * 2 ** (-2100 / 900), cm, [.04, .02, .0133], '@half', r'$[A]_t=\dfrac{[A]_0}{2^n}$', ['35 min $=2100$ s', r'$n=\dfrac{2100}{900}=2.333$', r'$2^{2.333}=5.04$', r'$[A]_t=\dfrac{0.08}{5.04}=0.0159\ \text{mol dm}^{-3}$'], 'n need not be a whole number.')
num('first', '260419E', 'The half-life of a first-order reaction is 5 h. The time to reduce 10 g of reactant to 2.5 g is', 10, r'\text{h}', [5, 15, 20], '@half', r'$t=n\times t_{1/2}$', [r'$\dfrac{10}{2.5}=4=2^2$, so $n=2$ half-lives', r'$t=2\times5=10$ h'])
num('first', '260419M', 'A first-order reaction is 75% complete in 30 min. Its rate constant is', .0462, km, [.0231, .00959, .0924], '@half', H, ['75% complete means 25% left: $1\\to\\frac12\\to\\frac14$, that is 2 half-lives.', r'$t_{1/2}=\dfrac{30}{2}=15$ min', r'$k=\dfrac{0.693}{15}=0.0462\ \text{min}^{-1}$'])
num('first', '260418E', 'A first-order reaction has $k=23.03$ min⁻¹. The time for 75% completion is', 2 * .693 / 23.03, mi, [.0301, .0125, .1], '@half', r'$t=2\,t_{1/2}$', [r'$t_{1/2}=\dfrac{0.693}{23.03}=0.0301$ min', '75% completion takes 2 half-lives.', r'$t=2\times0.0301=0.0602$ min'])
num('first', '260418E', r'For {A ->} product, $k=2\times10^{-2}$ s⁻¹ and $[A]_0=1.0$ mol dm⁻³. The value of $\log\dfrac{1}{[A]_t}$ after 100 s is', 2 / 2.303, '', [2, .301, 1.303], '@unit', r'$\log\dfrac{[A]_0}{[A]_t}=\dfrac{kt}{2.303}$', ['The unit s⁻¹ shows it is first order.', r'$[A]_0=1$, so $\log\dfrac{1}{[A]_t}=\dfrac{2\times10^{-2}\times100}{2.303}$', r'$=\dfrac{2}{2.303}=0.868$'])
for codes, t in [('260418M', .3010), ('260417E', 1.151)]:
    num('first', codes, f'In a first-order reaction 20 mmol of reactant falls to 10 mmol in {t:.4g} min. The rate constant is', .693 / t, km, [2.303 / t, .301 / t, t / .693], '@half', r'$k=\dfrac{0.693}{t_{1/2}}$', [f'20 → 10 is exactly half, so $t_{{1/2}}={t:.4g}$ min.', rf'$k=\dfrac{{0.693}}{{{t:.4g}}}={n(.693 / t)}\ \text{{min}}^{{-1}}$'])
num('first', '260416E', 'In a first-order reaction the concentration falls from 1.0 M to 0.25 M in 276 s. The rate constant is', 2 * .693 / 276, ks, [.00251, .00272, .0100], '@half', H, [r'$\dfrac{1.0}{0.25}=4=2^2$: 2 half-lives', r'$t_{1/2}=\dfrac{276}{2}=138$ s', r'$k=\dfrac{0.693}{138}=5.02\times10^{-3}\ \text{s}^{-1}$'])
num('zero', '260417M', 'A zero-order reaction has $t_{1/2}=1$ h when $[A]_0=2.0$ mol L⁻¹. The time for the concentration to fall from 0.50 to 0.25 mol L⁻¹ is', .25, r'\text{h}', [1, .5, .125], '@zero', r'$k=\dfrac{[A]_0}{2t_{1/2}},\quad t=\dfrac{[A]_0-[A]_t}{k}$', [r'$k=\dfrac{2.0}{2\times1}=1.0\ \text{mol L}^{-1}\text{h}^{-1}$', r'$t=\dfrac{0.50-0.25}{1.0}=0.25$ h'], 'Half-life is constant only for first order. In zero order it is not 1 h again.')
num('zero', 'P', r'A zero-order reaction has $k=2\times10^{-2}$ mol dm⁻³ s⁻¹. If the initial concentration is 1.0 mol dm⁻³, the concentration after 25 s is', .5, cm, [.606, .05, .95], '@zero', r'$[A]_t=[A]_0-kt$', [r'$kt=2\times10^{-2}\times25=0.5$', r'$[A]_t=1.0-0.5=0.5\ \text{mol dm}^{-3}$'], '0.606 comes from using the first-order formula.')
# Ea
def ea(codes, q, r, T1, T2, R='R', known=19.15):
    f = T1 * T2 / (T2 - T1); v = known * log10(r) * f / 1000
    num('temperature', codes, q, v, r'\text{kJ mol}^{-1}', [v / 2.303, v * 2.303, v / 2], '@arr', r'$\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303R}\left(\dfrac{T_2-T_1}{T_1T_2}\right)$', [rf'$\log\dfrac{{k_2}}{{k_1}}=\log{r}={n(log10(r))}$', rf'$\dfrac{{T_1T_2}}{{T_2-T_1}}=\dfrac{{{T1}\times{T2}}}{{{T2 - T1}}}={n(f, 4)}$ K', rf'$E_a=19.15\times{n(log10(r))}\times{n(f, 4)}={n(v * 1000)}$ J', rf'$E_a={n(v)}\ \text{{kJ mol}}^{{-1}}$'], '$2.303R$ is already 19.15. Do not multiply by 2.303 again.')
ea('260519E', 'The rate constant of a first-order reaction is x s⁻¹ at 300 K and y s⁻¹ at 320 K, and y/x = 4. The activation energy is ($2.303R=19.15$ J K⁻¹ mol⁻¹)', 4, 300, 320)
ea('260519M', 'The rate of a reaction doubles when temperature rises by 10 K from 298 K. The activation energy is ($2.303R=19.15$ J K⁻¹ mol⁻¹)', 2, 298, 308)
ea('260416M', r'$k=1.5\times10^7$ s⁻¹ at 300 K and $3.0\times10^7$ s⁻¹ at 330 K. The activation energy is ($2.303R=19.15$ J K⁻¹ mol⁻¹)', 2, 300, 330)
# ── more dated PYQs and practice sets ──
def k1(cd, pct, t, u):
    L = 100 - pct; v = 2.303 / t * log10(100 / L); U = {'min': km, 's': ks, 'h': r'\text{h}^{-1}'}[u]
    num('first', cd, f'A first-order reaction is {pct}% complete in {t} {u}. Its rate constant is', v, U, [2.303 / t * log10(100 / pct) if pct != 50 else v * 2, .693 / t, v * 10], '@first', I, [f'{pct}% complete means {L}% is left.', rf'$\log\dfrac{{100}}{{{L}}}={n(log10(100 / L))}$', rf'$k=\dfrac{{2.303}}{{{t}}}\times{n(log10(100 / L))}={n(v)}\ \text{{{u}}}^{{-1}}$'], 'Use the percentage <b>left</b> in the denominator.')
for a in [('240516E', 60, 45, 'min'), ('240503E', 60, 45, 'min'), ('240515M', 20, 40, 'min'), ('240510M', 90, 30, 'min'), ('230514E', 80, 60, 'min'), ('230513M', 20, 15, 'min'), ('230512E', 20, 23.03, 'min'), ('230511E', 80, 15, 'min'), ('P', 30, 25, 'min'), ('P', 40, 50, 's'), ('P', 99, 46.06, 'min'), ('P', 10, 12, 'h'), ('P', 70, 100, 's')]: k1(*a)
C.num('first', '250419M', 'In a first-order reaction the concentration falls from 20 to 8 mmol dm⁻³ in 40 min. The rate constant is', log(2.5) / 40, km, [log(2.5) / 4, .3, .0100], '@first', I, [r'$\dfrac{20}{8}=2.5$, $\log2.5=0.398$', r'$k=\dfrac{2.303}{40}\times0.398=0.0229\ \text{min}^{-1}$'])
def th(cd, kv, u):
    v = .693 / kv; U = {'min': mi, 's': s_, 'h': r'\text{h}'}[u]; num('first', cd, rf'The rate constant of a first-order reaction is {("$" + n(kv, 5) + "$")} {u}⁻¹. Its half-life is', v, U, [2.303 / kv, v / 10, 1 / kv], '@half', H, [rf'$t_{{1/2}}=\dfrac{{0.693}}{{{n(kv, 5)}}}={n(v)}$ {u}'])
th('240511M', 4.7672, 'min'); th('230514M', 2.772e-3, 's')
for a in [(.0231, 'min'), (1.386e-2, 's'), (3.465e-4, 's'), (.35, 'h'), (6.93e-3, 'min')]: th('P', *a)
def kh_(cd, t, u):
    v = .693 / t; U = {'min': km, 's': ks, 'h': r'\text{h}^{-1}', 'yr': r'\text{yr}^{-1}'}[u]; num('first', cd, f'The half-life of a first-order reaction is {t} {u}. Its rate constant is', v, U, [2.303 / t, v * 10, 1 / t], '@half', r'$k=\dfrac{0.693}{t_{1/2}}$', [rf'$k=\dfrac{{0.693}}{{{t}}}={n(v)}\ \text{{{u}}}^{{-1}}$'])
kh_('230512M', 40, 'min')
for a in [(20, 'min'), (138.6, 's'), (5730, 'yr'), (3, 'h')]: kh_('P', *a)
def tl(cd, th_, u, left, why):
    kv = .693 / th_; v = 2.303 / kv * log10(100 / left); U = {'min': mi, 's': s_, 'h': r'\text{h}'}[u]
    num('first', cd, f'The half-life of a first-order reaction is {th_} {u}. The time for the reactant to {why} is', v, U, [2.303 / kv * log10(100 / (100 - left)) if left != 50 else v * 2, th_ * 100 / left / 2, v / 2], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', [rf'$k=\dfrac{{0.693}}{{{th_}}}={n(kv)}\ \text{{{u}}}^{{-1}}$', rf'Left = {left}%: $\log\dfrac{{100}}{{{left}}}={n(log10(100 / left))}$', rf'$t=\dfrac{{2.303}}{{{n(kv)}}}\times{n(log10(100 / left))}={n(v)}$ {u}'], '“Reduced to” gives what is left. “Reduced by” gives what has reacted.')
for a in [('250420E', 3, 'min', 10, 'be reduced by 90%'), ('240511E', 10, 'min', 10, 'be reduced to 10%'), ('P', 30, 'min', 25, 'be reduced by 75%'), ('P', 20, 's', 5, 'be reduced to 5%'), ('P', 2, 'h', 1, 'be reduced by 99%'), ('P', 50, 'min', 70, 'be reduced by 30%')]: tl(*a)
def tk(cd, kv, u, left):
    v = 2.303 / kv * log10(100 / left); U = {'min': mi, 's': s_, 'h': r'\text{h}'}[u]; num('first', cd, f'A first-order reaction has $k={n(kv, 4)}$ {u}⁻¹. The time for {100 - left:g}% completion is', v, U, [2 * v if abs(left - 50) < 1e-9 else .693 / kv, 2.303 / kv, v * 1.5], '@first', r'$t=\dfrac{2.303}{k}\log\dfrac{[A]_0}{[A]_t}$', [rf'Left = {left:g}%, ratio $={n(100 / left, 4)}$, log $={n(log10(100 / left))}$', rf'$t=\dfrac{{2.303}}{{{n(kv, 4)}}}\times{n(log10(100 / left))}={n(v)}$ {u}'])
tk('230512M', .576, 'min', .1); tk('240502M', .02303, 'h', 20)
for a in [(.0693, 'min', 40), (4.606e-3, 's', 1), (2.303e-2, 'min', 10), (5e-4, 's', 50)]: tk('P', *a)
def hl(cd, a, b, t, u):
    import math as mt; N = round(mt.log2(a / b)); v = t / N; U = {'min': mi, 's': s_, 'h': r'\text{h}'}[u]
    num('first', cd, f'In a first-order reaction the concentration falls from {a} M to {b} M in {t} {u}. The half-life is', v, U, [t / 2 if N != 2 else t, t * b / a, v * 1.5], '@half', r'$t_{1/2}=\dfrac{t}{n},\quad\dfrac{[A]_0}{[A]_t}=2^n$', [rf'$\dfrac{{{a}}}{{{b}}}={n(a / b)}=2^{N}$, so {N} half-lives', rf'$t_{{1/2}}=\dfrac{{{t}}}{{{N}}}={n(v)}$ {u}'])
hl('240504E', .8, .2, 12, 'h'); hl('P', .4, .05, 30, 'min'); hl('P', 1.6, .1, 80, 's'); hl('P', 2, .5, 40, 'min')
num('first', '240502E', 'A first-order reaction takes 15 min for the concentration to fall from 0.8 M to 0.4 M. The time to fall from 0.1 M to 0.025 M is', 30, mi, [15, 7.5, 60], '@half', '$t=n\\,t_{1/2}$', ['0.8 → 0.4 is one half-life: 15 min.', r'$\dfrac{0.1}{0.025}=4=2^2$: 2 half-lives', '$t=2\\times15=30$ min'], 'Half-life does not depend on the starting concentration.')
num('first', '240503M', 'The half-life of a first-order decay is 5760 years. The time for 100 g to become 25 g is', 11520, r'\text{years}', [5760, 17280, 23040], '@half', '$t=n\\,t_{1/2}$', [r'$\dfrac{100}{25}=4=2^2$: 2 half-lives', '$t=2\\times5760=11520$ years'], sig=5)
C.add('first', '240504M', 'The half-life of a first-order reaction is 1 h. The fraction of reactant left after 3 h is', '1/8', ['1/3', '1/6', '1/4'], '@half', r'$\text{fraction}=\left(\dfrac12\right)^n$', ['Number of half-lives = 3.', r'$\left(\dfrac12\right)^3=\dfrac18$'])
num('first', '240511M', 'In a first-order reaction $[A]_0=0.08$ M and $[A]_0/[A]_t=5.00$ after 40 min. $[A]_t$ is', .016, cm, [.4, .04, .0032], '@first', None, [r'$[A]_t=\dfrac{[A]_0}{5.00}$', r'$=\dfrac{0.08}{5}=0.016$ M'], 'The time is not needed.')
num('first', '240510E', r'A first-order reaction has rate $1.5\times10^{-2}\ \text{mol L}^{-1}\text{min}^{-1}$ at 0.5 M reactant. Its half-life is', 23.1, mi, [8.73, .03, 46.2], '@first', r'$k=\dfrac{\text{rate}}{[A]},\ t_{1/2}=\dfrac{0.693}{k}$', [r'$k=\dfrac{1.5\times10^{-2}}{0.5}=0.03\ \text{min}^{-1}$', r'$t_{1/2}=\dfrac{0.693}{0.03}=23.1$ min'])
for cd, q, a, w, s in [('250419M', 'If the initial concentration of a first-order reactant is doubled, its half-life', 'remains the same', ['is doubled', 'is halved', 'becomes four times'], r'$t_{1/2}=\dfrac{0.693}{k}$ has no concentration term.'), ('240503E', 'The half-life of a zero-order reaction is directly proportional to', 'the initial concentration of the reactant', ['the rate constant', 'the square of the initial concentration', 'the reciprocal of the initial concentration'], r'$t_{1/2}=\dfrac{[A]_0}{2k}$, so it is proportional to $[A]_0$.')]:
    C.add('first' if 'first' in q else 'zero', cd, q, a, w, '@half' if 'first' in q else '@zero', None, [s])
C.add('first', '230514E', r'For a first-order reaction the slope of the graph of rate against concentration is $2.5\times10^{-3}\ \text{s}^{-1}$. The rate constant is', r'$2.5\times10^{-3}\ \text{s}^{-1}$', [r'$5.76\times10^{-3}\ \text{s}^{-1}$', r'$1.09\times10^{-3}\ \text{s}^{-1}$', r'$2.5\times10^{3}\ \text{s}^{-1}$'], '@graph', '$\\text{rate}=k[A]$', ['Compare rate = k[A] with y = mx: slope = k directly.'], 'The factor 2.303 comes only in log graphs.')
# zero order
def z0(cd, a, b, t, u):
    v = (a - b) / t; num('zero', cd, f'In a zero-order reaction the concentration falls from {a} to {b} mol dm⁻³ in {t} {u}. The rate constant is', v, r'\text{mol dm}^{-3}\text{%s}^{-1}' % u, [log(a / b) / t, v * 2, v / 10], '@zero', r'$k=\dfrac{[A]_0-[A]_t}{t}$', [rf'$k=\dfrac{{{a}-{b}}}{{{t}}}={n(v)}$'], 'No log is used in zero order.')
z0('240510M', 1.2, .4, 240, 's'); z0('240503E', .8, .2, 6, 'min'); z0('P', 2, .5, 30, 's'); z0('P', .6, .1, 25, 'min'); z0('P', 1.5, 1.2, 60, 's')
def zh(cd, a, t, u):
    v = a / 2 / t; num('zero', cd, f'A zero-order reaction has half-life {t} {u} when the initial concentration is {a} mol dm⁻³. The rate constant is', v, r'\text{mol dm}^{-3}\text{%s}^{-1}' % u, [.693 / t, a / t, v / 2], '@zero', r'$k=\dfrac{[A]_0}{2t_{1/2}}$', [rf'$k=\dfrac{{{a}}}{{2\times{t}}}={n(v)}$'], '0.693 belongs to first order.')
zh('240516M', .2, .2, 'min'); zh('P', 1, 25, 's'); zh('P', .4, 10, 'min')
# Ea
ea('P', 'The rate constant doubles when temperature rises from 300 K to 310 K. The activation energy is ($2.303R=19.15$ J K⁻¹ mol⁻¹)', 2, 300, 310)
ea('P', 'The rate constant becomes 3 times when temperature rises from 300 K to 320 K. The activation energy is ($2.303R=19.15$ J K⁻¹ mol⁻¹)', 3, 300, 320)
ea('P', 'The rate constant becomes 10 times when temperature rises from 290 K to 320 K. The activation energy is ($2.303R=19.15$ J K⁻¹ mol⁻¹)', 10, 290, 320)
ea('P', 'The rate constant becomes 5 times when temperature rises from 400 K to 450 K. The activation energy is ($2.303R=19.15$ J K⁻¹ mol⁻¹)', 5, 400, 450)
v = 19.15 * log10(.58 / .026) * 300 * 290 / 10 / 1000
num('temperature', '250420M', 'k = 0.58 s⁻¹ at 300 K and 0.026 s⁻¹ at 290 K. The activation energy is ($2.303R=19.15$)', v, r'\text{kJ mol}^{-1}', [v / 2.303, v / 10, v * 2], '@arr', r'$\log\dfrac{k_2}{k_1}=\dfrac{E_a}{2.303R}\left(\dfrac{T_2-T_1}{T_1T_2}\right)$', [r'$\log\dfrac{0.58}{0.026}=\log22.3=1.348$', r'$\dfrac{T_1T_2}{T_2-T_1}=\dfrac{290\times300}{10}=8700$', rf'$E_a=19.15\times1.348\times8700={n(v * 1000)}$ J $={n(v)}$ kJ'])
for a, b in [(60, 95), (120, 80), (45, 45 + 30), (200, 150)]:
    v = a - b; C.num('temperature', 'P', f'The activation energies of the forward and reverse reactions are {a} and {b} kJ mol⁻¹. ΔH of the forward reaction is', v, r'\text{kJ mol}^{-1}', [-v, a + b, v * 2], 'The energy barrier is measured from the reactants for the forward reaction and from the products for the reverse reaction.', r'$\Delta H=E_a(f)-E_a(r)$', [f'$\\Delta H={a}-{b}={v}\\ \\text{{kJ mol}}^{{-1}}$', 'Negative: exothermic.' if v < 0 else 'Positive: endothermic.'])
for dT_, f_ in [(20, 2), (30, 2), (50, 2), (20, 3)]:
    m = dT_ // 10; v = f_ ** m; C.num('temperature', 'P', f'The rate of a reaction becomes {f_} times for every 10 °C rise. If the temperature is raised by {dT_} °C, the rate becomes how many times?', v, r'\text{times}', [f_ * m, v * f_, v / f_], 'Each 10 °C step multiplies the rate again by the same number.', rf'$\text{{factor}}={f_}^{{\Delta T/10}}$', [f'Number of steps $={dT_}/10={m}$', f'Rate becomes ${f_}^{m}={v}$ times'], 'Multiply step by step, do not add.')
C.add('temperature', '240502E', r'The slope of the graph of $\log_{10}k$ against $1/T$ is', r'$-\dfrac{E_a}{2.303R}$', [r'$\dfrac{E_a}{2.303R}$', r'$-\dfrac{E_a}{R}$', r'$\log A$'], '@arr', r'$\log k=\log A-\dfrac{E_a}{2.303R}\cdot\dfrac1T$', ['Compare with $y=c+mx$, where $x=1/T$.', r'Slope $m=-\dfrac{E_a}{2.303R}$, intercept $=\log A$.'])
C.add('temperature', '240504M', r'In the graph of $\log k$ against $1/T$, the intercept on the y-axis is', r'$\log A$', [r'$-\dfrac{E_a}{2.303R}$', '$A$', r'$\ln E_a$'], '@arr', r'$\log k=\log A-\dfrac{E_a}{2.303R}\cdot\dfrac1T$', ['At $1/T=0$ the second term vanishes.', r'So $\log k=\log A$ is the intercept.'])
# rate relations
def rr(cd, eq, A, a, B, b, r_, u='mol dm⁻³ s⁻¹', Ar=True, Br=False):
    v = r_ * b / a; C.num('rate', cd, f'For {eq}, {A} {"is consumed" if Ar else "is formed"} at {n(r_, 4) if r_ >= .001 else "$" + n(r_) + "$"} {u}. The rate of {"consumption" if Br else "formation"} of {B} is', v, cr, [r_ * a / b if a != b else r_ * 2, r_ if a != b else r_ / 2, r_ * a * b if a * b not in (b / a, 1) else r_ * 3], '@rate', rf'$\dfrac{{\text{{rate of {A.strip("{}")}}}}}{{{a}}}=\dfrac{{\text{{rate of {B.strip("{}")}}}}}{{{b}}}$'.replace('^2-', '').replace('-', ''), [f'Coefficients: {A} {a}, {B} {b}.', rf'Rate $=\dfrac{{{b}}}{{{a}}}\times{n(r_, 4)}={n(v)}\ \text{{mol dm}}^{{-3}}\text{{s}}^{{-1}}$'], 'Bigger coefficient, bigger rate.')
for a in [('240515E', '{2NH3 -> N2 + 3H2}', '{NH3}', 2, '{H2}', 3, 2.5e-6), ('240503M', '{2N2O5 -> 4NO2 + O2}', '{N2O5}', 2, '{NO2}', 4, .06), ('240502E', '{A + 3B -> 2C}', 'A', 1, 'C', 2, 1.4), ('240502M', '{2N2O5 -> 4NO2 + O2}', '{N2O5}', 2, '{O2}', 1, .02), ('230513M', '{2N2O5 -> 4NO2 + O2}', '{N2O5}', 2, '{NO2}', 4, .02), ('P', '{4NH3 + 5O2 -> 4NO + 6H2O}', '{NH3}', 4, '{H2O}', 6, .08), ('P', '{2SO2 + O2 -> 2SO3}', '{SO2}', 2, '{SO3}', 2, .05), ('P', '{H2 + I2 -> 2HI}', '{H2}', 1, 'HI', 2, .015), ('P', '{4PH3 -> P4 + 6H2}', '{PH3}', 4, '{H2}', 6, 2e-3)]: rr(*a)
rr('240509E', '{N2 + 3H2 -> 2NH3}', '{NH3}', 2, '{N2}', 1, .088, Ar=False, Br=True)
C.num('rate', '240504M', r'For {3I- + S2O8^2- -> I3- + 2SO4^2-}, sulphate is formed at 0.044 mol dm⁻³ s⁻¹. The rate of consumption of iodide is', .066, cr, [.0293, .044, .022], '@rate', None, ['Coefficients: iodide 3, sulphate 2.', r'$\dfrac32\times0.044=0.066$'])
C.num('rate', '240509M', r'For {3I- + S2O8^2- -> I3- + 2SO4^2-}, sulphate is formed at $2.2\times10^{-2}$ mol dm⁻³ s⁻¹. The rate of consumption of {S2O8^2-} is', .011, cr, [.044, .022, .033], '@rate', None, ['Coefficients: {S2O8^2-} 1, sulphate 2.', r'$\dfrac12\times2.2\times10^{-2}=1.1\times10^{-2}$'])
# rate law
def rk(cd, x, y, A, B, r_):
    v = r_ / A ** x / B ** y; o = x + y; U = {2: r'\text{mol}^{-1}\text{dm}^3\text{s}^{-1}', 3: r'\text{mol}^{-2}\text{dm}^6\text{s}^{-1}'}[o]
    num('law', cd, f'A reaction is of order {x} in A and {y} in B. The rate is {n(r_, 4)} mol dm⁻³ s⁻¹ when [A] = {A} M and [B] = {B} M. The rate constant is', v, U, [r_ / A / B, r_ * A ** x * B ** y, v / 2], '@law', rf'$k=\dfrac{{\text{{rate}}}}{{[A]^{x}[B]^{y}}}$', [rf'$[A]^{x}[B]^{y}=({A})^{x}({B})^{y}={n(A ** x * B ** y)}$', rf'$k=\dfrac{{{n(r_, 4)}}}{{{n(A ** x * B ** y)}}}={n(v)}$'], 'Raise each concentration to its order first.')
for a in [('240516M', 1, 2, .4, .1, .072), ('240515E', 1, 2, .2, .1, .036), ('240510E', 2, 1, 1, .25, .22), ('230513E', 2, 1, .5, .2, .24), ('P', 1, 1, .5, .2, .03), ('P', 2, 1, .2, .3, .0048), ('P', 1, 1, .1, .4, .002)]: rk(*a)
for cd, x, y, kv, A, B in [('240511E', 2, 1, 6.25, 1, .2), ('230512E', 1, 2, 6.25, 1, .2), ('P', 1, 1, .4, .5, .3), ('P', 2, 1, 2, .3, .1)]:
    v = kv * A ** x * B ** y; num('law', cd, f'For a reaction rate $=k[A]^{x}[B]^{y}$ with k = {kv} (in mol, dm³, s). The rate at [A] = {A} M and [B] = {B} M is', v, cr, [kv * A * B if x + y > 2 and B != 1 and abs(kv * A * B - v) > 1e-9 else v * 2, kv, v / 2], '@law', None, [rf'$\text{{rate}}={kv}\times({A})^{x}\times({B})^{y}$', rf'$={n(v)}\ \text{{mol dm}}^{{-3}}\text{{s}}^{{-1}}$'])
num('law', '240504E', r'For {2N2O5 -> 4NO2 + O2} (first order), rate $=1.02\times10^{-4}$ mol L⁻¹ s⁻¹ and $k=3.4\times10^{-5}$ s⁻¹. The concentration of {N2O5} is', 3, r'\text{mol L}^{-1}', [.333, 1.5, 6], '@first', r'$[\text{N}_2\text{O}_5]=\dfrac{\text{rate}}{k}$', [r'$\dfrac{1.02\times10^{-4}}{3.4\times10^{-5}}=3.0$'])
num('law', '230514M', r'{2A + B -> P} is first order in A and zero order in B. The rate is $6\times10^{-4}$ mol dm⁻³ s⁻¹ when [A] = [B] = 0.3 M. The rate constant is', 2e-3, ks, [6.67e-3, 1.8e-4, 1e-3], '@law', r'$k=\dfrac{\text{rate}}{[A]}$', ['Zero order in B: [B] has no effect.', r'$k=\dfrac{6\times10^{-4}}{0.3}=2\times10^{-3}\ \text{s}^{-1}$'])
def fo(cd, a, b):
    from math import log as L_; o = round(L_(b) / L_(a), 2); num('law', cd, f'When the concentration of a reactant is made {n(a)} times, the rate becomes {n(b)} times. The order in this reactant is', o, '', [0 if o != 0 else 3, 1 if o != 1 else 2, 3 if o != 3 else 4, 2 if o != 2 else .5], '@law', r'$a^x=b$', [rf'${n(a)}^x={n(b)}$', f'So $x={o:g}$.'])
for a in [('250420E', 10, 100), ('230511E', 2, 2), ('P', 2, 8), ('P', 4, 2), ('P', 3, 9), ('P', 3, 1), ('P', 9, 3), ('P', 2, 4)]: fo(*a)
def ef(cd, law, x, y, fa, fb):
    v = fa ** x * fb ** y; num('law', cd, f'For a reaction rate $={law}$. If [A] is made {fa} times and [B] ' + ('is not changed' if fb == 1 else f'is made {fb} times') + ', the rate becomes', v, r'\text{times}', [fa * x + fb * y, fa * fb if fa * fb != v else v * 2, v * 2, v / 2], '@law', None, [rf'New rate ÷ old rate $=({fa})^{x}\times({fb})^{y}$', f'$={n(v)}$ times'])
for a in [('240515E', 'k[A][B]^2', 1, 2, 2, 1), ('230513E', 'k[A][B]', 1, 1, 2, 2), ('240509E', 'k[A][B]^2', 1, 2, 2, 2), ('P', 'k[A]^2[B]', 2, 1, 3, 2), ('P', 'k[A]^2[B]^0', 2, 0, 4, 5), ('P', 'k[A][B]^2', 1, 2, 3, 2)]: ef(*a)
OR = {'{2N2O5 -> 4NO2 + O2}': ('1', 'By experiment rate $=k[\\text{N}_2\\text{O}_5]$. > The power is 1.'), '{2H2O2 -> 2H2O + O2}': ('1', 'By experiment rate $=k[\\text{H}_2\\text{O}_2]$. > The power is 1.'), '{CH3CHO -> CH4 + CO}': ('3/2', 'By experiment rate $=k[\\text{CH}_3\\text{CHO}]^{3/2}$. > The power is 3/2.'), '{H2 + Br2 -> 2HBr}': ('3/2', 'Rate $=k[\\text{H}_2][\\text{Br}_2]^{1/2}$. > Order $=1+\\frac12$.'), '{2NH3 -> N2 + 3H2} on hot platinum': ('0', 'The platinum surface is fully covered, so concentration has no effect. > Order 0.'), '{2NO2 -> 2NO + O2}': ('2', 'Rate $=k[\\text{NO}_2]^2$. > The power is 2.'), '{2NO + 2H2 -> N2 + 2H2O}': ('3', 'Rate $=k[\\text{NO}]^2[\\text{H}_2]$. > Order $=2+1=3$.'), '{2NO + Cl2 -> 2NOCl}': ('3', 'Rate $=k[\\text{NO}]^2[\\text{Cl}_2]$. > Order $=2+1=3$.')}
C.ask('law', 'The overall order of the reaction @ is', OR, '@law', codes={'{2H2O2 -> 2H2O + O2}': '240509E 240504E', '{2NO + 2H2 -> N2 + 2H2O}': '240515M'})
UN = {'zero': (r'$\text{mol dm}^{-3}\,\text{s}^{-1}$', 'Put n = 0 in the general unit. > It is the same as the unit of rate.'), 'first': (r'$\text{s}^{-1}$', 'Put n = 1: the concentration unit cancels. > Only s⁻¹ is left.'), 'second': (r'$\text{mol}^{-1}\,\text{dm}^3\,\text{s}^{-1}$', 'Put n = 2: $(\\text{mol dm}^{-3})^{-1}\\text{s}^{-1}$. > That is mol⁻¹ dm³ s⁻¹.'), 'third': (r'$\text{mol}^{-2}\,\text{dm}^6\,\text{s}^{-1}$', 'Put n = 3: $(\\text{mol dm}^{-3})^{-2}\\text{s}^{-1}$. > That is mol⁻² dm⁶ s⁻¹.')}
C.ask('law', 'The unit of the rate constant of a @-order reaction is', UN, '@unit')
# ── end of sets ──
C.bank('Chemical Kinetics', {'Half-life': ('first', '@half'), 'Order and rate constant': ('law', '@unit'), 'Integrated rate law': ('first', '@first'), 'Effect of temperature': ('temperature', 'A common rule is that the rate doubles for every 10 °C rise. For n such rises the rate becomes $2^n$ times.'), 'Rate of reaction': ('rate', '@rate'),
       'Catalysis': ('temperature', '@cat'), 'Activation energy': ('temperature', 'Molecules must have a minimum energy to cross the energy barrier between reactants and products.'), 'Order of reaction': ('law', '@law'), 'Rate constant': ('law', '@law'), 'Reaction mechanism': ('law', '@rds')})
C.write()
