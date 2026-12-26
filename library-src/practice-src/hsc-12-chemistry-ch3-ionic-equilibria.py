#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 3 – Ionic Equilibria (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from math import log10, sqrt
from _chem12 import Chapter, n
C = Chapter('hsc-12-chemistry-ch3-ionic-equilibria', 'Ionic Equilibria')
C.dsl(r"""
K strong :: Strong electrolytes break up completely into ions in water. Weak electrolytes break up only partly, and an equilibrium is set up between ions and molecules.
K bl :: Brønsted–Lowry: an acid gives {H+}, a base takes {H+}. Remove one {H+} from an acid to get its conjugate base. Add one {H+} to a base to get its conjugate acid.
K lewis :: Lewis: an acid accepts an electron pair (it is short of electrons). A base donates an electron pair (it has a lone pair).
K ostwald :: Ostwald's dilution law: for a weak acid or base of concentration c and degree of dissociation α (small), $K=\alpha^2c$. On dilution α increases.
K ph :: pH measures the hydrogen ion concentration: $\text{pH}=-\log[\text{H}_3\text{O}^+]$. At 298 K, pH + pOH = 14.
K weak :: In a weak acid only a fraction α of the molecules ionise, so $[\text{H}^+]=\alpha c=\sqrt{K_ac}$, not c.
K hyd :: The stronger parent decides. Strong acid + weak base → acidic. Weak acid + strong base → basic. Strong + strong → neutral, no hydrolysis. Only the ion that comes from the weak parent reacts with water.
K buffer :: A buffer resists change in pH. Acidic buffer = weak acid + its salt with a strong base. Basic buffer = weak base + its salt with a strong acid. Use the Henderson–Hasselbalch equation.
K ksp :: For a sparingly soluble salt in a saturated solution, $K_{sp}$ is the product of the ion concentrations, each raised to its number in the formula. $S$ is the molar solubility.
K common :: Common ion effect: adding an ion already present in the equilibrium pushes it back, so the weak electrolyte dissociates less or the salt dissolves less.
K precip :: A salt starts to precipitate when the ionic product becomes equal to and then greater than $K_{sp}$.

# acids | Electrolytes, Acids & Bases
N <h4>Strong and weak electrolytes</h4><ul><li><b>Strong:</b> HCl, {HNO3}, {H2SO4}, NaOH, KOH, almost all salts.</li><li><b>Weak:</b> {CH3COOH}, {NH4OH}, HF, HCN.</li></ul>
N <h4>Three theories</h4><table><tr><th>Theory</th><th>Acid</th><th>Base</th></tr><tr><td>Arrhenius</td><td>gives {H+} in water</td><td>gives {OH-} in water</td></tr><tr><td>Brønsted–Lowry</td><td>proton donor</td><td>proton acceptor</td></tr><tr><td>Lewis</td><td>electron-pair acceptor ({BF3}, {AlCl3}, {H+}, {Ag+})</td><td>electron-pair donor ({NH3}, {H2O}, {OH-}, {F-})</td></tr></table><p><b>Amphoteric:</b> acts as both acid and base, e.g. {H2O}, {HCO3-}, {HSO4-}.</p>
F Conjugate base :: \text{acid}-\text{H}^+
F Conjugate acid :: \text{base}+\text{H}^+
T Take away one H and lower the charge by 1 for the conjugate base. Do it for exactly one proton.
Q 260515E | The conjugate base of {NH3} is
= {NH2-}
- {NH4+} || {NH^2-} || {OH-}
c @bl
> We want the conjugate <b>base</b>, so remove one {H+} from {NH3}.
> {NH3 - H+ -> NH2-}. One H goes and the charge falls from 0 to −1.
! {NH4+} is the conjugate <b>acid</b> of {NH3}.
Q 260512E | The conjugate acid of {NH3} is
= {NH4+}
- {NH2-} || {NH2OH} || {N2H4}
c @bl
> For a conjugate <b>acid</b> add one {H+}.
> {NH3 + H+ -> NH4+}
Q 260513M | The conjugate bases of {HCO3-} and {HS-} are respectively
= {CO3^2-} and {S^2-}
- {H2CO3} and {H2S} || {CO3^2-} and {H2S} || {H2CO3} and {S^2-}
c @bl
> Conjugate base = remove one {H+} from each.
> {HCO3- -> H+ + CO3^2-}
> {HS- -> H+ + S^2-}
! {H2CO3} and {H2S} come from adding {H+}: these are the conjugate acids.
Q 260418M | The conjugate bases of {H3PO3} and {H2SO4} are respectively
= {H2PO3-} and {HSO4-}
- {HPO3^2-} and {SO4^2-} || {H2PO3-} and {SO4^2-} || {H4PO3+} and {H3SO4+}
c @bl
> Remove only <b>one</b> proton from each acid.
> {H3PO3 -> H+ + H2PO3-} and {H2SO4 -> H+ + HSO4-}
! {SO4^2-} needs two protons removed, so it is the conjugate base of {HSO4-}, not of {H2SO4}.
Q 260415E | The conjugate base of {[Zn(H2O)4]^2+} is
= {[Zn(H2O)3(OH)]+}
- {[Zn(H2O)3]^2+} || {[Zn(H2O)5]^2+} || {[Zn(H2O)2(OH)2]}
c @bl
> One of the four water ligands gives away one {H+} and becomes {OH-}.
> {[Zn(H2O)4]^2+ -> [Zn(H2O)3(OH)]+ + H+}. The charge falls from +2 to +1.
Q 260513E | Which of the following is NOT amphoteric?
= {CO3^2-}
- {H2O} || {HCO3-} || {HSO4-}
c An amphoteric species must have an H it can donate and also be able to accept an {H+}.
> {H2O} gives {OH-} or {H3O+}. {HCO3-} gives {CO3^2-} or {H2CO3}. {HSO4-} gives {SO4^2-} or {H2SO4}. All three can do both.
> {CO3^2-} has no hydrogen to donate, so it can act only as a base.
Q 260418M | Which of the following is a Lewis acid?
= {BF3}
- {NH3} || {H2O} || {OH-}
c @lewis
> {NH3}, {H2O} and {OH-} all have lone pairs to donate: Lewis bases.
> Boron in {BF3} has only 6 electrons around it, so it accepts a pair to complete its octet: Lewis acid.
Q 260512M | Which of the following is a strong electrolyte?
= {KNO3}
- {CH3COOH} || {NH4OH} || HF
c @strong
> {CH3COOH} and HF are weak acids, {NH4OH} is a weak base: weak electrolytes.
> {KNO3} is a salt and is completely split into {K+} and {NO3-} in water: strong electrolyte.
Q 260416M | Which of the following is a weak electrolyte?
= {NH4OH}
- NaOH || HCl || NaCl
c @strong
> NaOH (strong base), HCl (strong acid) and NaCl (salt) dissociate fully.
> {NH4OH} is a weak base that ionises only partly: weak electrolyte.

# ostwald | Degree of Dissociation & Ostwald's Dilution Law
N <p>For {HA <=> H+ + A-} with initial concentration c:</p><table><tr><th></th><th>HA</th><th>{H+}</th><th>{A-}</th></tr><tr><td>Equilibrium</td><td>c(1 − α)</td><td>cα</td><td>cα</td></tr></table><p>So $K_a=\dfrac{\alpha^2c}{1-\alpha}$. When α is small (below about 5%), $1-\alpha\approx1$ and $K_a=\alpha^2c$.</p>
F Weak acid :: K_a=\alpha^2c,\quad\alpha=\sqrt{\dfrac{K_a}{c}}
F Ion concentration :: [\text{H}^+]=\alpha c=\sqrt{K_ac}
F Percent dissociation :: \alpha\times100
F Same acid, two dilutions :: \dfrac{\alpha_1}{\alpha_2}=\sqrt{\dfrac{c_2}{c_1}}
M Convert percent to a fraction first: 0.04% means α = 4 × 10⁻⁴.
M Write $K=\alpha^2c$ and solve for the unknown.
M For a square root make the power of 10 even: $1.8\times10^{-5}=18\times10^{-6}$.
T Percent to fraction is where most students lose this mark. Divide by 100 before squaring.

# ph | pH and pOH
N <p>Water ionises slightly: {H2O + H2O <=> H3O+ + OH-}. At 298 K, $K_w=[\text{H}_3\text{O}^+][\text{OH}^-]=10^{-14}$.</p><ul><li>pH below 7 acidic, 7 neutral, above 7 basic. Human blood: 7.36 to 7.42.</li><li>A change of 1 in pH means a 10-times change in {[H+]}.</li></ul>
F pH and pOH :: \text{pH}=-\log[\text{H}_3\text{O}^+],\quad\text{pOH}=-\log[\text{OH}^-]
F At 298 K :: \text{pH}+\text{pOH}=14
F From pH back :: [\text{H}^+]=10^{-\text{pH}}
F Logs to know :: \log2=0.301,\ \log3=0.477,\ \log5=0.699,\ \log1.8=0.255
M Is it strong or weak? Strong: {[H+]} = c × number of H⁺. Weak: {[H+]} = αc.
M Take the negative log. $-\log(a\times10^{-b})=b-\log a$.
M If pOH is asked for an acid, find pH first, then subtract from 14.
T {H2SO4} gives 2 H⁺ and {Ba(OH)2} gives 2 OH⁻. Multiply before you take the log.
Q 260420M | The normal pH range of human blood is
= 7.36 to 7.42
- 6.36 to 6.42 || 8.36 to 8.42 || 5.5 to 6.0
c Blood is a natural buffer ({H2CO3}/{HCO3-}) which keeps its pH slightly basic.
> Blood is slightly alkaline, so its pH is just above 7.
> The buffer holds it between 7.36 and 7.42.
Q 260514M | Which of the following 0.1 M solutions has the highest pH?
= NaOH
- {NH4OH} || {CH3COOH} || HCl
c Higher {[OH-]} means higher pH. At equal concentration a strong base has more {OH-} than a weak base.
> HCl and {CH3COOH} are acids, so their pH is below 7.
> {NH4OH} is a weak base, only partly ionised, so its {[OH-]} is far below 0.1 M.
> NaOH is fully ionised, {[OH-]} = 0.1 M, pH = 13: the highest.
Q 260417E | 20 mL of M/10 NaOH is mixed with 10 mL of M/10 {H2SO4}. The pH of the resulting solution at 298 K is
= 7
- 2 || 12 || 1
c Compare the moles of {H+} and {OH-}. If they are equal, the solution is neutral.
f $\text{millimoles}=M\times V(\text{mL})\times(\text{number of H}^+\text{ or OH}^-)$
> {OH-}: $0.1\times20\times1=2$ millimoles.
> {H+}: $0.1\times10\times2=2$ millimoles, because {H2SO4} gives 2 {H+}.
> They cancel exactly. {Na2SO4} (strong acid + strong base) does not hydrolyse, so pH = 7.
! Treating {H2SO4} as giving one {H+} leaves NaOH in excess and gives pH 12+.
Q 260512M | The pH of $10^{-8}$ M HCl at 25 °C is
= between 6 and 7
- 8 || exactly 7 || between 7 and 8
c In very dilute acid, the {H+} from water itself ($10^{-7}$ M) cannot be ignored.
> An acid can never have pH above 7, so 8 is impossible.
> Let water give x: $(10^{-8}+x)\,x=10^{-14}$, which gives $x=9.5\times10^{-8}$.
> Total $[\text{H}^+]=10^{-8}+9.5\times10^{-8}=1.05\times10^{-7}$ M.
> pH $=7-\log1.05=6.98$, which lies between 6 and 7.
! $-\log10^{-8}=8$ looks easy, but it would mean an acid is basic.

# hydrolysis | Hydrolysis of Salts
N <table><tr><th>Salt from</th><th>Example</th><th>Hydrolysis</th><th>Solution</th></tr><tr><td>Strong acid + strong base</td><td>NaCl, {KNO3}, {Na2SO4}</td><td>None</td><td>Neutral, pH 7</td></tr><tr><td>Weak acid + strong base</td><td>{CH3COONa}, KCN, {Na2CO3}</td><td>Anionic</td><td>Basic, pH &gt; 7</td></tr><tr><td>Strong acid + weak base</td><td>{NH4Cl}, {CuSO4}, {NH4NO3}</td><td>Cationic</td><td>Acidic, pH &lt; 7</td></tr><tr><td>Weak acid + weak base</td><td>{CH3COONH4}, {NH4CN}, {NH4F}</td><td>Both</td><td>Depends on $K_a$ and $K_b$</td></tr></table>
F Weak acid + weak base :: K_a>K_b\text{: acidic},\ K_a=K_b\text{: neutral},\ K_a<K_b\text{: basic}
F Conjugate pair :: \text{p}K_a+\text{p}K_b=14
M Split the salt into its parent acid and parent base.
M Mark each parent strong or weak.
M The strong one wins. If both are strong there is no hydrolysis.
T Strong bases to remember: NaOH, KOH, {Ba(OH)2}, {Ca(OH)2}. Strong acids: HCl, HBr, HI, {HNO3}, {H2SO4}, {HClO4}.
Q 260519E | Which of the following aqueous solutions turns blue litmus red?
= {NH4Cl}
- NaCl || {CH3COONa} || {K2CO3}
c @hyd
> Blue litmus turns red in an acidic solution, so we need a salt of a strong acid and a weak base.
> NaCl: strong + strong, neutral. {CH3COONa} and {K2CO3}: weak acid + strong base, basic.
> {NH4Cl}: HCl (strong) + {NH4OH} (weak). {NH4+ + H2O <=> NH4OH + H+}: acidic.
Q 260519M | Which of the following salts does NOT undergo hydrolysis in water?
= {KNO3}
- {CuSO4} || {CH3COONa} || {NH4Cl}
c @hyd
> {KNO3} comes from KOH (strong) and {HNO3} (strong). Neither ion reacts with water: no hydrolysis.
> {CuSO4} and {NH4Cl} have a weak-base cation. {CH3COONa} has a weak-acid anion. All three hydrolyse.
Q 260417M | A solution of which salt has pH = 7 because the salt is not hydrolysed?
= {Na2SO4}
- {FeCl3} || KCN || {NH4NO3}
c @hyd
> {Na2SO4}: NaOH (strong) + {H2SO4} (strong), so no hydrolysis and pH stays 7.
> {FeCl3} and {NH4NO3} give acidic solutions; KCN gives a basic solution.
Q 260514E | Which of the following is a salt of a weak acid and a weak base?
= {NH4CN}
- {NH4Cl} || NaCN || NaCl
c @hyd
> {NH4CN}: parents are {NH4OH} (weak base) and HCN (weak acid): correct.
> {NH4Cl} has strong HCl, NaCN has strong NaOH, NaCl has both strong.
Q 260418E | Which of the following aqueous salt solutions of equal concentration has the least pH?
= {NH4Cl}
- {KNO3} || {CH3COOK} || NaCN
c @hyd
> Least pH means most acidic.
> {KNO3} neutral (7), {CH3COOK} and NaCN basic (above 7).
> {NH4Cl} is acidic (below 7), so it has the least pH.
Q 260416E | Which of the following salts undergoes anionic hydrolysis?
= {CH3COONa}
- {NH4Cl} || {CuSO4} || {KNO3}
c Anionic hydrolysis means that the anion reacts with water. This happens when the anion comes from a weak acid.
> {CH3COO-} comes from acetic acid, a weak acid.
> {CH3COO- + H2O <=> CH3COOH + OH-}. The anion reacts, so it is anionic hydrolysis and the solution is basic.
> In {NH4Cl} and {CuSO4} it is the cation that reacts.
Q 260416E | Which of the following is a salt of a strong acid and a weak base?
= {CuSO4}
- {Na2CO3} || KCN || {K2SO4}
c @hyd
> {CuSO4}: {H2SO4} (strong acid) + {Cu(OH)2} (weak base): correct.
> {Na2CO3} and KCN: weak acid + strong base. {K2SO4}: both strong.

# buffer | Buffer Solutions
N <ul><li><b>Acidic buffer</b> (pH &lt; 7): {CH3COOH} + {CH3COONa}.</li><li><b>Basic buffer</b> (pH &gt; 7): {NH4OH} + {NH4Cl}.</li><li><b>How it works:</b> added {H+} is removed by the salt's anion; added {OH-} is removed by the weak acid. So pH hardly changes.</li><li><b>Uses:</b> blood pH, soil pH, medicines (citrate buffer for penicillin), analysis.</li></ul>
F Acidic buffer :: \text{pH}=\text{p}K_a+\log\dfrac{[\text{salt}]}{[\text{acid}]}
F Basic buffer :: \text{pOH}=\text{p}K_b+\log\dfrac{[\text{salt}]}{[\text{base}]}
F Equal concentrations :: \text{pH}=\text{p}K_a
M Decide: acidic buffer or basic buffer?
M Find $\text{p}K_a$ (or $\text{p}K_b$) with the negative log.
M Put salt on <b>top</b> in the log term.
M For a basic buffer you get pOH. Subtract it from 14 for pH.
T If [salt] = [acid], log 1 = 0 and pH = pKa. No calculation needed.

# ksp | Solubility Product & Common Ion Effect
N <p>For a salt {B_xA_y} with solubility S mol dm⁻³: {[B]} = xS and {[A]} = yS, so $K_{sp}=(xS)^x(yS)^y=x^xy^yS^{x+y}$.</p><table><tr><th>Type</th><th>Example</th><th>$K_{sp}$</th></tr><tr><td>BA</td><td>AgCl, {BaSO4}</td><td>$S^2$</td></tr><tr><td>{BA2} or {B2A}</td><td>{PbI2}, {Ag2CrO4}</td><td>$4S^3$</td></tr><tr><td>{BA3}</td><td>{Al(OH)3}</td><td>$27S^4$</td></tr><tr><td>{B3A2}</td><td>{Ca3(PO4)2}</td><td>$108S^5$</td></tr></table>
F AB type :: K_{sp}=S^2,\quad S=\sqrt{K_{sp}}
F AB₂ type :: K_{sp}=4S^3,\quad S=\sqrt[3]{K_{sp}/4}
F Mass solubility :: \text{g dm}^{-3}=S\times M
F Precipitation :: \text{ionic product}>K_{sp}
M Count the ions and pick $S^2$, $4S^3$, $27S^4$ or $108S^5$.
M If solubility is in g dm⁻³, divide by molar mass to get mol dm⁻³ <b>before</b> using Ksp.
M If the answer is wanted in g dm⁻³, multiply S by molar mass at the end.
T Check the unit in the options first: mol dm⁻³ or g dm⁻³. The setter always puts both.
Q 260514M | The correct expression for the solubility product of calcium phosphate, {Ca3(PO4)2}, in terms of molar solubility S is
= $108S^5$
- $27S^4$ || $4S^3$ || $36S^5$
c @ksp
f $K_{sp}=[\text{Ca}^{2+}]^3[\text{PO}_4^{3-}]^2$
> {Ca3(PO4)2 <=> 3Ca^2+ + 2PO4^3-}, so {[Ca^2+]} = 3S and {[PO4^3-]} = 2S.
> $K_{sp}=(3S)^3(2S)^2=27S^3\times4S^2$
> $K_{sp}=108S^5$
! Raise the whole term (3S) to the power, including the 3.
Q 260417E | The relation between solubility S and solubility product of silver oxalate, {Ag2C2O4}, is
= $S=\left(\dfrac{K_{sp}}{4}\right)^{1/3}$
- $S=\sqrt{K_{sp}}$ || $S=\left(\dfrac{K_{sp}}{27}\right)^{1/4}$ || $S=\left(\dfrac{K_{sp}}{2}\right)^{1/3}$
c @ksp
f $K_{sp}=[\text{Ag}^+]^2[\text{C}_2\text{O}_4^{2-}]$
> {Ag2C2O4 <=> 2Ag+ + C2O4^2-}, so {[Ag+]} = 2S and {[C2O4^2-]} = S.
> $K_{sp}=(2S)^2\times S=4S^3$
> $S^3=\dfrac{K_{sp}}{4}$, so $S=\left(\dfrac{K_{sp}}{4}\right)^{1/3}$.
""")
M = r'\text{M}'; mold = r'\text{mol dm}^{-3}'
def lg(v): return n(log10(v), 3)
# Ostwald
def ka(codes, q, p, c, base=False):
    a = p / 100; v = a * a * c; k = 'K_b' if base else 'K_a'
    C.num('ostwald', codes, q, v, '', [p * p * c, a * c, a * a / c], '@ostwald', f'${k}=\\alpha^2c$', [rf'$\alpha=\dfrac{{{p}}}{{100}}={n(a)}$', rf'${k}=({n(a)})^2\times{c}={n(a * a)}\times{c}$', rf'${k}={n(v)}$'], 'Squaring the percent itself (without dividing by 100) makes the answer 10⁴ times too big.')
ka('260514E', 'A weak monobasic acid is 0.04% dissociated in 0.2 M solution. Its dissociation constant is', .04, .2)
ka('260512E', 'A 0.02 M solution of a weak monobasic acid is 0.08% dissociated. The dissociation constant of the acid is', .08, .02)
def conc(codes, q, k, a, base=False):
    v = k / a / a; s = 'K_b' if base else 'K_a'
    C.num('ostwald', codes, q, v, M, [k / a, a * a / k, v / 10], '@ostwald', rf'$c=\dfrac{{{s}}}{{\alpha^2}}$', [rf'$\alpha={n(a)}$, so $\alpha^2={n(a * a)}$', rf'$c=\dfrac{{{n(k)}}}{{{n(a * a)}}}={n(v)}$ M'])
conc('260419M', r'A weak base ($K_b=1.69\times10^{-5}$) is 1.3% dissociated at 298 K. Its concentration is', 1.69e-5, .013, True)
conc('260419E', r'A weak monobasic acid ($K_a=1.8\times10^{-5}$) has a degree of dissociation 0.01. Its molar concentration is', 1.8e-5, .01)
C.num('ostwald', '260514E', r'What mass of acetic acid (M = 60) must be present per litre so that it is 1.3% dissociated? ($K_a=1.8\times10^{-5}$)', 1.8e-5 / .013 ** 2 * 60, r'\text{g}', [.1065, 60, 1.8], '@ostwald', r'$c=\dfrac{K_a}{\alpha^2}$', [r'$\alpha=0.013$, $\alpha^2=1.69\times10^{-4}$', r'$c=\dfrac{1.8\times10^{-5}}{1.69\times10^{-4}}=0.1065$ M', r'Mass per litre $=0.1065\times60=6.39$ g'])
for codes, q, k, c, pct in [('260515M', r'The degree of dissociation of 0.01 M {NH4OH} is ($K_b=1.8\times10^{-5}$)', 1.8e-5, .01, 0), ('260418E', r'The percentage dissociation of a monobasic organic acid ($K_a=1.96\times10^{-8}$) in 0.01 M solution is', 1.96e-8, .01, 1)]:
    a = sqrt(k / c); C.num('ostwald', codes, q, a * (100 if pct else 1), r'\%' if pct else '', [k / c * (100 if pct else 1), sqrt(k * c) * (100 if pct else 1), a * (1 if pct else 100)], '@ostwald', r'$\alpha=\sqrt{\dfrac Kc}$', [rf'$\dfrac Kc=\dfrac{{{n(k)}}}{{{c}}}={n(k / c)}$', rf'$\alpha=\sqrt{{{n(k / c)}}}={n(a)}$'] + ([rf'Percentage $={n(a)}\times100={n(a * 100)}\%$'] if pct else []))
C.num('ostwald', '260420M', 'A 0.05 M weak monobasic acid is 4% dissociated. Its percentage dissociation in 0.1 M solution is', 4 / sqrt(2), r'\%', [2, 5.66, 8], '@ostwald', r'$\dfrac{\alpha_2}{\alpha_1}=\sqrt{\dfrac{c_1}{c_2}}$', ['$K_a$ is the same in both solutions: $\\alpha_1^2c_1=\\alpha_2^2c_2$', r'$\alpha_2=4\times\sqrt{\dfrac{0.05}{0.1}}=4\times0.707$', r'$\alpha_2=2.83\%$. The solution is more concentrated, so dissociation is less: sensible.'], 'α is not inversely proportional to c but to √c, so 2% is wrong.')
C.num('ostwald', '260513M', 'A 0.05 M weak monobasic acid is 18% dissociated. At what concentration will it be 10% dissociated? (use $K_a=\\alpha^2c$)', .05 * 3.24, M, [.09, .0278, .0154], '@ostwald', r'$\alpha_1^2c_1=\alpha_2^2c_2$', [r'$c_2=c_1\left(\dfrac{\alpha_1}{\alpha_2}\right)^2=0.05\times\left(\dfrac{18}{10}\right)^2$', r'$c_2=0.05\times3.24=0.162$ M'], 'Less dissociation needs a more concentrated solution, so the answer must be bigger than 0.05 M.')
C.num('ostwald', '260515M', r'The concentration of acetate ions in 0.1 M acetic acid is ($K_a=1.8\times10^{-5}$)', sqrt(1.8e-6), M, [1.8e-6, .1, 1.34e-2], '@weak', r'$[\text{CH}_3\text{COO}^-]=\sqrt{K_ac}$', [r'$K_ac=1.8\times10^{-5}\times0.1=1.8\times10^{-6}$', r'$[\text{CH}_3\text{COO}^-]=\sqrt{1.8\times10^{-6}}=1.34\times10^{-3}$ M'], '0.1 M would be true only for a strong acid.')
C.num('ostwald', '260513E', 'The degree of ionisation of pure water at 298 K is (molar concentration of water = 55.5 M)', 1e-7 / 55.5, '', [1e-7, 55.5e-7, 1.8e-16], 'Degree of ionisation = concentration ionised ÷ total concentration.', r'$\alpha=\dfrac{[\text{H}^+]}{[\text{H}_2\text{O}]}$', [r'In pure water at 298 K $[\text{H}^+]=10^{-7}$ M.', r'1 litre of water has $\dfrac{1000}{18}=55.5$ mol.', r'$\alpha=\dfrac{10^{-7}}{55.5}=1.8\times10^{-9}$'])
# pH
def ph(codes, q, h, pre, pOH=False, cands=(), c='@ph', oh=False):
    p = -log10(h); m, e = f'{h:.3e}'.split('e'); m = float(m); e = -int(e)
    s = list(pre); sym = r'\text{OH}^-' if oh else r'\text{H}_3\text{O}^+'; name = r'\text{pOH}' if oh else r'\text{pH}'
    s.append(rf'${name}=-\log({n(h)})={e}-\log{n(m)}={n(p)}$' if m != 1 else rf'${name}=-\log(10^{{-{e}}})={e}$')
    v = p
    if pOH: v = 14 - p; s.append(rf'$\text{{{"pH" if oh else "pOH"}}}=14-{n(p)}={n(v, 4)}$')
    C.num('ph', codes, q, v, '', list(cands) + [14 - v, v + 1, v - 1], c, rf'${name}=-\log[{sym}]$' + (r', $\ \text{pH}+\text{pOH}=14$' if pOH else ''), s, sig=4)
ph('260520M', 'The pH of 0.01 M acetic acid that is 1% ionised is', 1e-4, [r'$[\text{H}^+]=\alpha c=0.01\times0.01=10^{-4}$ M'], cands=[2], c='@weak')
ph('260519M', 'Phosphoric acid is 80% dissociated (first step) in 0.02 M solution at 25 °C. The pH is', .016, [r'$[\text{H}^+]=\alpha c=0.80\times0.02=0.016$ M'], cands=[1.7], c='@weak')
ph('260514M', 'The pOH of a 0.002 M solution of a strong monoprotic acid at 298 K is', .002, [r'Strong acid: $[\text{H}^+]=0.002=2\times10^{-3}$ M'], True)
ph('260512M', r'The pOH of a solution with $[\text{H}_3\text{O}^+]=1\times10^{-4}$ M at 298 K is', 1e-4, ['The question gives {[H3O+]}, so find pH first.'], True, cands=[4])
ph('260415E', 'The pOH of 0.001 M HCl at 298 K is', 1e-3, [r'HCl is a strong acid: $[\text{H}^+]=10^{-3}$ M'], True, cands=[3])
ph('260419M', r'The pH of a solution containing $5\times10^{-4}$ M {H+} is', 5e-4, ['{[H+]} is given directly.'], cands=[4, 3.7])
ph('260420E', 'What is the pH of 1 M HCl (complete dissociation)?', 1.0, ['HCl is strong, so {[H+]} = 1 M.', '$\\log1=0$'], cands=[1, 14, 7])
ph('P', 'The pH of 0.005 M {Ba(OH)2} at 298 K is', .01, [r'{Ba(OH)2} gives 2 {OH-}: $[\text{OH}^-]=2\times0.005=0.01$ M'], True, oh=True, cands=[2, 11.7])
C.num('ph', '260520M', 'The pH of a solution of weak base BOH is 9.75 at 298 K. The {[OH-]} is', 10 ** -4.25, M, [10 ** -9.75, 4.25, 10 ** -5.25], '@ph', r'$[\text{OH}^-]=10^{-\text{pOH}}$', ['pOH $=14-9.75=4.25$', r'$[\text{OH}^-]=10^{-4.25}=10^{-5}\times10^{0.75}$', r'$10^{0.75}=5.62$, so $[\text{OH}^-]=5.62\times10^{-5}$ M'], '$10^{-9.75}$ is {[H+]}, not {[OH-]}.')
C.num('ph', '260419E', 'The {[H3O+]} of a solution of pH 4.25 is', 10 ** -4.25, M, [10 ** -9.75, 4.25e-4, 1.78e-4], '@ph', r'$[\text{H}_3\text{O}^+]=10^{-\text{pH}}$', [r'$[\text{H}_3\text{O}^+]=10^{-4.25}$', 'Write $-4.25=-5+0.75$ so that the log part is positive.', r'$10^{0.75}=5.62$, so $[\text{H}_3\text{O}^+]=5.62\times10^{-5}$ M'])
C.num('ph', '260420E', 'The pH of solution A is 4. Solution B has {[H+]} three times that of A. The pH of B is', 4 - log10(3), '', [4 + log10(3), 1.33, 12], '@ph', r'$\text{pH}=-\log[\text{H}^+]$', [r'$[\text{H}^+]_A=10^{-4}$, so $[\text{H}^+]_B=3\times10^{-4}$ M', r'$\text{pH}_B=4-\log3=4-0.477=3.52$'], 'More {H+} means <b>lower</b> pH, so 4.48 cannot be right.')
C.num('ph', '260418M', 'What is the molarity of an {H2SO4} solution of pH 4 (complete dissociation)?', 5e-5, M, [1e-4, 2e-4, 2.5e-5], '@ph', r'$[\text{H}^+]=2\times M$', [r'$[\text{H}^+]=10^{-4}$ M', 'Each {H2SO4} gives 2 {H+}.', r'$M=\dfrac{10^{-4}}{2}=5\times10^{-5}$ M'])
C.num('hydrolysis', '260519M', r'The $\text{p}K_b$ of fluoride ion at 25 °C is 10.83. The $K_a$ of HF is', 10 ** -3.17, '', [10 ** -10.83, 3.17, 10 ** -4.17], 'HF and {F-} are a conjugate acid–base pair, so the product of their constants is $K_w$.', r'$\text{p}K_a+\text{p}K_b=14$', [r'$\text{p}K_a=14-10.83=3.17$', r'$K_a=10^{-3.17}=10^{-4}\times10^{0.83}$', r'$K_a=6.76\times10^{-4}$'])
# buffers
def buf(codes, q, k, salt, acid, basic=False, pk=None):
    p = pk if pk else -log10(k); r = salt / acid; o = p + log10(r); pn = 'K_b' if basic else 'K_a'; nm = 'pOH' if basic else 'pH'
    s = ([rf'$\text{{p}}{pn}=-\log({n(k)})={n(p)}$'] if not pk else [rf'$\text{{p}}{pn}={p}$ is given.']) + [rf'$\log\dfrac{{[\text{{salt}}]}}{{[\text{{{"base" if basic else "acid"}}}]}}=\log\dfrac{{{salt}}}{{{acid}}}={n(log10(r)) if r != 1 else 0}$', rf'$\text{{{nm}}}={n(p)}+({n(log10(r)) if r != 1 else 0})={n(o)}$']
    v = o
    if basic: v = 14 - o; s.append(rf'It is a basic buffer, so $\text{{pH}}=14-{n(o)}={n(v)}$')
    C.num('buffer', codes, q, v, '', [p - log10(r) if not basic else o, 14 - p + log10(r) if basic else 14 - v, p if r != 1 else p + 1], '@buffer', rf'$\text{{{nm}}}=\text{{p}}{pn}+\log\dfrac{{[\text{{salt}}]}}{{[\text{{{"base" if basic else "acid"}}}]}}$', s, 'Salt goes on top inside the log. ' + ('And the formula gives pOH, not pH.' if basic else 'Turning it over changes the sign of the log term.'))
buf('260515M', r'A buffer contains 0.02 M weak acid ($K_a=7.2\times10^{-4}$) and 0.04 M of its salt with a strong base. Its pH is', 7.2e-4, .04, .02)
buf('260513E', r'A buffer contains 0.01 M {NH4Cl} and 0.1 M {NH4OH} ($\text{p}K_b=5$). Its pH is', None, .01, .1, True, 5)
buf('260420E', r'A buffer contains 0.1 M {CH3COOH} and 0.1 M {CH3COONa}. Its pH is ($K_a=1.8\times10^{-5}$)', 1.8e-5, .1, .1)
C.num('buffer', '260519E', r'40 mL of 0.1 M {Ba(HCOO)2} is mixed with 20 mL of 0.1 M HCOOH ($\text{p}K_a=5$). The pH of the mixture is', 5 + log10(4), '', [5 + log10(2), 5 - log10(4), 5], '@buffer', r'$\text{pH}=\text{p}K_a+\log\dfrac{[\text{HCOO}^-]}{[\text{HCOOH}]}$', ['Each {Ba(HCOO)2} gives <b>2</b> formate ions.', 'Millimoles of {HCOO-} $=40\\times0.1\\times2=8$', 'Millimoles of HCOOH $=20\\times0.1=2$', 'Both are in the same volume, so use millimoles directly.', r'$\text{pH}=5+\log\dfrac82=5+\log4=5+0.60=5.60$'], 'Missing the factor 2 gives pH 5.30.')
# Ksp
def solub(codes, q, k, mm=None, ab2=False):
    S = (k / 4) ** (1 / 3) if ab2 else sqrt(k); v = S * mm if mm else S
    s = ['{BA2} type: $K_{sp}=4S^3$' if ab2 else 'BA type gives one {B+} and one {A-}: $K_{sp}=S^2$', rf'$S={chr(92)}sqrt[3]{{\dfrac{{{n(k)}}}{{4}}}}={n(S)}\ \text{{mol dm}}^{{-3}}$' if ab2 else rf'$S=\sqrt{{{n(k)}}}={n(S)}\ \text{{mol dm}}^{{-3}}$']
    if mm: s.append(rf'In g dm⁻³: $S\times M={n(S)}\times{mm}={n(v)}$')
    C.num('ksp', codes, q, v, r'\text{g dm}^{-3}' if mm else mold, [S if mm else k / 2, S / mm if mm else S / 2, sqrt(k) * (mm or 1) if ab2 else v * 10], '@ksp', '$K_{sp}=4S^3$' if ab2 else '$K_{sp}=S^2$', s, 'Do not stop at mol dm⁻³ when the question asks for g dm⁻³.' if mm else None)
solub('260519E', r'The solubility product of {BA2} (M = 175 g mol⁻¹) is $1.08\times10^{-10}$. Its solubility in g dm⁻³ is', 1.08e-10, 175, True)
solub('260515E', r'The solubility product of a salt BA (M = 188 g mol⁻¹) is $5.2\times10^{-13}$. Its solubility in g dm⁻³ is', 5.2e-13, 188)
solub('260416M', r'The solubility of a salt BA (M = 190 g mol⁻¹, $K_{sp}=6.4\times10^{-13}$) in g dm⁻³ is', 6.4e-13, 190)
solub('260513M', r'The solubility product of a sparingly soluble salt BA at 25 °C is $6.0\times10^{-13}$. Its molar solubility is', 6e-13)
solub('260417M', r'If $K_{sp}$ of BA is $8.56\times10^{-5}$ at 293 K, its solubility is', 8.56e-5)
def kspq(codes, q, S, ab2, pre=()):
    v = 4 * S ** 3 if ab2 else S * S
    C.num('ksp', codes, q, v, '', [S ** 3 if ab2 else 4 * S ** 3, S * S if ab2 else 2 * S, 27 * S ** 4], '@ksp', '$K_{sp}=4S^3$' if ab2 else '$K_{sp}=S^2$', list(pre) + [rf'$K_{{sp}}=4\times({n(S)})^3=4\times{n(S ** 3)}$' if ab2 else rf'$K_{{sp}}=({n(S)})^2$', rf'$K_{{sp}}={n(v)}$'], 'For an {AB2} salt the factor 4 comes from $(2S)^2$. Do not drop it.' if ab2 else None)
kspq('260512E', r'The solubility of a salt BA is $1.2\times10^{-5}\ \text{mol dm}^{-3}$. Its solubility product is', 1.2e-5, False)
kspq('260418M', r'The solubility of {AB2} is $1\times10^{-6}\ \text{mol dm}^{-3}$. Its solubility product is', 1e-6, True)
kspq('260418E', r'The solubility of a salt {AX2} is $6\times10^{-12}\ \text{mol dm}^{-3}$. Its solubility product is', 6e-12, True)
kspq('260417E', r'The solubility of {AB2} (M = 187.8 g mol⁻¹) is $18.78\times10^{-4}\ \text{g dm}^{-3}$. Its solubility product is', 1e-5, True, [r'Change to mol dm⁻³: $S=\dfrac{18.78\times10^{-4}}{187.8}=10^{-5}$'])
kspq('260415E', r'100 mL of a saturated solution of BA contains $10^{-4}$ mol of the salt. Its solubility product is', 1e-3, False, [r'100 mL has $10^{-4}$ mol, so 1 dm³ has $10^{-3}$ mol: $S=10^{-3}$ M'])
C.num('ksp', '260416E', r'For BA, $K_{sp}=4\times10^{-13}$. If $[\text{B}^+]=1\times10^{-6}$ M, the concentration of {A-} at saturation is', 4e-7, M, [6.32e-7, 4e-19, 2.5e-6], '@ksp', r'$[\text{A}^-]=\dfrac{K_{sp}}{[\text{B}^+]}$', [r'$K_{sp}=[\text{B}^+][\text{A}^-]$', r'$[\text{A}^-]=\dfrac{4\times10^{-13}}{1\times10^{-6}}=4\times10^{-7}$ M'], 'The two ions are not equal here, so do not take the square root.')
C.num('ksp', '260416M', r'The solubility of AgCl in 0.1 M NaCl is ($K_{sp}=1.8\times10^{-10}$)', 1.8e-9, mold, [1.34e-5, 1.8e-10, 1.8e-11], '@common', r'$S=\dfrac{K_{sp}}{[\text{Cl}^-]}$', ['NaCl is strong, so {[Cl-]} from it = 0.1 M. The {Cl-} from AgCl is negligible.', r'$[\text{Ag}^+][\text{Cl}^-]=K_{sp}\Rightarrow S\times0.1=1.8\times10^{-10}$', r'$S=1.8\times10^{-9}\ \text{mol dm}^{-3}$, far below $1.34\times10^{-5}$ in pure water.'], '$\\sqrt{K_{sp}}$ is the solubility in pure water only.')
oh = sqrt(1.2e-10)
C.num('ksp', '260515E', r'What is the highest pH at which 0.1 M {Mg^2+} stays in solution without precipitating as {Mg(OH)2}? ($K_{sp}=1.2\times10^{-11}$)', 14 + log10(oh), '', [-log10(oh), 10.04, 11.04], '@precip', r'$K_{sp}=[\text{Mg}^{2+}][\text{OH}^-]^2$', [r'At the limit $[\text{OH}^-]^2=\dfrac{1.2\times10^{-11}}{0.1}=1.2\times10^{-10}$', rf'$[\text{{OH}}^-]=\sqrt{{1.2\times10^{{-10}}}}={n(oh)}$ M', rf'$\text{{pOH}}=5-\log1.095={n(-log10(oh))}$', rf'$\text{{pH}}=14-{n(-log10(oh))}={n(14 + log10(oh))}$'], '4.96 is pOH. Subtract from 14.')
C.bank('Ionic Equilibria', {'pH of strong acid': ('ph', '@ph'), 'pH of strong base': ('ph', '@ph'), 'Solubility product': ('ksp', '@ksp'), 'Buffer solutions': ('buffer', '@buffer'), 'Acid–base theories': ('acids', '@lewis'), 'Hydrolysis of salts': ('hydrolysis', '@hyd'), 'Ostwald dilution law': ('ostwald', '@ostwald')})
C.write()
