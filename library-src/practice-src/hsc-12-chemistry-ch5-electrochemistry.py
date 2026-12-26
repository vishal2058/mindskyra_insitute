#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 5 – Electrochemistry (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from math import log10
from _chem12 import Chapter, n
C = Chapter('hsc-12-chemistry-ch5-electrochemistry', 'Electrochemistry')
C.dsl(r"""
K cond :: Conductivity κ is the conductance of 1 cm³ of solution. Molar conductivity Λ is the conducting power of all the ions given by 1 mole of electrolyte: $\Lambda=1000\kappa/c$.
K cell :: Resistance depends on the shape of the conductivity cell. The cell constant (l/a) removes this effect: $\kappa=\text{cell constant}/R$.
K kohl :: Kohlrausch's law: at infinite dilution every ion conducts independently. So $\Lambda_0$ of an electrolyte is the sum of the values of its ions, and $\Lambda_0$ values can be added and subtracted like equations.
K alpha :: A weak electrolyte is only partly dissociated. Its molar conductivity compared with the value at infinite dilution gives the degree of dissociation: $\alpha=\Lambda/\Lambda_0$.
K far :: Charge = current × time in seconds. One faraday (96500 C) is the charge of one mole of electrons. The half-reaction tells how many moles of electrons are needed per mole of product.
K far2 :: Faraday's second law: when the same charge passes through different cells, equal moles of electrons are used in each, so masses are in the ratio of M ÷ (electrons per ion).
K emf :: Cell potential = reduction potential of the cathode − reduction potential of the anode. In cell notation the anode (oxidation) is on the left and the cathode (reduction) on the right.
K sign :: The value for oxidation is the same number as for reduction but with the opposite sign. Electrode potential is intensive, so multiplying the equation does not change it.
K nernst :: The Nernst equation corrects the standard potential for concentration. Put products over reactants inside the log; pure solids and liquids are taken as 1.
K spont :: The metal with the lower (more negative) reduction potential is oxidised and can displace the metal with the higher reduction potential. The cell reaction is spontaneous if $E^\circ_{cell}$ is positive.
K gibbs :: Electrical work equals the decrease in Gibbs energy: $\Delta G^\circ=-nFE^\circ_{cell}$. The same $E^\circ$ also gives the equilibrium constant.
K galv :: Oxidation always takes place at the anode and reduction at the cathode. In a galvanic cell the anode is negative; in an electrolytic cell the anode is positive.
K batt :: Learn four things for each commercial cell: anode, cathode, electrolyte and whether it is rechargeable.

# conductance | Conductance & Molar Conductivity
N <ul><li>Metals conduct by electrons; conduction falls on heating. Electrolytes conduct by ions; conduction rises on heating.</li><li>On dilution κ <b>decreases</b> (fewer ions per cm³) but Λ <b>increases</b> (more dissociation, freer ions).</li><li>Units: G in siemens (S = Ω⁻¹), κ in S cm⁻¹, Λ in S cm² mol⁻¹.</li></ul>
F Conductivity :: \kappa=\dfrac{\text{cell constant}}{R}=\dfrac1R\times\dfrac la
F Molar conductivity :: \Lambda=\dfrac{1000\,\kappa}{c}
F Concentration :: c=\dfrac{1000\,\kappa}{\Lambda}
M Which two of R, κ, c, Λ and cell constant are known?
M Use $\kappa=$ cell constant/R to go between R and κ.
M Use $\Lambda=1000\kappa/c$ with κ in S cm⁻¹ and c in mol dm⁻³.
T The 1000 converts cm³ to dm³. Leave it out only if everything is in SI units (κ in S m⁻¹, c in mol m⁻³).

# kohlrausch | Kohlrausch's Law & Degree of Dissociation
N <p>For strong electrolytes $\Lambda=\Lambda_0-a\sqrt c$, a straight line, so $\Lambda_0$ is found by extending the graph to c = 0. For weak electrolytes the curve rises steeply and cannot be extended, so we use Kohlrausch's law.</p><p>Example: $\Lambda_0(\text{CH}_3\text{COOH})=\Lambda_0(\text{CH}_3\text{COONa})+\Lambda_0(\text{HCl})-\Lambda_0(\text{NaCl})$.</p>
F Kohlrausch :: \Lambda_0=n_+\lambda^0_++n_-\lambda^0_-
F Degree of dissociation :: \alpha=\dfrac{\Lambda}{\Lambda_0}
F Hydrogen ion :: [\text{H}^+]=\alpha c
F Acid constant :: K_a=\dfrac{\alpha^2c}{1-\alpha}
M Write the wanted electrolyte. Which salt gives its anion? Which acid gives H⁺?
M Add these two and subtract the salt made of the leftover ions.
M For weak acids find $\alpha=\Lambda/\Lambda_0$, then $[\text{H}^+]=\alpha c$.
T Check the ions like algebra: ({CH3COO-} + {Na+}) + ({H+} + {Cl-}) − ({Na+} + {Cl-}) leaves {CH3COO- + H+}.
Q 260419E | $\Lambda_0$ of {H2SO4}, {K2SO4} and {CH3COOK} are x, y and z S cm² mol⁻¹. $\Lambda_0$ of {CH3COOH} is
= $z+\dfrac{x-y}{2}$
- $x-y+2z$ || $x+y+z$ || $z+x-y$
c @kohl
f $\Lambda_0(\text{CH}_3\text{COOH})=\lambda_{\text{CH}_3\text{COO}^-}+\lambda_{\text{H}^+}$
> $x=2\lambda_{\text{H}^+}+\lambda_{\text{SO}_4^{2-}}$ and $y=2\lambda_{\text{K}^+}+\lambda_{\text{SO}_4^{2-}}$
> Subtract: $x-y=2(\lambda_{\text{H}^+}-\lambda_{\text{K}^+})$, so $\lambda_{\text{H}^+}-\lambda_{\text{K}^+}=\dfrac{x-y}{2}$
> $z=\lambda_{\text{CH}_3\text{COO}^-}+\lambda_{\text{K}^+}$
> Add: $z+\dfrac{x-y}{2}=\lambda_{\text{CH}_3\text{COO}^-}+\lambda_{\text{H}^+}=\Lambda_0(\text{CH}_3\text{COOH})$
! {H2SO4} has two {H+}, so x − y must be halved.

# electrolysis | Electrolysis & Faraday's Laws
N <h4>Electrons needed</h4><table><tr><th>Half-reaction</th><th>Faraday per mole</th></tr><tr><td>{Ag+ + e- -> Ag}</td><td>1 F</td></tr><tr><td>{Cu^2+ + 2e- -> Cu}</td><td>2 F</td></tr><tr><td>{Al^3+ + 3e- -> Al}</td><td>3 F</td></tr><tr><td>{2Cl- -> Cl2 + 2e-}</td><td>2 F per mole {Cl2}</td></tr><tr><td>{2H2O -> O2 + 4H+ + 4e-}</td><td>4 F per mole {O2}</td></tr><tr><td>{MnO4- -> Mn^2+}</td><td>5 F</td></tr></table>
F Charge :: Q=I\times t
F Moles of electrons :: \dfrac{Q}{96500}
F Mass deposited :: W=\dfrac{I\,t}{96500}\times\dfrac{M}{n}
F Same charge :: \dfrac{W_1}{W_2}=\dfrac{M_1/n_1}{M_2/n_2}
M Time in <b>seconds</b>: min × 60, h × 3600.
M $Q=It$, then moles of electrons $=Q/96500$.
M Moles of product = moles of electrons ÷ n (from the half-reaction).
M Multiply by molar mass, or by 22.4 dm³ for a gas at STP.
T The road is always the same: I, t → Q → mol e⁻ → mol product → mass.

# cells | Galvanic Cells, Electrodes & Batteries
N <table><tr><th></th><th>Galvanic cell</th><th>Electrolytic cell</th></tr><tr><td>Energy</td><td>Chemical → electrical</td><td>Electrical → chemical</td></tr><tr><td>Reaction</td><td>Spontaneous</td><td>Non-spontaneous</td></tr><tr><td>Anode</td><td>Negative (oxidation)</td><td>Positive (oxidation)</td></tr><tr><td>Cathode</td><td>Positive (reduction)</td><td>Negative (reduction)</td></tr></table>
N <h4>Commercial cells</h4><table><tr><th>Cell</th><th>Anode</th><th>Cathode</th><th>Electrolyte</th></tr><tr><td>Dry cell</td><td>Zn</td><td>Graphite + {MnO2}</td><td>{NH4Cl} + {ZnCl2} paste</td></tr><tr><td>Lead storage</td><td>Pb</td><td>{PbO2}</td><td>38% {H2SO4}</td></tr><tr><td>Ni–Cd</td><td>Cd</td><td>{NiO2}</td><td>Alkaline</td></tr><tr><td>{H2}–{O2} fuel cell</td><td>{H2}</td><td>{O2}</td><td>Hot KOH</td></tr></table>
F Anode :: \text{oxidation (loss of }e^-)
F Cathode :: \text{reduction (gain of }e^-)
F Electron flow (galvanic) :: \text{anode}\to\text{cathode in the wire}
T “An Ox, Red Cat”: Anode = Oxidation, Reduction = Cathode. True for both kinds of cell.
Q P | During the discharge of a lead storage battery, the substance formed at both electrodes is
= {PbSO4}
- {PbO2} || Pb || PbO
c @batt
> Anode: {Pb + SO4^2- -> PbSO4 + 2e-}
> Cathode: {PbO2 + 4H+ + SO4^2- + 2e- -> PbSO4 + 2H2O}
> {PbSO4} forms at both. {H2SO4} is used up, so its density falls as the battery discharges.
Q P | The product formed in a hydrogen–oxygen fuel cell is
= water
- hydrogen peroxide || ozone || potassium hydride
c A fuel cell converts the energy of combustion of a fuel directly into electricity.
> Anode: {2H2 + 4OH- -> 4H2O + 4e-}. Cathode: {O2 + 2H2O + 4e- -> 4OH-}.
> Add them: {2H2 + O2 -> 2H2O}. Only water is formed, so it does not pollute.

# potential | Standard Electrode Potential & EMF
N <p>By agreement the standard hydrogen electrode (SHE) has $E^\circ=0$ V. All tables list <b>reduction</b> potentials.</p><p>Some values: {Mg} −2.37, {Al} −1.66, {Zn} −0.76, {Fe} −0.44, {Cd} −0.40, {Ni} −0.25, {Sn} −0.14, {Pb} −0.13, {H2} 0, {Cu} +0.34, {Ag} +0.80 V.</p><ul><li>Most negative $E^\circ$ → strongest reducing agent.</li><li>Most positive $E^\circ$ → strongest oxidising agent.</li></ul>
F Cell potential :: E^\circ_{cell}=E^\circ_{cathode}-E^\circ_{anode}
F Oxidation potential :: E^\circ_{ox}=-E^\circ_{red}
F Spontaneous :: E^\circ_{cell}>0
M Spot the anode: left side of the cell notation, or the metal being oxidised.
M Use reduction potentials for both and subtract: cathode − anode.
M Never multiply $E^\circ$ by the number of electrons or moles.
T If you are not told which is the anode: the lower reduction potential is the anode. Then $E^\circ_{cell}$ comes out positive.
Q 260418E | Standard reduction potentials: Zn = −0.76 V, Ni = −0.23 V, Fe = −0.44 V. The reaction {X + Y^2+ -> X^2+ + Y} is spontaneous when
= X = Zn, Y = Ni
- X = Ni, Y = Fe || X = Ni, Y = Zn || X = Fe, Y = Zn
c @spont
f $E^\circ_{cell}=E^\circ_Y-E^\circ_X>0$
> X is oxidised (anode), so X must have the <b>lower</b> reduction potential.
> X = Zn, Y = Ni: $-0.23-(-0.76)=+0.53$ V. Positive, spontaneous.
> X = Ni, Y = Fe: $-0.44+0.23=-0.21$ V. X = Ni, Y = Zn: $-0.53$ V. X = Fe, Y = Zn: $-0.32$ V. All negative.
Q 260418E | Standard reduction potentials: A = +2.5 V, B = +3.0 V, C = −2.0 V, D = −1.5 V. Which pair gives the cell of maximum emf?
= B and C
- A and C || B and D || A and D
c @emf
f $E^\circ_{cell}=E^\circ_{cathode}-E^\circ_{anode}$
> For the largest difference take the highest and the lowest reduction potentials.
> Highest: B (+3.0) as cathode. Lowest: C (−2.0) as anode.
> $E^\circ_{cell}=3.0-(-2.0)=5.0$ V. (A–C 4.5, B–D 4.5, A–D 4.0)
Q 260417E | Standard reduction potentials: Al −1.66, Fe −0.44, Cu +0.34, Ag +0.79 V. Which reaction is non-spontaneous?
= {Cu + Fe^2+ -> Cu^2+ + Fe}
- {2Al + 3Cu^2+ -> 2Al^3+ + 3Cu} || {Fe + Cu^2+ -> Fe^2+ + Cu} || {Cu + 2Ag+ -> Cu^2+ + 2Ag}
c @spont
f $E^\circ_{cell}=E^\circ(\text{reduced})-E^\circ(\text{oxidised})$
> {Cu + Fe^2+}: Cu is oxidised, Fe²⁺ reduced: $-0.44-0.34=-0.78$ V. Negative → non-spontaneous.
> Al/Cu: $0.34+1.66=+2.00$ V. Fe/Cu: $+0.78$ V. Cu/Ag: $+0.45$ V. All spontaneous.
Q 250425E | Standard reduction potentials: Mg −2.37, Ag +0.79, Zn −0.76, Cu +0.34 V. Which reaction is spontaneous?
= {Zn + Cu^2+ -> Zn^2+ + Cu}
- {Cu + Zn^2+ -> Cu^2+ + Zn} || {2Ag + Cu^2+ -> 2Ag+ + Cu} || {Zn + Mg^2+ -> Zn^2+ + Mg}
c @spont
f $E^\circ_{cell}=E^\circ_{cathode}-E^\circ_{anode}$
> The metal on the left as an element is oxidised, so it must have the lower $E^\circ$.
> Zn (−0.76) and Cu²⁺ (+0.34): $0.34+0.76=+1.10$ V, spontaneous.
> The others give −1.10 V, −0.45 V and −1.61 V: non-spontaneous.
Q 260512M | If $E^\circ$({Ag+}/Ag) = 0.79 V, the standard potential for {2Ag -> 2Ag+ + 2e-} is
= −0.79 V
- +0.79 V || −1.58 V || +1.58 V
c @sign
> The given value is for reduction: {Ag+ + e- -> Ag}, +0.79 V.
> The question has the reverse (oxidation), so change the sign: −0.79 V.
> Multiplying the equation by 2 does not change the potential, because it is an intensive property.
! −1.58 V is the trap. Energy (ΔG) doubles, potential does not.
Q 250423M | If $E^\circ$({Cu^2+}/Cu) = 0.34 V, the standard potential for {2Cu -> 2Cu^2+ + 4e-} is
= −0.34 V
- −0.68 V || +0.68 V || +0.34 V
c @sign
> Reversing the reduction half-reaction changes the sign: −0.34 V.
> The factor 2 has no effect on potential.

# nernst | Nernst Equation, ΔG° & Equilibrium Constant
N <p>For $\ce{M^{n+} + n e- -> M}$ the reduction potential <b>falls</b> when {[M^n+]} falls. For a cell, increasing the cathode ion concentration raises the emf and increasing the anode ion concentration lowers it.</p><p>At equilibrium $E_{cell}=0$, which gives $\log K=nE^\circ/0.0592$.</p>
F Electrode :: E=E^\circ+\dfrac{0.0592}{n}\log[\text{M}^{n+}]
F Cell :: E_{cell}=E^\circ_{cell}-\dfrac{0.0592}{n}\log\dfrac{[\text{anode ion}]}{[\text{cathode ion}]}
F Equilibrium constant :: \log K=\dfrac{n\,E^\circ_{cell}}{0.0592}
F Gibbs energy :: \Delta G^\circ=-nFE^\circ_{cell}
M Find n, the electrons in the balanced equation.
M Write the log term: anode ion on top, cathode ion below, each raised to its coefficient.
M Take the log first ($\log0.1=-1$, $\log0.01=-2$, $\log2=0.301$), then multiply.
T If both ion concentrations are equal and have the same power, log 1 = 0 and $E=E^\circ$.
Q 250423E | For Cd | {Cd^2+}(1 M) || {Cu^2+}(1 M) | Cu, $E^\circ=0.74$ V. If both concentrations are made 10 times smaller, the emf is
= 0.74 V
- 0.70 V || 0.77 V || 0.68 V
c @nernst
f $E=E^\circ-\dfrac{0.0592}{2}\log\dfrac{[\text{Cd}^{2+}]}{[\text{Cu}^{2+}]}$
> New concentrations: both 0.1 M.
> Ratio $=\dfrac{0.1}{0.1}=1$ and $\log1=0$.
> So $E=E^\circ=0.74$ V. Only the ratio matters.
Q 250423M | For {Zn + Cu^2+(0.1 M) -> Zn^2+(0.1 M) + Cu}, $E^\circ_{cell}=1.1$ V. $E_{cell}$ at 298 K is
= 1.10 V
- 1.07 V || 1.13 V || 1.04 V
c @nernst
f $E=E^\circ-\dfrac{0.0592}{2}\log\dfrac{[\text{Zn}^{2+}]}{[\text{Cu}^{2+}]}$
> $\dfrac{0.1}{0.1}=1$, so the log term is zero.
> $E_{cell}=1.10$ V
Q 260519E | For Ni | {Ni^2+}(1 M) || {Cu^2+}(1 M) | Cu at 298 K, the ion concentration in the anode compartment is doubled. The emf
= decreases by 0.0089 V
- increases by 0.0089 V || decreases by 0.0178 V || does not change
c @nernst
f $E=E^\circ-\dfrac{0.0592}{2}\log\dfrac{[\text{Ni}^{2+}]}{[\text{Cu}^{2+}]}$
> Anode is Ni, so {[Ni^2+]} becomes 2 M.
> Change $=-\dfrac{0.0592}{2}\log2=-0.0296\times0.301$
> $=-0.0089$ V. The minus sign means emf decreases.
! 0.0178 comes from using n = 1.
Q 250426E | For Zn | {Zn^2+}(1 M) || {Ag+}(1 M) | Ag at 298 K, {[Ag+]} is reduced to 0.1 M. The emf
= decreases by 0.0592 V
- increases by 0.0592 V || decreases by 0.0296 V || decreases by 0.118 V
c @nernst
f $E=E^\circ-\dfrac{0.0592}{2}\log\dfrac{[\text{Zn}^{2+}]}{[\text{Ag}^+]^2}$
> Reaction: {Zn + 2Ag+ -> Zn^2+ + 2Ag}, n = 2. The coefficient 2 makes {[Ag+]} squared.
> $\dfrac{1}{(0.1)^2}=100$ and $\log100=2$.
> Change $=-\dfrac{0.0592}{2}\times2=-0.0592$ V.
! Forgetting the square gives 0.0296 V.
""")
L = r'\text{S cm}^2\,\text{mol}^{-1}'; k = r'\text{S cm}^{-1}'; V = r'\text{V}'; Mo = r'\text{M}'; F = 96500
def lam(codes, salt, c, kp):
    v = 1000 * kp / c; ks = n(kp)
    C.num('conductance', codes, f'The conductivity of a {c:g} M {salt} solution is ${ks}$ S cm⁻¹ at 298 K. Its molar conductivity is' if c >= .001 else '', v, L, [v / 1000, v * 10, kp * c * 1000], '@cond', r'$\Lambda=\dfrac{1000\,\kappa}{c}$', [rf'$1000\,\kappa=1000\times{ks}={n(1000 * kp)}$', rf'$\Lambda=\dfrac{{{n(1000 * kp)}}}{{{c:g}}}={n(v)}\ \text{{S cm}}^2\,\text{{mol}}^{{-1}}$'], 'Without the factor 1000 the answer is 1000 times too small.')
lam('260519E', '{AgNO3}', .5, 5.76e-3); lam('260514E', '{AgNO3}', .001, 1.3e-4); lam('260514M', 'acetic acid', .02, 8e-5); lam('260420M', 'KI', .02, 4.37e-4); lam('260413E', 'KCl', .2, .0248); lam('260411M', 'NaCl', .002, 2.5e-4)
def cc(codes, salt, lm, kp, v): C.num('conductance', codes, f'The molar conductivity of a {salt} solution is {lm} S cm² mol⁻¹ and its conductivity is {kp} S cm⁻¹. Its concentration is', v, Mo, [v / 1000, v * 10, v / 2], '@cond', r'$c=\dfrac{1000\,\kappa}{\Lambda}$', [rf'$c=\dfrac{{1000\times{kp}}}{{{lm}}}$', rf'$c=\dfrac{{{n(1000 * kp)}}}{{{lm}}}={n(v)}$ M'])
cc('260419E', '{BaCl2}', 240, .012, .05); cc('260415E', '{AgNO3}', 120, .0024, .02)
C.num('conductance', '260415M', 'A 0.04 M solution of a salt {AB2} has molar conductivity 200 S cm² mol⁻¹ at 300 K. Its conductivity is', .008, k, [8, .005, .08], '@cond', r'$\kappa=\dfrac{\Lambda\,c}{1000}$', [r'$\kappa=\dfrac{200\times0.04}{1000}$', r'$\kappa=8\times10^{-3}\ \text{S cm}^{-1}$'])
C.num('conductance', '260514E', 'Two solutions of an electrolyte have concentrations in the ratio 0.4 and conductivities in the ratio 0.2. The ratio of their molar conductivities is', .5, '', [2, .08, .6], '@cond', r'$\dfrac{\Lambda_1}{\Lambda_2}=\dfrac{\kappa_1}{\kappa_2}\times\dfrac{c_2}{c_1}$', [r'$\Lambda=1000\kappa/c$, so 1000 cancels in the ratio.', r'$\dfrac{\Lambda_1}{\Lambda_2}=\dfrac{0.2}{0.4}=0.5$'])
for codes, sol, R, kp in [('260515E', '0.01 M KCl', 600, .0014), ('260417M', '0.02 M KCl', 120, .0123), ('250427E', '0.01 M {AgNO3}', 1440, .001262)]:
    C.num('conductance', codes, f'A conductivity cell filled with {sol} has resistance {R} Ω. If the conductivity of the solution is {kp} S cm⁻¹ at 298 K, the cell constant is', R * kp, r'\text{cm}^{-1}', [kp / R, R * kp / 10, R * kp * 2], '@cell', r'$\text{cell constant}=\kappa\times R$', ['The concentration is not needed here.', rf'$\text{{Cell constant}}={kp}\times{R}={n(R * kp)}\ \text{{cm}}^{{-1}}$'], 'Multiply, do not divide.')
C.num('conductance', '260419M', '0.02 M {AgNO3} in a cell of constant 1.2 cm⁻¹ has resistance 95.0 Ω. Its conductivity is', 1.2 / 95, k, [114, 1.2 / 9.5, 79.2], '@cell', r'$\kappa=\dfrac{\text{cell constant}}{R}$', [r'$\kappa=\dfrac{1.2}{95.0}=0.0126\ \text{S cm}^{-1}$'])
for codes, salt, acid, a, h, na in [('260520M', '{C2H5COONa}', '{C2H5COOH}', 91, 426.16, 126.45), ('260514M', '{CH3COONa}', '{CH3COOH}', 91.0, 426.16, 126.4)]:
    v = a + h - na; C.num('kohlrausch', codes, f'Λ₀ of {salt}, HCl and NaCl are {a}, {h} and {na} S cm² mol⁻¹. Λ₀ of {acid} is', v, L, [h + na - a, a + h + na, h - a], '@kohl', r'$\Lambda_0(\text{acid})=\Lambda_0(\text{salt})+\Lambda_0(\text{HCl})-\Lambda_0(\text{NaCl})$', [f'{salt} supplies the anion and HCl supplies {{H+}}.', '{Na+} and {Cl-} are extra, so subtract NaCl.', rf'$\Lambda_0={a}+{h}-{na}={n(v, 5)}\ \text{{S cm}}^2\,\text{{mol}}^{{-1}}$'], sig=5)
C.num('kohlrausch', '260519M', 'The molar conductivity of 0.01 M acetic acid is 16 S cm² mol⁻¹ and Λ₀ is 390 S cm² mol⁻¹. Its percentage dissociation is', 1600 / 390, r'\%', [24.4, .041, 16], '@alpha', r'$\alpha=\dfrac{\Lambda}{\Lambda_0}$', [r'$\alpha=\dfrac{16}{390}=0.0410$', r'Percentage $=0.0410\times100=4.10\%$'])
C.num('kohlrausch', '250505E', 'Λ₀ of {NH4Cl}, NaCl and NaOH are 130, 109 and 213 S cm² mol⁻¹. The molar conductivity of 0.01 M {NH4OH} is 9.0 S cm² mol⁻¹. Its percentage dissociation is', 900 / 234, r'\%', [6.92, 26, 4.23], '@alpha', r'$\alpha=\dfrac{\Lambda}{\Lambda_0}$', [r'$\Lambda_0(\text{NH}_4\text{OH})=\Lambda_0(\text{NH}_4\text{Cl})+\Lambda_0(\text{NaOH})-\Lambda_0(\text{NaCl})$', r'$=130+213-109=234$', r'$\alpha=\dfrac{9.0}{234}=0.0385$, that is 3.85%'])
C.num('kohlrausch', '260420E', r'$\lambda^0$ of {CH3COO-} and {H+} are 50 and 350 S cm² mol⁻¹. If Λ of $5\times10^{-2}$ M {CH3COOH} is 20 S cm² mol⁻¹, its {[H+]} is', 2.5e-3, Mo, [.05, 5e-3, 2.5e-2], '@alpha', r'$[\text{H}^+]=\alpha c,\quad\alpha=\dfrac{\Lambda}{\Lambda_0}$', [r'$\Lambda_0=50+350=400$', r'$\alpha=\dfrac{20}{400}=0.05$', r'$[\text{H}^+]=0.05\times5\times10^{-2}=2.5\times10^{-3}$ M'])
C.num('kohlrausch', '260415M', 'A 0.01 M monobasic acid has Λ = 15 and Λ₀ = 375 S cm² mol⁻¹. Its {[H+]} is', 4e-4, Mo, [.04, .01, 4e-3], '@alpha', r'$[\text{H}^+]=\alpha c$', [r'$\alpha=\dfrac{15}{375}=0.04$', r'$[\text{H}^+]=0.04\times0.01=4\times10^{-4}$ M'], '0.04 is α, not {[H+]}.')
C.num('kohlrausch', '250425E', r'$\lambda^0$ of {Al^3+} and {SO4^2-} are 189 and 50.1 S cm² mol⁻¹. Λ₀ of aluminium sulphate is', 528.3, L, [239.1, 667.2, 478.2], '@kohl', r'$\Lambda_0=2\lambda^0(\text{Al}^{3+})+3\lambda^0(\text{SO}_4^{2-})$', ['Formula: {Al2(SO4)3}, so 2 {Al^3+} and 3 {SO4^2-}.', r'$\Lambda_0=2(189)+3(50.1)=378+150.3=528.3$'], 'Multiply each ion by its number in the formula.', sig=4)
# faraday
C.num('electrolysis', '260519M', 'A battery gives a current of 3.00 A for 10.0 h. The number of moles of electrons passed is', 108000 / F, r'\text{mol}', [.0187, 2.24, .311], '@far', r'$n_e=\dfrac{It}{96500}$', [r'$t=10.0\times3600=36000$ s', r'$Q=3.00\times36000=108000$ C', r'$n_e=\dfrac{108000}{96500}=1.12$ mol'], 'Hours must be changed to seconds.')
C.num('electrolysis', '260419M', '2 A of current is passed for 10 minutes. The number of moles of electrons passed is', 1200 / F, r'\text{mol}', [2.07e-4, 6.22e-3, .124], '@far', r'$n_e=\dfrac{It}{96500}$', [r'$t=10\times60=600$ s', r'$Q=2\times600=1200$ C', r'$n_e=\dfrac{1200}{96500}=0.0124$ mol'])
C.num('electrolysis', '260515M', '10 A of current is passed through {CoCl2} solution for 109 minutes. The mass of cobalt deposited is (Co = 59 g mol⁻¹)', 65400 / F / 2 * 59, r'\text{g}', [40, .333, 10], '@far', r'$W=\dfrac{It}{96500}\times\dfrac{M}{n}$', [r'$Q=10\times109\times60=65400$ C', r'$n_e=\dfrac{65400}{96500}=0.678$ mol', r'{Co^2+ + 2e- -> Co}: moles of Co $=\dfrac{0.678}{2}=0.339$', r'Mass $=0.339\times59=20.0$ g'], 'Not dividing by 2 gives 40 g.')
C.num('electrolysis', '260513E', '6 g of copper is to be deposited by a current of 3 A. The time needed is (Cu = 63.5 g mol⁻¹)', 6 / 63.5 * 2 * F / 180, r'\text{min}', [50.7, 6079, 203], '@far', r'$t=\dfrac{W\,n\,F}{M\,I}$', [r'Moles of Cu $=\dfrac{6}{63.5}=0.0945$', r'$n_e=2\times0.0945=0.189$ mol', r'$Q=0.189\times96500=18236$ C', r'$t=\dfrac{18236}{3}=6079$ s $=101$ min'], '6079 is in seconds. The question asks for minutes.')
C.add('electrolysis', '260512E', '4 A of current for 45 min deposits 2.977 g of a metal (M = 106.4 g mol⁻¹). The charge on the metal ion is', '+4', ['+2', '+3', '+1'], '@far', r'$n=\dfrac{\text{moles of electrons}}{\text{moles of metal}}$', [r'$Q=4\times45\times60=10800$ C', r'$n_e=\dfrac{10800}{96500}=0.1119$ mol', r'Moles of metal $=\dfrac{2.977}{106.4}=0.02798$', r'$n=\dfrac{0.1119}{0.02798}=4.0$, so the ion is {M^4+}.'])
C.num('electrolysis', '260512E', 'The same charge is passed through {CuSO4} and {AgNO3} solutions. 0.29 g Cu (M = 63.2) and 0.99 g Ag are deposited. The molar mass of silver from these data is', .99 / .29 * 63.2 / 2, r'\text{g mol}^{-1}', [215.8, 54, 63.2], '@far2', r'$\dfrac{W_{Ag}}{W_{Cu}}=\dfrac{M_{Ag}/1}{M_{Cu}/2}$', [r'{Cu^2+} needs 2 electrons, {Ag+} needs 1.', r'$M_{Ag}=\dfrac{0.99}{0.29}\times\dfrac{63.2}{2}$', r'$M_{Ag}=3.414\times31.6=107.9\ \text{g mol}^{-1}$'], sig=4)
C.num('electrolysis', '260420M', 'The quantity of electricity needed to produce 8 g of Mg from molten {MgCl2} is (Mg = 24 g mol⁻¹)', 2 / 3 * F, r'\text{C}', [F / 3, 193000, F], '@far', r'$Q=n_e\times96500$', [r'Moles of Mg $=\dfrac{8}{24}=0.3333$', r'{Mg^2+ + 2e- -> Mg}: $n_e=2\times0.3333=0.6667$ mol', r'$Q=0.6667\times96500=64333\ \text{C}\approx6.43\times10^4$ C'])
C.num('electrolysis', '260416E', 'The charge that liberates 5600 mL of {O2} at STP deposits what mass of silver? (Ag = 108 g mol⁻¹)', 108, r'\text{g}', [27, 54, 216], '@far2', r'$n_e=4\times n(\text{O}_2)$', [r'Moles of {O2} $=\dfrac{5600}{22400}=0.25$', '{2H2O -> O2 + 4H+ + 4e-}: 1 mole {O2} needs 4 moles of electrons.', r'$n_e=4\times0.25=1$ mol', r'{Ag+ + e- -> Ag}: 1 mole of Ag = 108 g'], '{O2} needs 4 electrons, not 2.')
C.num('electrolysis', '250427E', 'The charge needed to liberate 0.224 dm³ of {Cl2} at STP from fused NaCl is', 1930, r'\text{C}', [965, 3860, 193], '@far', r'$Q=n_e\times96500$', [r'Moles of {Cl2} $=\dfrac{0.224}{22.4}=0.01$', '{2Cl- -> Cl2 + 2e-}: $n_e=0.02$ mol', r'$Q=0.02\times96500=1930$ C'])
C.add('electrolysis', '250425E', 'The charge needed to convert 2 moles of {KMnO4} to {MnSO4} is', '10 F', ['5 F', '2 F', '7 F'], '@far', None, ['Oxidation state of Mn: +7 in {KMnO4}, +2 in {MnSO4}.', 'Change per Mn = 7 − 2 = 5 electrons, so 1 mole needs 5 F.', '2 moles need $2\\times5=10$ F.'])
C.add('electrolysis', '260411E', 'Match the conversion with the charge needed: (i) 1 mol {H2O -> O2}, (ii) 1 mol {MnO4- -> Mn^2+}, (iii) 1.5 mol Ca from molten {CaCl2}, (iv) 1 mol {FeO -> Fe2O3}', '2F, 5F, 3F, 1F', ['4F, 5F, 3F, 2F', '2F, 3F, 5F, 1F', '1F, 5F, 2F, 3F'], '@far', None, ['(i) O goes from −2 to 0: 2 electrons for one O atom → 2F.', '(ii) Mn goes from +7 to +2 → 5F.', r'(iii) {Ca^2+ + 2e- -> Ca}: $1.5\times2=3$F.', '(iv) Fe goes from +2 to +3: 1 electron per Fe → 1F.'], '1 mol of water contains only one O atom, so it needs 2F, not 4F.')
# emf
def emf(codes, q, find, a, c, v, others):
    f = r'$E^\circ_{cell}=E^\circ_{cathode}-E^\circ_{anode}$'; w = lambda x: f'{x:+.3f}'.rstrip('0') if abs(x * 100 - round(x * 100)) > 1e-6 else f'{x:+.2f}'
    if find == 'cell': s = [f'Anode (oxidation): {a[0]}, $E^\\circ={w(a[1])}$ V', f'Cathode (reduction): {c[0]}, $E^\\circ={w(c[1])}$ V', rf'$E^\circ_{{cell}}={w(c[1])}-({w(a[1])})={w(v)}$ V']
    elif find == 'an': s = [f'{a[0]} is on the left, so it is the anode.', r'$E^\circ_{anode}=E^\circ_{cathode}-E^\circ_{cell}$', rf'$={w(c[1])}-({w(a[1])})={w(v)}$ V']
    else: s = [f'{c[0]} is on the right, so it is the cathode.', r'$E^\circ_{cathode}=E^\circ_{cell}+E^\circ_{anode}$', rf'$={w(c[1])}+({w(a[1])})={w(v)}$ V']
    opts = [w(x) + ' V' for x in others]; C.add('potential', codes, q, w(v) + ' V', opts, '@emf', f, s, 'Use the values with their signs. Minus a negative number becomes plus.')
emf('260520M', 'The standard emf of the cell made of Zn | {Zn^2+} (−0.76 V) and {Cu^2+} | Cu (0.34 V) is', 'cell', ('Zn', -.76), ('Cu', .34), 1.10, [-1.10, .42, -.42])
emf('260514M', r'$E^\circ$({Zn^2+}/Zn) = −0.763 V. The standard potential of {Zn + 2H+(1 M) -> Zn^2+(1 M) + H2(1 atm)} is', 'cell', ('Zn', -.763), ('hydrogen electrode', 0.0), .763, [-.763, 1.526, .3815])
emf('260512M', r'For Pb | {Pb^2+} || {Ag+} | Ag at 298 K, $E^\circ$(Pb) = −0.126 V and $E^\circ$(Ag) = +0.799 V. $E^\circ_{cell}$ is', 'cell', ('Pb', -.126), ('Ag', .799), .925, [.673, -.925, 1.724])
emf('250422E', r'Reduction potentials of Fe and Sn electrodes are −0.44 V and −0.14 V. The standard emf of the cell made from them is', 'cell', ('Fe (lower potential)', -.44), ('Sn', -.14), .30, [-.30, .58, -.58])
emf('250422M', r'$E^\circ$ of Ni and Al are −0.25 V and −1.66 V. The standard emf for {2Al + 3Ni^2+ -> 2Al^3+ + 3Ni} is', 'cell', ('Al', -1.66), ('Ni', -.25), 1.41, [-1.41, 1.91, 2.57])
emf('260513M', r'For Ni | {Ni^2+} || {Cu^2+} | Cu, $E^\circ_{cell}=0.59$ V and $E^\circ$(Cu) = 0.34 V. $E^\circ$ of nickel is', 'an', ('Ni', .59), ('Cu', .34), -.25, [.25, .93, -.93])
emf('260415E', r'For Al | {Al^3+}(1 M) || {Pb^2+}(1 M) | Pb, $E^\circ_{cell}=1.5$ V and $E^\circ$(Pb) = −0.14 V. $E^\circ$ of aluminium is', 'an', ('Al', 1.5), ('Pb', -.14), -1.64, [1.64, 1.36, -1.36])
emf('260417M', r'For Cu | {Cu^2+}(1 M) || {Ag+}(1 M) | Ag, emf = 0.463 V and $E^\circ$(Cu) = 0.337 V. $E^\circ$ of silver is', 'cat', ('Cu', .337), ('Ag', .463), .800, [.126, -.126, -.800])
# nernst electrode
def el(codes, m, z, E0, conc, ox=False):
    lg = round(log10(conc)); r = E0 + .0592 / z * lg; v = -r if ox else r
    ion = '{%s^%s}' % (m, (f'{z}+' if z > 1 else '+')); w = lambda x: f'{x:+.4f} V'
    q = (f'$E^\\circ$({ion}/{m}) = {E0:+.2f} V. The potential for the oxidation {{{m} -> {m}^{z if z > 1 else ""}+}}({conc:g} M) + {z if z > 1 else ""}e⁻ at 298 K is' if ox else f'$E^\\circ$({ion}/{m}) = {E0:+.3g} V. The electrode potential when [{m}{"²³"[z - 2] if z > 1 else ""}⁺] = {conc:g} M at 298 K is')
    s = [rf'Reduction: {ion} + {z}e⁻ → {m}, so $n={z}$', rf'$\log{conc:g}={lg}$', rf'$E_{{red}}={E0:+.3f}+\dfrac{{0.0592}}{{{z}}}\times({lg})={r:+.4f}$ V']
    if ox: s.append(f'The question asks for <b>oxidation</b>, so change the sign: ${v:+.4f}$ V')
    shift = .0592 / z * lg; al = [w(E0 - shift) if not ox else w(-(E0 - shift)), w(-v), w(E0) if not ox else w(-E0)]
    C.add('nernst', codes, q, w(v), al, '@nernst', r'$E_{red}=E^\circ+\dfrac{0.0592}{n}\log[\text{M}^{n+}]$', s, 'Dilution always <b>lowers</b> a reduction potential. Use this to check your sign.')
el('260513E', 'Mg', 2, -2.36, .01); el('260420E', 'Sn', 2, -.136, .01); el('260411E', 'Cu', 2, .34, .1)
el('250426M', 'Cu', 2, .34, .1, True); el('250425M', 'Zn', 2, -.76, .01, True); el('250422E', 'Al', 3, -1.66, .1, True); el('250422M', 'Mg', 2, -2.37, .01, True); el('250421E', 'Ag', 1, .80, .01, True)
C.add('nernst', '250426E', 'The reduction potential of a hydrogen electrode at 1 atm dipped in HCl of pH 1 at 298 K is', '−0.0592 V', ['+0.0592 V', '0 V', '−0.118 V'], '@nernst', r'$E=-0.0592\times\text{pH}$', [r'{H+ + e- -> 1/2 H2}, $E^\circ=0$', r'$E=0+0.0592\log[\text{H}^+]=-0.0592\,\text{pH}$', r'$E=-0.0592\times1=-0.0592$ V'])
C.num('nernst', '260418M', r'For {X + Y^2+ -> X^2+ + Y}, $E^\circ_{cell}=0.0296$ V at 298 K. The equilibrium constant is', 10, '', [1, 100, 2], '@gibbs', r'$\log K=\dfrac{nE^\circ}{0.0592}$', ['2 electrons are transferred: $n=2$', r'$\log K=\dfrac{2\times0.0296}{0.0592}=1$', r'$K=10^1=10$'])
C.add('nernst', '250426M', r'The equilibrium constant of a one-electron cell reaction is $10^4$ at 298 K. Its standard emf is', '0.2368 V', ['0.0592 V', '0.1184 V', '0.4736 V'], '@gibbs', r'$E^\circ=\dfrac{0.0592}{n}\log K$', [r'$\log10^4=4$, $n=1$', r'$E^\circ=0.0592\times4=0.2368$ V'])
C.num('nernst', '250425M', r'For {Zn + Ni^2+ -> Zn^2+ + Ni}, $E^\circ_{cell}=0.5$ V. The standard Gibbs energy change is', -96.5, r'\text{kJ}', [96.5, -48.25, -193], '@gibbs', r'$\Delta G^\circ=-nFE^\circ_{cell}$', ['$n=2$', r'$\Delta G^\circ=-2\times96500\times0.5=-96500$ J', r'$\Delta G^\circ=-96.5$ kJ. A positive emf gives a negative ΔG°: spontaneous.'])
# ── more dated PYQs and practice sets ──
for a in [('240515E', '{AgNO3}', .02, .00216), ('240511M', 'KCl', .02, .0025), ('240504M', 'NaI', .005, 6.07e-4), ('230513E', 'NaI', .005, 6.065e-4), ('P', 'KCl', .01, .00141), ('P', 'NaCl', .05, 5.5e-3), ('P', '{MgCl2}', .1, .0194), ('P', 'HCl', .001, 4.2e-4), ('P', 'KBr', .25, .0305)]: lam(*a)
cc('240511E', 'electrolyte', 101, .0101, .1); cc('P', 'KCl', 130, .013, .1); cc('P', 'NaCl', 110, .0022, .02); cc('P', '{K2SO4}', 250, .0025, .01)
for cd, sol, c, L_ in [('240503M', 'KCl', .02, 410), ('P', 'NaCl', .1, 107), ('P', '{CH3COOH}', .1, 5.2), ('P', '{BaCl2}', .05, 230)]:
    v = L_ * c / 1000; C.num('conductance', cd, f'The molar conductivity of {c} M {sol} is {L_} S cm² mol⁻¹. Its conductivity is', v, k, [v * 1000, v * 10, L_ / c / 1000], '@cond', r'$\kappa=\dfrac{\Lambda c}{1000}$', [rf'$\kappa=\dfrac{{{L_}\times{c}}}{{1000}}={n(v)}\ \text{{S cm}}^{{-1}}$'])
for cd, sol, R, kp in [('240516E', '0.1 M KCl', 60, .014), ('240511M', '0.1 M KCl', 100, 1.7e-4), ('240510M', '0.05 M KCl', 600, .0012), ('240503E', '0.05 M KCl', 600, .0015), ('240502E', '0.1 M KCl', 120, 1.64e-4), ('240509E', '0.1 M KCl', 115, 1.9e-6), ('P', '0.01 M KCl', 500, .00141), ('P', '0.1 M KCl', 85, .0129), ('P', '0.02 M KCl', 250, .00277)]:
    v = R * kp; C.num('conductance', cd, f'A cell containing {sol} has a resistance of {R} Ω. If the conductivity of the solution is ${n(kp)}$ S cm⁻¹, the cell constant is', v, r'\text{cm}^{-1}', [kp / R, v * 10, v / 2], '@cell', r'$\text{cell constant}=\kappa R$', [rf'$\text{{Cell constant}}={n(kp)}\times{R}={n(v)}\ \text{{cm}}^{{-1}}$'], 'Multiply κ by R. The concentration is extra data.')
for cd, sol, cc_, R in [('240516M', '0.05 M NaOH', .315, 31.5), ('240511E', '{AgNO3}', .9, 6530), ('240510M', '0.05 M KCl', 1.32, 528), ('240504E', '0.02 M {AgNO3}', 1.1, 94.5), ('240502M', 'NaCl', .33, 30), ('230514E', '0.001 M {AgNO3}', .653, 6530), ('230512E', r'$5\times10^{-4}$ M NaCl', .84, 14000), ('P', '0.1 M NaCl', 1.25, 117), ('P', '0.01 M KCl', .5, 354)]:
    v = cc_ / R; C.num('conductance', cd, f'{sol} solution in a cell of constant {cc_} cm⁻¹ has a resistance of {R} Ω. Its conductivity is', v, k, [cc_ * R, v * 10, R / cc_], '@cell', r'$\kappa=\dfrac{\text{cell constant}}{R}$', [rf'$\kappa=\dfrac{{{cc_}}}{{{R}}}={n(v)}\ \text{{S cm}}^{{-1}}$'], 'Divide the cell constant by the resistance.')
C.num('conductance', '240503E', 'The electrodes of a conductivity cell are 0.92 cm apart and have an area of 1.2 cm². The cell constant is', .92 / 1.2, r'\text{cm}^{-1}', [1.2 / .92, 1.104, 2.12], 'Cell constant is distance between the electrodes ÷ their area.', r'$\text{cell constant}=\dfrac la$', [r'$\dfrac{0.92}{1.2}=0.767\ \text{cm}^{-1}$'])
def al5(cd, c, L_, L0, h=False):
    a = L_ / L0; v = a * c if h else a; C.num('kohlrausch', cd, f'A {c} M weak electrolyte has Λ = {L_} and Λ₀ = {L0} S cm² mol⁻¹. Its {"{[H+]} (monobasic acid)" if h else "degree of dissociation"} is', v, M_ if h else '', [a * 100 if not h else a, L0 / L_, v / 10, v * 2], '@alpha', r'$\alpha=\dfrac{\Lambda}{\Lambda_0}$', [rf'$\alpha=\dfrac{{{L_}}}{{{L0}}}={n(a)}$'] + ([rf'$[\text{{H}}^+]=\alpha c={n(a)}\times{c}={n(v)}$ M'] if h else [f'That is {n(a * 100)}% dissociation.']))
M_ = Mo
for a in [('240515E', .05, 3.3, 132), ('240510E', .01, 16.5, 390.7), ('240509M', .02, 7.92, 232.7), ('P', .1, 5.2, 390), ('P', .02, 11.7, 234), ('P', .01, 20, 400, True), ('P', .05, 9.8, 392, True), ('P', .001, 48.15, 390.5)]: al5(*a)
def ko(cd, w, a, b, c, why):
    v = a[1] + b[1] - c[1]; C.num('kohlrausch', cd, f'Λ₀ of {a[0]}, {b[0]} and {c[0]} are {a[1]}, {b[1]} and {c[1]} S cm² mol⁻¹. Λ₀ of {w} is', v, L, [a[1] + b[1] + c[1], a[1] + c[1] - b[1], b[1] - a[1] if b[1] != a[1] else v / 2], '@kohl', rf'$\Lambda_0={a[1]}+{b[1]}-{c[1]}$', [why, f'So Λ₀({w}) = Λ₀({a[0]}) + Λ₀({b[0]}) − Λ₀({c[0]})', rf'$={a[1]}+{b[1]}-{c[1]}={n(v, 5)}\ \text{{S cm}}^2\,\text{{mol}}^{{-1}}$'], sig=5)
ko('240503E', 'NaBr', ('NaCl', 126), ('KBr', 152), ('KCl', 150), 'NaCl gives {Na+}, KBr gives {Br-}. The extra {K+} and {Cl-} are removed as KCl.')
ko('P', 'HCOOH', ('HCOONa', 104.7), ('HCl', 426.2), ('NaCl', 126.5), 'HCOONa gives {HCOO-}, HCl gives {H+}. {Na+} and {Cl-} are removed as NaCl.')
ko('P', '{NH4OH}', ('{NH4Cl}', 149.7), ('NaOH', 248.1), ('NaCl', 126.5), '{NH4Cl} gives {NH4+}, NaOH gives {OH-}. {Na+} and {Cl-} are removed as NaCl.')
ko('P', 'HF', ('NaF', 105.5), ('HCl', 426.2), ('NaCl', 126.5), 'NaF gives {F-}, HCl gives {H+}. {Na+} and {Cl-} are removed as NaCl.')
ko('P', '{KNO3}', ('KCl', 149.9), ('{NaNO3}', 121.6), ('NaCl', 126.5), 'KCl gives {K+}, {NaNO3} gives {NO3-}. {Na+} and {Cl-} are removed as NaCl.')
C.num('kohlrausch', '230514M', 'Λ₀ of {Ba(OH)2}, {BaCl2} and {NH4Cl} are 520, 280 and 129 S cm² mol⁻¹. Λ₀ of {NH4OH} is', 249, L, [369, 929, 489], '@kohl', r'$\Lambda_0=\Lambda_0(\text{NH}_4\text{Cl})+\dfrac{\Lambda_0(\text{Ba(OH)}_2)-\Lambda_0(\text{BaCl}_2)}{2}$', ['{Ba(OH)2} − {BaCl2} leaves 2 {OH-} − 2 {Cl-}, so divide by 2.', r'$\dfrac{520-280}{2}=120$', r'$\Lambda_0=129+120=249$'], 'Forgetting to divide by 2 gives 369.')
for cd, nm, a, b, la, lb in [('P', '{CaCl2}', 1, 2, 119, 76.3), ('P', '{K2SO4}', 2, 1, 73.5, 160), ('P', '{MgCl2}', 1, 2, 106, 76.3), ('P', '{Na2SO4}', 2, 1, 50.1, 160)]:
    v = a * la + b * lb; C.num('kohlrausch', cd, f'The molar ionic conductivities at infinite dilution of the cation and anion of {nm} are {la} and {lb} S cm² mol⁻¹. Λ₀ of {nm} is', v, L, [la + lb, b * la + a * lb, v / 2], '@kohl', r'$\Lambda_0=n_+\lambda^0_++n_-\lambda^0_-$', [f'{nm} gives {a} cation(s) and {b} anion(s).', rf'$\Lambda_0={a}\times{la}+{b}\times{lb}={n(v, 5)}$'], 'Multiply by the number of each ion.', 5)
WE = {'weak': {'{CH3COOH}': 'weak acid, curve cannot be extended to c = 0', '{NH4OH}': 'weak base, curve cannot be extended to c = 0', 'HCOOH': 'weak acid, curve cannot be extended to c = 0'}, 'strong': {'NaCl': 'strong electrolyte, straight line graph', 'KCl': 'strong electrolyte, straight line graph', 'HCl': 'strong electrolyte, straight line graph', '{KNO3}': 'strong electrolyte, straight line graph'}}
C.pick('kohlrausch', 'For which electrolyte can Λ₀ NOT be found by the graphical method?', WE, 'weak', '@kohl', codes='240509M', extra=2)
# Faraday
def dep(cd, I, t, u, met, M_, z):
    sec = t * {'min': 60, 'h': 3600, 's': 1}[u]; Q = I * sec; v = Q / F * M_ / z
    C.num('electrolysis', cd, f'A current of {I} A is passed for {t} {u} through a solution or melt containing {met} ions. The mass of metal deposited is (M = {M_} g mol⁻¹)', v, r'\text{g}', [v * z if z > 1 else v * 2, v / z if z > 1 else v / 2, v * 60 if v < 1 else v / 60], '@far', r'$W=\dfrac{It}{96500}\times\dfrac Mn$', [rf'$Q=It={I}\times{n(sec, 6)}={n(Q, 6)}$ C', rf'Moles of electrons $=\dfrac{{{n(Q, 6)}}}{{96500}}={n(Q / F)}$', f'{met} needs {z} electron(s): moles of metal $={n(Q / F / z)}$', rf'Mass $={n(Q / F / z)}\times{M_}={n(v)}$ g'], 'Time in seconds, and divide by the charge on the ion.')
for a in [('240515M', .8, 60, 'min', '{Ca^2+}', 40, 2), ('P', 5, 30, 'min', '{Cu^2+}', 63.5, 2), ('P', 2, 1, 'h', '{Ag+}', 108, 1), ('P', 10, 40, 'min', '{Al^3+}', 27, 3), ('P', 1.5, 2, 'h', '{Ni^2+}', 58.7, 2), ('P', 9.65, 1000, 's', '{Zn^2+}', 65.4, 2)]: dep(*a)
def tm(cd, W, met, M_, z, I):
    Q = W / M_ * z * F; v = Q / I; C.num('electrolysis', cd, f'The time needed to deposit {W} g of {met} by a current of {I} A is ({met} = {M_} g mol⁻¹, ion charge +{z})', v, s5, [v / z if z > 1 else v * 2, v / 60, v * 2], '@far', r'$t=\dfrac{W\,n\,F}{M\,I}$', [rf'Moles $=\dfrac{{{W}}}{{{M_}}}={n(W / M_)}$', rf'$Q={n(W / M_)}\times{z}\times96500={n(Q, 5)}$ C', rf'$t=\dfrac{{{n(Q, 5)}}}{{{I}}}={n(v, 4)}$ s'], sig=4)
s5 = r'\text{s}'
tm('230513M', 6.35, 'Cu', 63.5, 2, 5); tm('P', 10.8, 'Ag', 108, 1, 2); tm('P', 2.7, 'Al', 27, 3, 10); tm('P', 5.87, 'Ni', 58.7, 2, 4)
def chg(cd, W, met, M_, z):
    v = W / M_ * z * F; C.num('electrolysis', cd, f'The charge needed to produce {W} g of {met} (M = {M_}) from {{{met}^{z if z > 1 else ""}+}} ions is', v, r'\text{C}', [v / z if z > 1 else v * 2, v * 2, v / 4], '@far', r'$Q=n_e\times96500$', [rf'Moles of {met} $=\dfrac{{{W}}}{{{M_}}}={n(W / M_)}$', rf'Moles of electrons $={z}\times{n(W / M_)}={n(z * W / M_)}$', rf'$Q={n(z * W / M_)}\times96500={n(v, 5)}$ C'], sig=5)
chg('240509E', 4.8, 'Mg', 24, 2); chg('P', 5.4, 'Al', 27, 3); chg('P', 21.6, 'Ag', 108, 1); chg('P', 12.7, 'Cu', 63.5, 2)
def fd(cd, q, m, z, s, coul=False):
    v = m * z * (F if coul else 1); C.num('electrolysis', cd, q, v, r'\text{C}' if coul else r'\text{F}', [v / z if z > 1 else v * 2, v * 2, v / 2 if z != 2 else v * 3], '@far', r'$\text{charge}=\text{moles}\times n\ (\times96500\ \text{C})$', [s, rf'Moles of electrons $={m}\times{z}={n(m * z)}$'] + ([rf'$Q={n(m * z)}\times96500={n(v, 5)}$ C'] if coul else [f'Charge = {n(v)} F']), sig=5)
fd('240516E', 'The number of faradays needed to produce 0.18 g of Al from molten {AlCl3} is (Al = 27)', round(.18 / 27, 5), 3, r'{Al^3+ + 3e- -> Al}; moles of Al $=\dfrac{0.18}{27}=0.00667$')
fd('250419E', 'The number of faradays needed to form 1 mol of {H2} from {H+} ions is', 1, 2, '{2H+ + 2e- -> H2}: 2 electrons per molecule.')
fd('240504M', 'The charge in coulombs needed to reduce 0.08 mol of {MnO4-} to {Mn^2+} is', .08, 5, 'Mn changes from +7 to +2: 5 electrons.', True)
fd('240503M', 'The charge in coulombs needed to reduce 1.1 mol of {Cr2O7^2-} to {Cr^3+} in acid is', 1.1, 6, 'Each Cr changes from +6 to +3. Two Cr atoms take $2\\times3=6$ electrons.', True)
fd('240502E', 'The charge in coulombs needed to liberate 0.1 mol of {Cl2} from molten NaCl is', .1, 2, '{2Cl- -> Cl2 + 2e-}: 2 electrons per molecule.', True)
fd('P', 'The number of faradays needed to reduce 2 mol of {Cu^2+} to Cu is', 2, 2, '{Cu^2+ + 2e- -> Cu}'); fd('P', 'The number of faradays needed to liberate 0.5 mol of {O2} from water is', .5, 4, '{2H2O -> O2 + 4H+ + 4e-}: 4 electrons per molecule.')
v = .5 * 2 * F / 100; C.num('electrolysis', '250419M', 'A current of 100 A is passed through aqueous NaCl. The time needed to release 0.5 mol of {Cl2} at the anode is', v, s5, [v / 2, v * 2, 96500], '@far', r'$t=\dfrac{n_eF}{I}$', ['{2Cl- -> Cl2 + 2e-}: $n_e=0.5\\times2=1$ mol', r'$t=\dfrac{1\times96500}{100}=965$ s'])
C.num('electrolysis', '240509M', 'The volume of {Cl2} at STP liberated from fused NaCl by 1 A in 965 s is', .112, r'\text{dm}^3', [.224, .056, 1.12], '@far', r'$V=\dfrac{It}{2F}\times22.4$', ['$Q=965$ C, moles of electrons $=0.01$', 'Moles of {Cl2} $=0.005$', r'$V=0.005\times22.4=0.112\ \text{dm}^3$'])
EP = {'Fused NaCl, cathode': ('Na', '{Na+} is the only cation. > {Na+ + e- -> Na}'), 'Fused NaCl, anode': ('{Cl2}', '{Cl-} is the only anion. > {2Cl- -> Cl2 + 2e-}'), 'Aqueous NaCl, cathode': ('{H2}', 'Water is reduced more easily than {Na+}. > {2H2O + 2e- -> H2 + 2OH-}'), 'Dilute {H2SO4} with Pt, anode': ('{O2}', 'Water is oxidised more easily than {SO4^2-}. > {2H2O -> O2 + 4H+ + 4e-}'), 'Aqueous {CuSO4}, cathode': ('Cu', '{Cu^2+} is reduced more easily than water. > {Cu^2+ + 2e- -> Cu}')}
C.ask('electrolysis', 'Electrolysis: @. The product formed is', EP, 'At each electrode the ion or molecule that needs the least energy reacts: easiest reduction at the cathode, easiest oxidation at the anode.', codes={'Fused NaCl, cathode': '240511M', 'Aqueous NaCl, cathode': '240510E'})
# potentials
EV = {'Mg': -2.37, 'Al': -1.66, 'Zn': -.76, 'Fe': -.44, 'Cd': -.40, 'Ni': -.25, 'Sn': -.14, 'Pb': -.13, 'Cu': .34, 'Ag': .80}
for a, b in [('Zn', 'Ag'), ('Mg', 'Cu'), ('Fe', 'Cu'), ('Al', 'Ag'), ('Ni', 'Ag'), ('Zn', 'Ni'), ('Sn', 'Cu'), ('Cd', 'Cu'), ('Mg', 'Zn'), ('Fe', 'Sn')]:
    v = round(EV[b] - EV[a], 2); emf('P', f'$E^\\circ$ of {a} is {EV[a]:+.2f} V and of {b} is {EV[b]:+.2f} V. The standard emf of the cell with {a} as anode and {b} as cathode is', 'cell', (a, EV[a]), (b, EV[b]), v, [-v, round(EV[b] + EV[a], 2) if abs(EV[b] + EV[a]) != v else round(v * 2, 2), round(v / 2, 2)])
emf('230514E', r'For Cd | {Cd^2+}(1 M) || {Ag+}(1 M) | Ag, $E^\circ$(Cd) = −0.403 V and $E^\circ$(Ag) = +0.799 V. $E^\circ_{cell}$ is', 'cell', ('Cd', -.403), ('Ag', .799), 1.202, [.396, -1.202, .601])
emf('230513E', r'For Zn | {Zn^2+}(1 M) || {Pb^2+}(1 M) | Pb, $E^\circ$(Zn) = −0.763 V and $E^\circ$(Pb) = −0.126 V. $E^\circ_{cell}$ is', 'cell', ('Zn', -.763), ('Pb', -.126), .637, [-.637, .889, -.889])
emf('240510E', r'For Al | {Al^3+}(1 M) || {H+}(1 M) | {H2}(1 atm), Pt, $E^\circ$(Al) = −1.66 V. The emf is', 'cell', ('Al', -1.66), ('hydrogen electrode', 0.0), 1.66, [-1.66, .83, .553])
emf('240515M', r'$E^\circ_{cell}$ of Cu | {Cu^2+} || {Ag+} | Ag is 0.647 V and $E^\circ$(Cu) = 0.153 V. $E^\circ$ of silver is', 'cat', ('Cu', .153), ('Ag', .647), .800, [.494, -.494, -.800])
emf('240516M', r'$E^\circ_{cell}$ of Zn | {Zn^2+}(1 M) || saturated calomel electrode is 1.007 V. If $E^\circ$(calomel) = 0.242 V, $E^\circ$(Zn) is', 'an', ('Zn', 1.007), ('calomel', .242), -.765, [.765, 1.249, -1.249])
OX = ['Mg', 'Al', 'Zn', 'Fe', 'Ni', 'Cu', 'Ag']
for S_, big in [(['Mg', 'Zn', 'Cu', 'Ag'], 1), (['Al', 'Fe', 'Ni', 'Cu'], 1), (['Zn', 'Sn', 'Cu', 'Ag'], 0), (['Mg', 'Al', 'Fe', 'Ni'], 0)]:
    o = sorted(S_, key=lambda x: EV[x]); r_ = o[0] if big else o[-1]; C.add('potential', 'P', f'Standard reduction potentials: {", ".join(f"{x} {EV[x]:+.2f} V" for x in S_)}. The {"strongest" if big else "weakest"} reducing agent is', r_, [x for x in S_ if x != r_], 'A reducing agent is itself oxidised. The lower the reduction potential, the more easily the metal is oxidised.', None, ['Arrange from low to high: ' + ' < '.join(o) + '.', f'{"Lowest" if big else "Highest"} potential: {r_}, so it is the {"strongest" if big else "weakest"} reducing agent.'])
C.add('potential', '240515E', '$E^\\circ$: {Ag+} 0.80, {Cu^2+} 0.337, {Sn^2+} −0.136, {Cd^2+} −0.403 V. The order in which the metals are deposited at a cathode is', 'Ag, Cu, Sn, Cd', ['Cd, Sn, Cu, Ag', 'Cu, Ag, Sn, Cd', 'Ag, Sn, Cu, Cd'], 'The ion with the highest reduction potential is reduced first.', None, ['Arrange from high to low: 0.80 (Ag), 0.337 (Cu), −0.136 (Sn), −0.403 (Cd).', 'So Ag is deposited first and Cd last.'])
# nernst
for a in [('250421M', 'Mg', 2, -2.37, .1, True), ('P', 'Zn', 2, -.76, .001), ('P', 'Ag', 1, .80, .1), ('P', 'Ni', 2, -.25, .01), ('P', 'Fe', 2, -.44, .1, True), ('P', 'Cu', 2, .34, .001), ('P', 'Al', 3, -1.66, .001)]: el(*a)
def cn(cd, A, B, za, zb, E0, ca, cb):
    N = za * zb // __import__('math').gcd(za, zb); x, y = N // za, N // zb; Qr = ca ** x / cb ** y; v = E0 - .0592 / N * log10(Qr); f4 = lambda t: f'{t:.4f} V'
    ia, ib = '{%s^%s}' % (A, f'{za}+' if za > 1 else '+'), '{%s^%s}' % (B, f'{zb}+' if zb > 1 else '+')
    C.add('nernst', cd, f'For {A} | {ia}({ca:g} M) || {ib}({cb:g} M) | {B}, $E^\\circ_{{cell}}={E0}$ V. The emf at 298 K is', f4(v), [f4(2 * E0 - v), f4(E0), f4(v - .05)], '@nernst', rf'$E=E^\circ-\dfrac{{0.0592}}{{{N}}}\log\dfrac{{[\text{{anode ion}}]^{{{x}}}}}{{[\text{{cathode ion}}]^{{{y}}}}}$', [f'Electrons in the balanced equation: $n={N}$', rf'Ratio $=\dfrac{{({ca:g})^{x}}}{{({cb:g})^{y}}}={n(Qr)}$, log $={n(log10(Qr))}$', rf'$E={E0}-\dfrac{{0.0592}}{{{N}}}\times({n(log10(Qr))})={v:.4f}$ V'], 'Anode ion on top. Raise each concentration to its coefficient.')
cn('250419E', 'Zn', 'Ag', 2, 1, 1.56, .1, 1)
for a in [('Zn', 'Cu', 2, 2, 1.10, .1, .01), ('Zn', 'Cu', 2, 2, 1.10, .01, 1), ('Ni', 'Ag', 2, 1, 1.05, 1, .1), ('Mg', 'Ag', 2, 1, 3.17, .1, .1), ('Cd', 'Cu', 2, 2, .74, .001, .1), ('Fe', 'Sn', 2, 2, .30, 1, .01)]: cn('P', *a)
def dg(cd, eq, z, E0):
    v = -z * 96.5 * E0; C.num('nernst', cd, f'For {eq}, $E^\\circ_{{cell}}={E0}$ V. ΔG° is', v, r'\text{kJ}', [-v, v / 2, v / z if z > 2 else v * 2], '@gibbs', r'$\Delta G^\circ=-nFE^\circ$', [f'Electrons transferred: $n={z}$', rf'$\Delta G^\circ=-{z}\times96500\times{E0}={n(v * 1000, 6)}$ J $={n(v, 4)}$ kJ'], sig=4)
dg('230512M', '{Mg + Sn^2+ -> Mg^2+ + Sn}', 2, 2.23); dg('P', '{Zn + Cu^2+ -> Zn^2+ + Cu}', 2, 1.10); dg('P', '{2Al + 3Cu^2+ -> 2Al^3+ + 3Cu}', 6, 2.0); dg('P', '{Cu + 2Ag+ -> Cu^2+ + 2Ag}', 2, .46)
def ge(cd, eq, z, G):
    v = G / z / 96.5; C.num('nernst', cd, f'For {eq}, ΔG° = −{G} kJ. $E^\\circ_{{cell}}$ is', v, V, [-v, v * z, v / 2], '@gibbs', r'$E^\circ=\dfrac{-\Delta G^\circ}{nF}$', [f'$n={z}$', rf'$E^\circ=\dfrac{{{G * 1000}}}{{{z}\times96500}}={n(v)}$ V'])
ge('250421E', '{2Al + 3Cu^2+ -> 2Al^3+ + 3Cu}', 6, 1158); ge('250420E', '{A + B^2+ -> A^2+ + B}', 2, 386); ge('P', '{Zn + 2Ag+ -> Zn^2+ + 2Ag}', 2, 301)
C.num('nernst', '250421M', r'For Zn | {Zn^2+}(1 M) || {Ag+}(1 M) | Ag, $E^\circ=1.55$ V. The maximum electrical work obtained per mole of reaction is', 299.15, r'\text{kJ}', [149.6, 598.3, 1.55], '@gibbs', r'$W_{elec}=nFE^\circ$', ['{Zn + 2Ag+ -> Zn^2+ + 2Ag}: $n=2$', r'$2\times96500\times1.55=299150$ J $=299.15$ kJ'], sig=5)
def ke(cd, z, K_):
    v = .0592 / z * log10(K_); C.num('nernst', cd, rf'The equilibrium constant of a cell reaction (n = {z}) at 298 K is ${n(K_)}$. $E^\circ_{{cell}}$ is', v, V, [v * z if z > 1 else v * 2, v / 2, v * 3], '@gibbs', r'$E^\circ=\dfrac{0.0592}{n}\log K$', [rf'$\log({n(K_)})={n(log10(K_), 4)}$', rf'$E^\circ=\dfrac{{0.0592}}{{{z}}}\times{n(log10(K_), 4)}={n(v)}$ V'])
ke('230513M', 1, 1.2e6); ke('P', 2, 1e10); ke('P', 2, 1e37); ke('P', 1, 1e5)
C.add('nernst', '250419M', 'For {Zn + 2Ag+ -> Zn^2+ + 2Ag} at 298 K, $E_{cell}$ is lower than $E^\\circ_{cell}$ by 0.0592 V when', '{[Zn^2+]} = 1 M and {[Ag+]} = 0.1 M', ['{[Zn^2+]} = 0.1 M and {[Ag+]} = 1 M', 'both are 0.1 M', 'both are 1 M'], '@nernst', r'$E=E^\circ-\dfrac{0.0592}{2}\log\dfrac{[\text{Zn}^{2+}]}{[\text{Ag}^+]^2}$', ['A fall of 0.0592 V needs log(ratio) = 2, so ratio = 100.', r'$\dfrac{1}{(0.1)^2}=100$. This is {[Zn^2+]} = 1 M, {[Ag+]} = 0.1 M.'])
BT = {'anode of a dry cell': ('Zinc', 'The zinc container is oxidised. > {Zn -> Zn^2+ + 2e-}'), 'cathode of a dry cell': ('Graphite with {MnO2}', 'Graphite rod is surrounded by {MnO2}. > {MnO2} is reduced here.'), 'electrolyte of a lead storage battery': ('38% {H2SO4}', 'Sulphuric acid takes part in both electrode reactions. > It is about 38% by mass.'), 'cathode of a charged lead storage battery': ('Lead with {PbO2}', '{PbO2 + 4H+ + SO4^2- + 2e- -> PbSO4 + 2H2O} > {PbO2} is reduced, so it is the cathode.'), 'anode of a nickel–cadmium cell': ('Cadmium', 'Cadmium is oxidised. > {Cd + 2OH- -> Cd(OH)2 + 2e-}'), 'electrolyte of the hydrogen–oxygen fuel cell': ('Hot aqueous KOH', 'KOH supplies {OH-} ions. > {H2} is oxidised in this alkaline medium.'), 'reducing agent of the hydrogen–oxygen fuel cell': ('Hydrogen gas', '{2H2 + 4OH- -> 4H2O + 4e-} > {H2} loses electrons, so it is the reducing agent.')}
C.ask('cells', 'The @ is', BT, '@batt', codes={'reducing agent of the hydrogen–oxygen fuel cell': '250420M'})
# ── end of sets ──
C.bank('Electrochemistry', {"Faraday's laws": ('electrolysis', '@far'), 'Cell potential': ('potential', '@emf'), "Kohlrausch's law": ('kohlrausch', '@kohl'), 'Conductance': ('conductance', '@cond'), 'Nernst equation': ('nernst', '@nernst'), 'Commercial cells': ('cells', '@batt'), 'Electrolysis': ('electrolysis', '@galv'),
       'Corrosion': ('potential', '@spont'), 'Salt bridge': ('cells', 'A salt bridge is a U-tube with a saturated solution of an inert electrolyte (KCl or {NH4NO3}) that joins the two half-cells.'), '*': ('cells', '@galv')})
C.write()
