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
C.bank('Electrochemistry', {"Faraday's laws": ('electrolysis', '@far'), 'Cell potential': ('potential', '@emf'), "Kohlrausch's law": ('kohlrausch', '@kohl'), 'Conductance': ('conductance', '@cond'), 'Nernst equation': ('nernst', '@nernst'), 'Commercial cells': ('cells', '@batt'), 'Electrolysis': ('electrolysis', '@galv'),
       'Corrosion': ('potential', '@spont'), 'Salt bridge': ('cells', 'A salt bridge is a U-tube with a saturated solution of an inert electrolyte (KCl or {NH4NO3}) that joins the two half-cells.'), '*': ('cells', '@galv')})
C.write()
