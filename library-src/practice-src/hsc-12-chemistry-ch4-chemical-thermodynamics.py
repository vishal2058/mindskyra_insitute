#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 4 – Chemical Thermodynamics (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from math import log10
from _chem12 import Chapter, n
C = Chapter('hsc-12-chemistry-ch4-chemical-thermodynamics', 'Chemical Thermodynamics')
C.dsl(r"""
K state :: A state function depends only on the initial and final states (P, V, T, U, H, S, G). A path function depends on how the change is done (heat q and work W).
K ext :: Extensive properties depend on the amount of matter and can be added. Intensive properties do not. The ratio of two extensive properties is intensive.
K pv :: Chemistry sign rule: work done <b>by</b> the system (expansion) is negative; work done <b>on</b> the system (compression) is positive.
K rev :: In a reversible isothermal change the pressure is adjusted in very tiny steps, so the maximum work is obtained. The gas equation then gives a log formula.
K first :: First law: energy cannot be created or destroyed. The change in internal energy equals heat plus work: $\Delta U=q+W$.
K gaswork :: In a reaction at constant T and P, work is done only because the number of moles of <b>gas</b> changes: $W=-\Delta n_g RT$.
K hu :: Enthalpy and internal energy differ by the pressure–volume work of the gases: $\Delta H=\Delta U+\Delta n_g RT$. Count only gases.
K hess :: Hess's law: enthalpy change is the same whether the reaction happens in one step or many. So equations and their ΔH values can be added, subtracted and multiplied.
K form :: Reaction enthalpy from formation enthalpies: products minus reactants, each multiplied by its coefficient. For an element in its standard state $\Delta_fH^\circ=0$.
K comb :: When combustion enthalpies are given, the order is reversed: reactants minus products.
K phase :: Melting, vaporisation and sublimation absorb heat (positive ΔH). Freezing, condensation and deposition release heat (negative ΔH).
K ent :: Entropy S measures disorder. Solid → liquid → gas raises S. More moles of gas means more entropy.
K surr :: Heat lost by the system is gained by the surroundings: $\Delta S_{surr}=-\Delta H/T$. A process is spontaneous when $\Delta S_{total}>0$.
K gibbs :: Gibbs energy combines enthalpy and entropy: $\Delta G=\Delta H-T\Delta S$. Negative ΔG → spontaneous, zero → equilibrium, positive → non-spontaneous.
K geq :: Standard Gibbs energy and the equilibrium constant are related. Large K means a large negative $\Delta G^\circ$.

# basics | System, State Functions & Properties
N <ul><li><b>Open</b> system: exchanges matter and energy. <b>Closed:</b> only energy. <b>Isolated:</b> nothing.</li><li><b>Extensive:</b> mass, volume, U, H, S, G, heat capacity. <b>Intensive:</b> T, P, density, viscosity, melting point, molar quantities.</li></ul><table><tr><th>Process</th><th>What stays constant</th><th>Result</th></tr><tr><td>Isothermal</td><td>T</td><td>ΔU = 0 (ideal gas), q = −W</td></tr><tr><td>Isobaric</td><td>P</td><td>$q_p=\Delta H$</td></tr><tr><td>Isochoric</td><td>V</td><td>W = 0, $q_v=\Delta U$</td></tr><tr><td>Adiabatic</td><td>No heat exchange</td><td>q = 0, ΔU = W</td></tr></table>
F Isothermal (ideal gas) :: \Delta U=0,\ \Delta H=0
F Adiabatic :: q=0\Rightarrow\Delta U=W
F Isochoric :: \Delta V=0\Rightarrow W=0
T “iso” means same: therm = temperature, bar = pressure, chor = volume. Adiabatic = no heat.
Q 260415M | Which of the following depends on both the amount of matter and the path followed?
= Heat
- Temperature || Enthalpy || Density
c @state
> Temperature and density are intensive, so they do not depend on amount.
> Enthalpy depends on amount but it is a state function.
> Heat depends on the amount of substance and also on the path: both conditions are satisfied.
Q 260418M | The correct expression of the first law for an isothermal process of an ideal gas is
= $q=-W$
- $\Delta U=W$ || $\Delta U=q_v$ || $q=\Delta U+W$
c @first
f $\Delta U=q+W$
> Isothermal means T is constant. U of an ideal gas depends only on T, so $\Delta U=0$.
> Then $0=q+W$, which gives $q=-W$: all the heat absorbed becomes work.
! $\Delta U=W$ is for adiabatic and $\Delta U=q_v$ for isochoric.
Q 260418E | The correct expression of the first law for an adiabatic process is
= $\Delta U=W$
- $q=-W$ || $\Delta U=q$ || $\Delta U=0$
c @first
f $\Delta U=q+W$
> Adiabatic means no heat exchange: $q=0$.
> So $\Delta U=0+W=W$.
Q 260416E | In which process is there no exchange of heat between the system and the surroundings?
= Adiabatic
- Isothermal || Isobaric || Isochoric
c Each process name tells which quantity is held constant or not exchanged.
> Isothermal: T constant (heat is exchanged). Isobaric: P constant. Isochoric: V constant.
> Adiabatic: the system is insulated, so q = 0.
Q 260512E | Which statement is NOT true for an isothermal process of an ideal gas?
= No heat is exchanged with the surroundings
- Temperature remains constant || ΔU is zero || ΔH is zero
c @first
> At constant T an ideal gas has ΔU = 0 and ΔH = 0, so those statements are true.
> The gas does work on expansion, so it must absorb the same amount of heat to keep T constant.
> Heat <b>is</b> exchanged, so the first statement is false. “No heat exchange” describes an adiabatic process.
Q 260515E | For a process ΔU = 0 and q ≠ 0. The process must involve
= work equal to −q
- no work || a rise in temperature || no change in volume
c @first
f $\Delta U=q+W$
> Put $\Delta U=0$: $0=q+W$.
> So $W=-q$. Since q is not zero, work must be done.

# work | Pressure–Volume Work
N <p>For expansion against a constant external pressure, $W=-P_{ext}\Delta V$. For expansion into vacuum $P_{ext}=0$, so W = 0.</p><p>In reversible isothermal expansion the work is maximum: $W_{max}=-2.303\,nRT\log\dfrac{V_2}{V_1}$. Because $P\propto1/V$, you can also use $\dfrac{P_1}{P_2}$.</p>
F Constant pressure :: W=-P_{ext}(V_2-V_1)
F Reversible isothermal :: W_{max}=-2.303\,nRT\log\dfrac{V_2}{V_1}=-2.303\,nRT\log\dfrac{P_1}{P_2}
F In a reaction :: W=-\Delta n_gRT
F Units :: 1\ \text{dm}^3\,\text{bar}=100\ \text{J},\quad1\ \text{dm}^3\,\text{atm}=101.3\ \text{J}
M Is it reversible (use the log formula) or constant pressure (use $-P\Delta V$)?
M Keep volume in dm³ and pressure in bar or atm. Multiply by 100 or 101.3 to get joule.
M Check the sign: expansion −, compression +.
T Do the sign check first. It usually removes two options.
Q P | Which of the following correctly gives the sign of W?
= Negative for expansion, positive for compression
- Positive for expansion, negative for compression || Negative for both || Positive for both
c @pv
> In expansion the gas pushes the surroundings and loses energy: W is negative.
> In compression the surroundings push the gas and it gains energy: W is positive.

# firstlaw | First Law & Internal Energy
N <p>$\Delta U=q+W$. Put the signs first, then add.</p><table><tr><th>Words in the question</th><th>Sign</th></tr><tr><td>Heat absorbed / supplied</td><td>q +</td></tr><tr><td>Heat released / evolved</td><td>q −</td></tr><tr><td>Work done by the system</td><td>W −</td></tr><tr><td>Work done on the system</td><td>W +</td></tr></table>
F First law :: \Delta U=q+W
F Constant volume :: \Delta U=q_v
F Constant pressure :: \Delta H=q_p
M Write q with its sign.
M Write W with its sign.
M Add them.
T In Physics $Q=\Delta U+W$ because W is work done <b>by</b> the gas. In Chemistry $\Delta U=q+W$. The physics is the same, only the sign of W is reversed.
Q 260520M | Which statement about internal energy and temperature is correct for a gas?
= Internal energy increases when temperature increases
- Internal energy decreases when temperature increases || Internal energy does not depend on temperature || Internal energy is a path function
c Internal energy includes the kinetic energy of the molecules, and kinetic energy rises with temperature.
> Heating makes molecules move faster, so their kinetic energy increases.
> So U increases. U is also a state function, so the last option is wrong.
Q 260420E | In which case does the internal energy of a system decrease?
= The system releases heat and does work on the surroundings
- The system absorbs heat at constant volume || Work is done on an insulated system || An ideal gas expands isothermally
c @first
f $\Delta U=q+W$
> Releases heat: q is negative. Does work: W is negative. Sum is negative, so U decreases.
> Heat absorbed at constant V: ΔU = +q. Work on an insulated system: ΔU = +W. Isothermal: ΔU = 0.

# enthalpy | Enthalpy, Thermochemistry & Hess's Law
N <h4>Enthalpy</h4><p>$\Delta H=\Delta U+P\Delta V=\Delta U+\Delta n_gRT$. Here $\Delta n_g$ = moles of <b>gaseous</b> products − moles of <b>gaseous</b> reactants.</p>
N <h4>Rules for thermochemical equations</h4><ul><li>Reverse the equation → change the sign of ΔH.</li><li>Multiply the equation by a number → multiply ΔH by it.</li><li>Add the equations → add ΔH (Hess's law).</li></ul>
N <h4>Phase changes</h4><p>$\Delta_{sub}H=\Delta_{fus}H+\Delta_{vap}H$.</p>
F ΔH and ΔU :: \Delta H=\Delta U+\Delta n_gRT
F From formation enthalpy :: \Delta_rH^\circ=\sum\Delta_fH^\circ(\text{products})-\sum\Delta_fH^\circ(\text{reactants})
F From combustion enthalpy :: \Delta_rH^\circ=\sum\Delta_cH^\circ(\text{reactants})-\sum\Delta_cH^\circ(\text{products})
F Sublimation :: \Delta_{sub}H=\Delta_{fus}H+\Delta_{vap}H
M Write the balanced equation for exactly the reaction asked.
M See which data are given: formation → products − reactants; combustion → reactants − products.
M Multiply each value by its coefficient, keep the signs in brackets, then add.
M Read the final demand: per mole, or for the given mass?
T Formation: P − R. Combustion: R − P. If you see “combustion”, reverse the order.
Q 260514E | {CH4(g) -> C(g) + 4H(g)}, ΔH = 1660 kJ mol⁻¹. This enthalpy change is called the enthalpy of
= atomisation
- combustion || formation || sublimation
c Enthalpy of atomisation is the heat needed to break one mole of a substance completely into gaseous atoms.
> One mole of {CH4} is converted fully into separate gaseous atoms C and H.
> This is the definition of enthalpy of atomisation. It equals 4 C–H bonds, so the average C–H bond enthalpy is $1660/4=415$ kJ mol⁻¹.
Q 260512M | Which of the following enthalpy changes is negative?
= Enthalpy of freezing
- Enthalpy of fusion || Enthalpy of vaporisation || Enthalpy of sublimation
c @phase
> Fusion, vaporisation and sublimation need heat to pull particles apart: positive.
> In freezing, particles come closer and release heat: negative.
Q 260417E | Which of the following processes is endothermic?
= Sublimation of dry ice
- Freezing of water || Condensation of steam || Combustion of methane
c @phase
> Freezing, condensation and combustion all give out heat: exothermic.
> Solid {CO2} must absorb heat to become gas: endothermic.
Q 260416M | For the reaction {S(s) + O2(g) -> SO2(g)}, which relation is correct?
= ΔH = ΔU
- ΔH &gt; ΔU || ΔH &lt; ΔU || ΔH = 0
c @hu
f $\Delta H=\Delta U+\Delta n_gRT$
> Count only gases: products 1 mol ({SO2}), reactants 1 mol ({O2}). Sulphur is a solid and is not counted.
> $\Delta n_g=1-1=0$, so $\Delta n_gRT=0$ and ΔH = ΔU.
Q 260514E | {S + 3/2 O2 -> SO3}, ΔH = −5Y kJ and {SO2 + 1/2 O2 -> SO3}, ΔH = −3Y kJ. The enthalpy of formation of {SO2} is
= −2Y kJ
- −8Y kJ || 2Y kJ || −15Y kJ
c @hess
> Target: {S + O2 -> SO2}.
> Keep equation 1 as it is: {S + 3/2 O2 -> SO3}, −5Y.
> Reverse equation 2: {SO3 -> SO2 + 1/2 O2}, +3Y.
> Add: {SO3} cancels and {3/2 O2 - 1/2 O2} leaves {O2}. ΔH = −5Y + 3Y = −2Y kJ.
! Adding without reversing gives −8Y. Always check that the unwanted substance cancels.
Q 260415E | 1 mole each of {NH3(g)} and {HCl(g)} react to form solid {NH4Cl}. The value of $\Delta n_g$ is
= −2
- −1 || 0 || +1
c $\Delta n_g$ counts only the gaseous substances.
f $\Delta n_g=n_g(\text{products})-n_g(\text{reactants})$
> {NH3(g) + HCl(g) -> NH4Cl(s)}
> Gaseous products = 0, because {NH4Cl} is solid. Gaseous reactants = 1 + 1 = 2.
> $\Delta n_g=0-2=-2$
! −1 comes from counting solid {NH4Cl} as a gas.

# entropy | Entropy & Second Law
N <p>Entropy change for heat transferred reversibly: $\Delta S=q_{rev}/T$. Unit: J K⁻¹.</p><ul><li>S increases: melting, evaporation, dissolving a solid, reactions that make more gas.</li><li>S decreases: freezing, condensation, reactions that use up gas.</li></ul><p><b>Second law:</b> the total entropy of system and surroundings increases in a spontaneous process.</p>
F Entropy of phase change :: \Delta S=\dfrac{\Delta H}{T}
F Surroundings :: \Delta S_{surr}=-\dfrac{\Delta H}{T}
F Total :: \Delta S_{total}=\Delta S_{sys}+\Delta S_{surr}
M Change kJ to J (ΔS is in J K⁻¹).
M $\Delta S_{surr}=-\Delta H/T$: an exothermic reaction gives a positive value.
M Add $\Delta S_{sys}$ if the total is asked.
T Count gas moles to get the sign of ΔS in seconds.
Q 260415M | In which of the following processes is ΔS negative?
= {N2(g) + 3H2(g) -> 2NH3(g)}
- Melting of ice || {CaCO3(s) -> CaO(s) + CO2(g)} || Evaporation of water
c @ent
> Melting, evaporation and formation of {CO2} gas from a solid all increase disorder: ΔS positive.
> In the formation of ammonia 4 moles of gas become 2 moles. There is less disorder, so ΔS is negative.
Q 260513E | Which statement about entropy is correct?
= Entropy of a substance is highest in the gaseous state
- Entropy decreases when ice melts || Entropy is a path function || Entropy is an intensive property
c @ent
> Particles are most disordered in a gas, so S(gas) > S(liquid) > S(solid): correct.
> Melting increases S. S is a state function. S depends on amount, so it is extensive.

# gibbs | Gibbs Energy & Equilibrium
N <table><tr><th>ΔH</th><th>ΔS</th><th>Spontaneous?</th></tr><tr><td>−</td><td>+</td><td>At all temperatures</td></tr><tr><td>+</td><td>−</td><td>Never</td></tr><tr><td>−</td><td>−</td><td>At low temperature</td></tr><tr><td>+</td><td>+</td><td>At high temperature</td></tr></table><p>The temperature where ΔG changes sign is $T=\Delta H/\Delta S$.</p>
F Gibbs equation :: \Delta G=\Delta H-T\Delta S
F Crossover temperature :: T=\dfrac{\Delta H}{\Delta S}
F Equilibrium constant :: \Delta G^\circ=-2.303\,RT\log K
M Make units the same: change ΔS from J to kJ (÷ 1000).
M Substitute with signs. A minus ΔS makes $-T\Delta S$ positive.
M For K: find log K first, then multiply by $2.303RT$ (= 5.706 kJ at 298 K).
T At 298 K, $2.303RT\approx5.7$ kJ mol⁻¹. So $\Delta G^\circ\approx-5.7\log K$ kJ.
""")
kJ, J, km = r'\text{kJ}', r'\text{J}', r'\text{kJ mol}^{-1}'
def rev(codes, q, mol, T, ratio, rt, comp=False, unit='kJ'):
    v = (1 if comp else -1) * 2.303 * mol * 8.314 * T * abs(log10(ratio)) / 1000; L = log10(ratio)
    C.num('work', codes, q, v, kJ, [-v, v / 2.303, v * 1.25], '@rev', r'$W_{max}=-2.303\,nRT\log\dfrac{V_2}{V_1}$' if not comp else r'$W=-2.303\,nRT\log\dfrac{P_1}{P_2}$',
          [rf'$n={mol}$ mol, $T={T}$ K, $R=8.314\ \text{{J K}}^{{-1}}\text{{mol}}^{{-1}}$', rf'$\log{rt}={n(L, 4)}$', rf'$W=-2.303\times{mol}\times8.314\times{T}\times({n(L, 4)})$', rf'$W={n(v * 1000, 4)}\ \text{{J}}={n(v)}$ kJ'], 'Leaving out 2.303 or losing the sign are the two usual slips.')
fr = r'\dfrac{50}{10}'
rev('260519M', '2 moles of an ideal gas expand isothermally and reversibly from 10 L to 50 L at 298 K. The work done is ($R=8.314$)', 2, 298, 5, fr)
rev('260515E', '2 moles of an ideal gas expand isothermally and reversibly from 10 dm³ to 20 dm³ at 300 K. The work done is ($R=8.314$)', 2, 300, 2, r'\dfrac{20}{10}')
rev('260513M', '1 mole of an ideal gas expands isothermally and reversibly from 10 L to 20 L at 300 K. The work done is ($R=8.314$)', 1, 300, 2, r'\dfrac{20}{10}')
rev('260420M', '2 moles of an ideal gas expand isothermally and reversibly from 1 dm³ to 1 m³ at 27 °C. The work done is ($R=8.314$)', 2, 300, 1000, r'\dfrac{1000}{1}')
rev('260418E', '1 mole of an ideal gas is compressed isothermally and reversibly from x kPa to 2x kPa at 300 K. The work done is ($R=8.314$)', 1, 300, .5, r'\dfrac{x}{2x}', True)
C.num('work', '260513E', 'X moles of {O2} expand isothermally and reversibly from 2 dm³ to 20 dm³ at 300 K. If the work done is −17.232 kJ, X is ($R=8.314$)', 3, '', [2, 4, 1.5], '@rev', r'$n=\dfrac{-W}{2.303\,RT\log(V_2/V_1)}$', [r'$\log\dfrac{20}{2}=1$', r'$2.303\times8.314\times300\times1=5744$ J for 1 mole', r'$n=\dfrac{17232}{5744}=3$ mol'])
def pv(codes, q, P, V1, V2, unit, kj=False):
    f = 101.3 if unit == 'atm' else 100; w = -P * (V2 - V1); v = w * f / (1000 if kj else 1)
    C.num('work', codes, q, v, kJ if kj else J, [-v, w, v * 2], '@pv', r'$W=-P_{ext}(V_2-V_1)$', [rf'$\Delta V={V2}-{V1}={n(V2 - V1)}\ \text{{dm}}^3$', rf'$W=-{P}\times({n(V2 - V1)})={n(w)}\ \text{{dm}}^3\,\text{{{unit}}}$', rf'$W={n(w)}\times{f}={n(w * f, 4)}$ J' + (rf' $={n(v)}$ kJ' if kj else '')], f'dm³ {unit} is not joule. Multiply by {f}.')
pv('260519M', 'A gas expands by 2500 cm³ against a constant external pressure of 1.5 atm at 300 K. The work done in kJ is (1 dm³ atm = 101.3 J)', 1.5, 0, 2.5, 'atm', True)
pv('260419M', 'An ideal gas expands from 5 dm³ to 15 dm³ against a constant external pressure of 2 atm. The work done is (1 dm³ atm = 101.3 J)', 2, 5, 15, 'atm')
pv('260512E', '3 moles of an ideal gas expand isothermally from 16 dm³ to 20 dm³ against a constant external pressure of 1.5 bar. The work done is', 1.5, 16, 20, 'bar')
C.num('work', '260514E', '4053 J of work compresses 4 moles of an ideal gas from 30 dm³ to 20 dm³. The constant external pressure is (1 dm³ atm = 101.3 J)', 4053 / 1013, r'\text{atm}', [405.3, 1, 40], '@pv', r'$P_{ext}=\dfrac{-W}{\Delta V}$', [r'$\Delta V=20-30=-10\ \text{dm}^3$; compression, so W = +4053 J', r'$W=\dfrac{4053}{101.3}=40.0\ \text{dm}^3\,\text{atm}$', r'$P_{ext}=\dfrac{-40.0}{-10}=4.0$ atm'], 'The number of moles is extra data.')
C.num('firstlaw', '260417E', '2 moles of an ideal gas are compressed isothermally from 25 dm³ to 10 dm³ by a constant pressure of 4 bar. The heat released is (1 dm³ bar = 100 J)', 6, kJ, [60, 3, 10], '@first', r'$q=-W,\quad W=-P_{ext}\Delta V$', [r'$W=-4\times(10-25)=+60\ \text{dm}^3\,\text{bar}$', r'$W=60\times100=6000$ J $=6$ kJ', 'Isothermal: ΔU = 0, so $q=-W=-6$ kJ.', 'The minus sign means 6 kJ of heat is released.'])
for codes, eq, prod, reac, T in [('260515M', '{NH4NO3(s) -> N2O(g) + 2H2O(g)}', 3, 0, 300), ('260419E', '{C2H4(g) + H2(g) -> C2H6(g)}', 1, 2, 300)]:
    d = prod - reac; v = -d * 8.314 * T / 1000
    C.num('work', codes, f'The work done in the reaction {eq} at {T} K for 1 mole of reaction is ($R=8.314$)', v, kJ, [-v, v / 3 if abs(d) == 3 else 2 * v, v * 2 / 3 if abs(d) == 3 else 3 * v], '@gaswork', r'$W=-\Delta n_gRT$', [rf'Gaseous products = {prod} mol, gaseous reactants = {reac} mol', rf'$\Delta n_g={prod}-{reac}={d}$', rf'$W=-({d})\times8.314\times{T}={n(v * 1000, 4)}$ J $={n(v)}$ kJ'], 'More gas formed → expansion → W negative. Gas used up → W positive.')
def fl(codes, q, Q, W, unit, qs, ws):
    v = Q + W; C.num('firstlaw', codes, q, v, unit, [Q - W, -v, W - Q, abs(Q) + abs(W)], '@first', r'$\Delta U=q+W$', [f'{qs}: $q={Q:+}$', f'{ws}: $W={W:+}$', rf'$\Delta U=({Q:+})+({W:+})={n(v)}$ ' + unit[6:-1]], 'Fix both signs before adding.')
fl('260514M', 'A system releases 4 kJ of heat while 8 kJ of work is done on it. The change in internal energy is', -4, 8, kJ, 'Heat released', 'Work done on the system')
fl('260513M', 'A system does 40 kJ of work and absorbs 20 kJ of heat. ΔU is', 20, -40, kJ, 'Heat absorbed', 'Work done by the system')
fl('260417M', 'A system receives 50 J of heat and 10 J of work is done on it. ΔU is', 50, 10, J, 'Heat received', 'Work done on the system')
C.num('firstlaw', '260420E', 'An ideal gas expands from 0.5 dm³ to 3.5 dm³ at a constant pressure of 2 bar and absorbs 1800 J of heat. ΔU is (1 dm³ bar = 100 J)', 1200, J, [2400, 1794, 600], '@first', r'$\Delta U=q-P\Delta V$', [r'$W=-2\times(3.5-0.5)=-6\ \text{dm}^3\,\text{bar}=-600$ J', '$q=+1800$ J', r'$\Delta U=1800-600=1200$ J'], 'Convert −6 dm³ bar to −600 J before adding.')
C.num('firstlaw', '260419M', r'A gas absorbs 120 J of heat and expands by $300\times10^{-6}\ \text{m}^3$ against $2\times10^5\ \text{N m}^{-2}$. ΔU is', 60, J, [180, 120, -60], '@first', r'$\Delta U=q-P\Delta V$', [r'$W=-2\times10^5\times300\times10^{-6}=-60$ J (already joule, because N m⁻² × m³ = N m = J)', r'$\Delta U=120-60=60$ J'])
C.add('firstlaw', '260416M', 'A system releases 4 kJ of heat at constant pressure while 12 kJ of work is done on it. ΔH and ΔU are respectively', '−4 kJ and +8 kJ', ['+4 kJ and +16 kJ', '−4 kJ and −16 kJ', '+8 kJ and −4 kJ'], '@first', r'$\Delta H=q_p,\quad\Delta U=q+W$', ['At constant pressure ΔH equals the heat exchanged: $\\Delta H=q_p=-4$ kJ.', '$W=+12$ kJ because work is done on the system.', r'$\Delta U=-4+12=+8$ kJ'])
# enthalpy
def en(codes, q, v, c, f, steps, cands, trap=None, u=km, sig=4): C.num('enthalpy', codes, q, v, u, cands, c, f, steps, trap, sig=sig)
F = r'$\Delta_rH=\sum\Delta_fH(\text{products})-\sum\Delta_fH(\text{reactants})$'
en('260519E', r'Calculate $\Delta_fH$ of {C2H4(g)} from: {C2H4 + 3O2 -> 2CO2 + 2H2O}, ΔH = −1411 kJ; $\Delta_fH$({CO2}) = −393 and $\Delta_fH$({H2O}) = −285 kJ mol⁻¹.', 55, '@form', F, [r'$-1411=[2(-393)+2(-285)]-[\Delta_fH(\text{C}_2\text{H}_4)+0]$', r'Products: $-786-570=-1356$', r'$\Delta_fH=-1356+1411=+55\ \text{kJ mol}^{-1}$'], [-55, 733, 2767], '{O2} is an element, so its formation enthalpy is zero.')
en('260515E', r'The standard enthalpy of combustion of {C2H2(g)} is ($\Delta_fH$ in kJ mol⁻¹: {CO2} = −390, {H2O(l)} = −285, {C2H2} = +225)', -1290, '@form', F, ['{C2H2 + 5/2 O2 -> 2CO2 + H2O}', r'Products: $2(-390)+(-285)=-1065$', r'Reactants: $+225+0=225$', r'$\Delta_cH=-1065-225=-1290\ \text{kJ mol}^{-1}$'], [-840, 1290, -900], '−840 comes from adding 225 instead of subtracting it.')
en('260418E', r'ΔH for {2C2H6 + 7O2 -> 4CO2 + 6H2O(l)} is ($\Delta_fH$ in kJ mol⁻¹: {C2H6} = −85, {CO2} = −390, {H2O} = −285)', -3100, '@form', F, [r'Products: $4(-390)+6(-285)=-1560-1710=-3270$', r'Reactants: $2(-85)+0=-170$', r'$\Delta_rH=-3270-(-170)=-3100$ kJ'], [-3440, -1550, -590], 'Minus of minus is plus: −3270 + 170.', u=kJ)
en('260417E', r'The enthalpy of combustion of CO is ($\Delta_fH$: CO = −110, {CO2} = −393 kJ mol⁻¹)', -283, '@form', F, ['{CO + 1/2 O2 -> CO2}', r'$\Delta_cH=-393-(-110)=-283\ \text{kJ mol}^{-1}$'], [-503, 283, -393])
for codes, a, b, c_ in [('260512M', 393.5, 285.8, 890.3), ('260420E', 390, 285, 890)]:
    v = -(a + 2 * b) + c_
    en(codes, f'The enthalpies of combustion of C, {{H2}} and {{CH4}} are −{a}, −{b} and −{c_} kJ mol⁻¹. The enthalpy of formation of methane is', v, '@comb', r'$\Delta_rH=\sum\Delta_cH(\text{reactants})-\sum\Delta_cH(\text{products})$', ['Target: {C + 2H2 -> CH4}', rf'Reactants: $-{a}+2(-{b})={n(-(a + 2 * b), 5)}$', rf'$\Delta_fH={n(-(a + 2 * b), 5)}-(-{c_})={n(v)}\ \text{{kJ mol}}^{{-1}}$'], [-v, -(a + b) + c_, -(a + 2 * b) - c_], 'Do not forget the 2 before {H2}.')
en('260417M', 'The enthalpies of combustion of {H2}, cyclohexene and cyclohexane are −241, −3800 and −3920 kJ mol⁻¹. The heat of hydrogenation of cyclohexene is', -121, '@comb', r'$\Delta_rH=\sum\Delta_cH(\text{reactants})-\sum\Delta_cH(\text{products})$', ['{C6H10 + H2 -> C6H12}', r'Reactants: $-3800+(-241)=-4041$', r'$\Delta_rH=-4041-(-3920)=-121\ \text{kJ mol}^{-1}$'], [121, -361, 120], 'With combustion data it is reactants − products. Hydrogenation always releases heat, so the answer must be negative.')
en('260519E', r'If $\Delta_{fus}H$ and $\Delta_{vap}H$ of water are 6.0 and 45.0 kJ mol⁻¹, its enthalpy of sublimation is', 51, '@phase', r'$\Delta_{sub}H=\Delta_{fus}H+\Delta_{vap}H$', ['Sublimation is solid → gas. It is the same as solid → liquid → gas (Hess’s law).', r'$\Delta_{sub}H=6.0+45.0=51.0\ \text{kJ mol}^{-1}$'], [39, 270, 7.5])
en('260513E', '17.64 kJ of heat is needed to vaporise 16 g of methanol. The enthalpy of vaporisation of methanol is', 35.28, 'Enthalpy of vaporisation is for one mole, so find how many moles were vaporised.', r'$\Delta_{vap}H=\dfrac{q}{n}$', ['Molar mass of {CH3OH} = 12 + 4 + 16 = 32 g mol⁻¹', r'$n=\dfrac{16}{32}=0.5$ mol', r'$\Delta_{vap}H=\dfrac{17.64}{0.5}=35.28\ \text{kJ mol}^{-1}$'], [17.64, 8.82, 70.56])
en('260520M', '{CH2O(g) + O2(g) -> CO2(g) + H2O(g)}, ΔH = −527 kJ. The heat evolved when 33 g of {CO2} is formed is', 527 * .75, 'ΔH in an equation is for the number of moles written. Scale it to the given amount.', r'$q=n\times\Delta H$', [r'Moles of {CO2} $=\dfrac{33}{44}=0.75$', '1 mole of {CO2} goes with 527 kJ.', r'$q=0.75\times527=395.25$ kJ'], [527, 702.7, 263.5], u=kJ)
en('260416E', r'The heat released when 35.2 g of {CO2} is formed by burning carbon is ($\Delta_cH$ of carbon = −393.5 kJ mol⁻¹)', 314.8, 'ΔH in an equation is for the number of moles written. Scale it to the given amount.', r'$q=n\times\Delta H$', [r'Moles of {CO2} $=\dfrac{35.2}{44}=0.8$', '{C + O2 -> CO2}: 1 mole of {CO2} releases 393.5 kJ.', r'$q=0.8\times393.5=314.8$ kJ'], [393.5, 491.9, 157.4], u=kJ)
en('260416E', '{4CO + 2NO2 -> 4CO2 + N2}, ΔH = −1200 kJ. The enthalpy change when 6 g of CO reacts is', -1200 / 4 * 6 / 28, 'ΔH in an equation is for the number of moles written. Scale it to the given amount.', r'$\Delta H=\dfrac{-1200}{4}\times n(\text{CO})$', ['For 1 mole of CO: $-1200/4=-300$ kJ', r'Moles in 6 g CO $=\dfrac{6}{28}=0.2143$', r'$\Delta H=-300\times0.2143=-64.3$ kJ'], [-257.1, -300, 64.3], 'ΔH belongs to 4 moles of CO, not 1.', u=kJ, sig=3)
en('260418M', '{2C(s) + 3H2(g) -> C2H6(g)}. If ΔU = −80 kJ at 300 K, ΔH is ($R=8.314$)', -80 - 2 * 8.314 * .3, '@hu', r'$\Delta H=\Delta U+\Delta n_gRT$', [r'$\Delta n_g=1-3=-2$ (carbon is solid)', r'$\Delta n_gRT=-2\times8.314\times10^{-3}\times300=-4.99$ kJ', r'$\Delta H=-80-4.99=-84.99$ kJ'], [-75.01, -92.47, -80], 'R in J gives a huge number. Use $8.314\\times10^{-3}$ kJ.', u=kJ)
en('260415M', 'The enthalpy of combustion of liquid ethanol at 27 °C is −1366.5 kJ mol⁻¹. ΔU is ($R=8.314$)', -1366.5 + 8.314 * .3, '@hu', r'$\Delta U=\Delta H-\Delta n_gRT$', ['{C2H5OH(l) + 3O2(g) -> 2CO2(g) + 3H2O(l)}', r'$\Delta n_g=2-3=-1$', r'$\Delta U=-1366.5-(-1)(8.314\times10^{-3})(300)=-1366.5+2.49$', r'$\Delta U=-1364.0\ \text{kJ mol}^{-1}$'], [-1369, -1371.5, -1361.5], 'Ethanol and water are liquids here. Do not count them.', sig=5)
# entropy
def ss(codes, q, H, extra=0):
    v = -H * 1000 / 298; t = v + extra
    C.num('entropy', codes, q, t, r'\text{J K}^{-1}', [-t, v if extra else v / 10, t / 1000, v - extra if extra else v * 2], '@surr', r'$\Delta S_{surr}=-\dfrac{\Delta H}{T}$' + (r'$,\ \Delta S_{total}=\Delta S_{sys}+\Delta S_{surr}$' if extra else ''), [rf'$\Delta H={H}\ \text{{kJ}}={H * 1000}$ J', rf'$\Delta S_{{surr}}=-\dfrac{{({H * 1000})}}{{298}}=+{n(v, 4)}\ \text{{J K}}^{{-1}}$'] + ([rf'$\Delta S_{{total}}={extra}+{n(v, 4)}={n(t, 4)}\ \text{{J K}}^{{-1}}$. It is positive, so the reaction is spontaneous.'] if extra else []), 'Convert kJ to J first. An exothermic reaction always gives a positive value for the surroundings.', sig=4)
ss('260520M', r'The standard enthalpy of formation of a substance is −447 kJ mol⁻¹. The entropy change of the surroundings when 1 mole is formed at 298 K is', -447)
ss('260416M', r'For {H2(g) + 1/2 O2(g) -> H2O(l)}, $\Delta_fH=-286$ kJ at 298 K. The entropy change of the surroundings is', -286)
ss('260519E', r'For {CH3OH(l) + 3/2 O2(g) -> CO2(g) + 2H2O(l)}, ΔH = −726 kJ and ΔS(system) = 42 J K⁻¹ at 298 K. ΔS(total) is', -726, 42)
# gibbs
C.num('gibbs', 'P', 'For {C(s) + 2H2(g) -> CH4(g)}, ΔH° = −75 kJ and ΔS° = −81 J K⁻¹ at 298 K (standard textbook values). ΔG° is', -75 + 298 * .081, kJ, [-99.1, -156, 50.9], '@gibbs', r'$\Delta G^\circ=\Delta H^\circ-T\Delta S^\circ$', [r'$\Delta S^\circ=-81\ \text{J K}^{-1}=-0.081\ \text{kJ K}^{-1}$', r'$T\Delta S^\circ=298\times(-0.081)=-24.1$ kJ', r'$\Delta G^\circ=-75-(-24.1)=-50.9$ kJ. Negative, so it is spontaneous.'], 'Two minus signs make plus: −75 + 24.1.')
C.num('gibbs', '260514M', 'ΔG at 300 K for a reaction with ΔH = 60 kJ and ΔS = −120 J K⁻¹ is', 96, kJ, [24, -36, 180], '@gibbs', r'$\Delta G=\Delta H-T\Delta S$', [r'$\Delta S=-0.120\ \text{kJ K}^{-1}$', r'$T\Delta S=300\times(-0.120)=-36$ kJ', r'$\Delta G=60+36=96$ kJ. Positive, so non-spontaneous.'], '24 comes from missing the negative sign of ΔS.')
C.num('gibbs', '260418M', 'If ΔH° = 40 kJ and ΔS° = 80 J K⁻¹, ΔG° becomes zero at', 500, r'\text{K}', [320, 50, 200], '@gibbs', r'$T=\dfrac{\Delta H}{\Delta S}$', [r'$\Delta G=0\Rightarrow\Delta H=T\Delta S$', r'$T=\dfrac{40\times1000}{80}=500$ K'])
C.num('gibbs', '260415E', 'A reaction has ΔH° = −345 kJ and ΔS° = −123 J K⁻¹. It stops being spontaneous above', 345000 / 123, r'\text{K}', [280, 356, 1000], '@gibbs', r'$T=\dfrac{\Delta H}{\Delta S}$', ['Both are negative, so it is spontaneous only below a certain temperature.', r'$T=\dfrac{-345000}{-123}=2805$ K', 'Above this, $T\\Delta S$ wins and ΔG becomes positive.'], sig=4)
C.num('gibbs', '260419E', r'The equilibrium constant $K_p$ of a reaction is $3.5\times10^{17}$ at 298 K. ΔG° is ($R=8.314$)', -2.303 * 8.314 * .298 * log10(3.5e17), kJ, [100, -43.5, -200], '@geq', r'$\Delta G^\circ=-2.303RT\log K_p$', [r'$\log(3.5\times10^{17})=17+0.544=17.544$', r'$2.303RT=2.303\times8.314\times298=5706$ J', r'$\Delta G^\circ=-5706\times17.544=-1.001\times10^5\ \text{J}\approx-100$ kJ'])
C.num('gibbs', '260420M', r'$K_p$ of a reaction at 298 K is $2\times10^{17}$. The standard Gibbs energy change is ($R=8.314$)', -2.303 * 8.314 * .298 * log10(2e17), kJ, [98.7, -42.9, -9.87], '@geq', r'$\Delta G^\circ=-2.303RT\log K_p$', [r'$\log(2\times10^{17})=17.301$', r'$\Delta G^\circ=-2.303\times8.314\times298\times17.301$', r'$\Delta G^\circ=-98719\ \text{J}\approx-98.7$ kJ'])
# ── more dated PYQs and practice sets ──
def rv(cd, mol, T, V1, V2, u='L'):
    cp = V2 < V1; L = log10(V2 / V1); v = -2.303 * mol * 8.314 * T * L / 1000
    C.num('work', cd, f'{mol} mol of an ideal gas is {"compressed" if cp else "expanded"} isothermally and reversibly from {V1} {u} to {V2} {u} at {T} K. The work done is ($R=8.314$)', v, kJ, [-v, v / 2.303, v * 2], '@rev', r'$W_{max}=-2.303\,nRT\log\dfrac{V_2}{V_1}$', [rf'$\log\dfrac{{{V2}}}{{{V1}}}={n(L, 4)}$', rf'$W=-2.303\times{mol}\times8.314\times{T}\times({n(L, 4)})$', rf'$W={n(v * 1000, 4)}\ \text{{J}}={n(v)}$ kJ'], 'Compression gives positive W, expansion gives negative W.')
for a in [('250420E', 1, 300, 12, 6, 'dm³'), ('240511E', 2, 300, 40, 20), ('240510M', 2, 300, 20, 40), ('P', 1, 298, 5, 50), ('P', 3, 300, 10, 30), ('P', .5, 300, 4, 20), ('P', 2, 350, 30, 10), ('P', 1, 273, 2, 22.4), ('P', 4, 298, 8, 24), ('P', 1.5, 320, 25, 5)]: rv(*a)
def pq(cd, P, V1, V2, u):
    pv(cd, f'An ideal gas {"expands" if V2 > V1 else "is compressed"} from {V1} dm³ to {V2} dm³ against a constant external pressure of {P} {u}. The work done is (1 dm³ {u} = {101.3 if u == "atm" else 100} J)', P, V1, V2, u)
for a in [('240511M', 1.5, 5, 10, 'bar'), ('240504E', 1, 3, 15, 'bar'), ('240509M', 1.9, .3, 2.5, 'bar'), ('P', 2, 4, 9, 'bar'), ('P', 1, 10, 25, 'atm'), ('P', 3, 12, 7, 'bar'), ('P', 2.5, 1, 5, 'atm'), ('P', 4, 20, 14, 'bar'), ('P', .5, 2, 22, 'atm')]: pq(*a)
def pext(cd, V1, V2, W):
    v = W / 100 / (V2 - V1); C.num('work', cd, f'A gas expands from {V1} L to {V2} L against a constant external pressure and does {W} J of work. The external pressure is (1 L bar = 100 J)', v, r'\text{bar}', [W / (V2 - V1), v * 2, v / 2], '@pv', r'$P_{ext}=\dfrac{-W}{\Delta V}$', [f'$\\Delta V={V2}-{V1}={n(V2 - V1)}$ L', rf'$W=-{W}\ \text{{J}}=-{n(W / 100)}$ L bar', rf'$P_{{ext}}=\dfrac{{{n(W / 100)}}}{{{n(V2 - V1)}}}={n(v)}$ bar'], 'Convert joule to L bar by dividing by 100.')
pext('250420M', 15, 20, 600); pext('240515E', 2.5, 4.5, 500); pext('P', 4, 10, 1200); pext('P', 1, 6, 750)
for cd, dV, P in [('240502M', 200, 2e5), ('P', 500, 1e5), ('P', 50, 4e5)]:
    v = -P * dV * 1e-6; C.num('work', cd, rf'A gas expands by {dV} cm³ against a constant pressure of ${n(P)}\ \text{{N m}}^{{-2}}$. The work done is', v, J, [-v, v * 1000, v / 10], '@pv', r'$W=-P_{ext}\Delta V$', [rf'$\Delta V={dV}\ \text{{cm}}^3={dV}\times10^{{-6}}\ \text{{m}}^3$', rf'$W=-{n(P)}\times{n(dV * 1e-6)}={n(v)}$ J'], '1 cm³ = $10^{-6}$ m³.')
def gw(cd, eq, p, r_, T):
    d = p - r_; v = -d * 8.314 * T / 1000; C.num('work', cd, f'The work done in the reaction {eq} at {T} K and constant pressure is ($R=8.314$)', v, kJ, [-v, v * 2, v / 2] if d else [2.49, -2.49, 4.99], '@gaswork', r'$W=-\Delta n_gRT$', [rf'$\Delta n_g={p}-{r_}={d}$', rf'$W=-({d})\times8.314\times{T}={n(v * 1000, 4)}$ J $={n(v)}$ kJ'], 'Count only gases.')
gw('250421M', '{4SO2(g) + 2O2(g) -> 4SO3(g)}', 4, 6, 300); gw('230513M', '{4HCl(g) + O2(g) -> 2Cl2(g) + 2H2O(g)}', 4, 5, 300)
for a in [('{2CO(g) + O2(g) -> 2CO2(g)}', 2, 3, 298), ('{CaCO3(s) -> CaO(s) + CO2(g)}', 1, 0, 1000), ('{N2(g) + 3H2(g) -> 2NH3(g)}', 2, 4, 300), ('{2H2O2(l) -> 2H2O(l) + O2(g)}', 1, 0, 298), ('{PCl5(g) -> PCl3(g) + Cl2(g)}', 2, 1, 500)]: gw('P', *a)
WZ = {'zero': {'{H2(g) + I2(g) -> 2HI(g)}': '$\\Delta n_g=2-2=0$, no work', '{H2(g) + Cl2(g) -> 2HCl(g)}': '$\\Delta n_g=2-2=0$, no work', '{N2(g) + O2(g) -> 2NO(g)}': '$\\Delta n_g=2-2=0$, no work'}, 'x': {'{N2(g) + 3H2(g) -> 2NH3(g)}': '$\\Delta n_g=2-4=-2$', '{2SO2(g) + O2(g) -> 2SO3(g)}': '$\\Delta n_g=2-3=-1$', '{PCl5(g) -> PCl3(g) + Cl2(g)}': '$\\Delta n_g=2-1=+1$', '{CaCO3(s) -> CaO(s) + CO2(g)}': '$\\Delta n_g=1-0=+1$'}}
C.pick('work', 'Which reaction involves zero pressure–volume work at constant temperature and pressure?', WZ, 'zero', '@gaswork', codes='250419M', extra=2)
# first law
def fq(cd, q_, w_, u='kJ'):
    v = q_ + w_; U = kJ if u == 'kJ' else J; fl(cd, f'A system {"absorbs" if q_ > 0 else "releases"} {abs(q_)} {u} of heat and {"does " + str(abs(w_)) + " " + u + " of work" if w_ < 0 else "has " + str(w_) + " " + u + " of work done on it"}. The change in internal energy is', q_, w_, U, 'Heat ' + ('absorbed' if q_ > 0 else 'released'), 'Work done ' + ('by' if w_ < 0 else 'on') + ' the system')
for a in [('250421E', 10, -25), ('250419M', -10, 20), ('240516E', 40, -8, 'J'), ('240515E', -2, -15), ('240509M', -300, -150, 'J'), ('240502M', 605, -380, 'J'), ('P', 75, -30), ('P', -45, 60), ('P', 120, 35, 'J'), ('P', -500, -200, 'J'), ('P', 18, -26), ('P', -12, 9)]: fq(*a)
def fe(cd, q_, P, V1, V2):
    w = -P * (V2 - V1) * 100; v = q_ + w; C.num('firstlaw', cd, f'An ideal gas absorbs {q_} J of heat and expands from {V1} L to {V2} L against a constant pressure of {P} bar. ΔU is (1 L bar = 100 J)', v, J, [q_ - w, q_ + w / 100, -v], '@first', r'$\Delta U=q-P_{ext}\Delta V$', [rf'$W=-{P}\times({V2}-{V1})={n(w / 100)}$ L bar $={n(w)}$ J', f'$q=+{q_}$ J', f'$\\Delta U={q_}{n(w)}={n(v)}$ J'], 'Change L bar to J before adding.')
for a in [('240511M', 10000, 2, 5, 8), ('240510E', 800, 1, 10, 20), ('230513E', 210, 1, 3, 6), ('P', 1500, 2, 1, 5), ('P', 600, 1, 2, 10), ('P', 2400, 3, 2, 8)]: fe(*a)
C.num('firstlaw', '230512E', r'A gas absorbs 150 J of heat and expands by 300 cm³ against $2\times10^5\ \text{N m}^{-2}$. ΔU is', 90, J, [210, 150, -90], '@first', r'$\Delta U=q-P\Delta V$', [r'$W=-2\times10^5\times300\times10^{-6}=-60$ J', r'$\Delta U=150-60=90$ J'])
C.num('firstlaw', '240502E', '100 L of a gas absorbs 302.6 J of heat and expands to 200 L against 2 atm. ΔU is (1 L atm = 101.3 J)', 302.6 - 20260, J, [20562.6, 102.6, -200], '@first', r'$\Delta U=q-P_{ext}\Delta V$', [r'$W=-2\times100=-200$ L atm $=-20260$ J', r'$\Delta U=302.6-20260=-19957$ J'], sig=5)
# enthalpy
def rh(cd, q, terms, u=km):
    P_ = sum(a * b for a, b in terms[0]); R_ = sum(a * b for a, b in terms[1]); v = P_ - R_; f = lambda t: '+'.join(f'{a}({b})' for a, b in t)
    en(cd, q, v, '@form', F, [f'Products: ${f(terms[0])}={n(P_, 5)}$', f'Reactants: ${f(terms[1])}={n(R_, 5)}$', rf'$\Delta_rH={n(P_, 5)}-({n(R_, 5)})={n(v, 5)}$ kJ'], [P_ + R_, -v, v / 2], 'Products minus reactants, with each value multiplied by its coefficient.', u, 5)
rh('250420E', r'ΔH for {C2H4 + 3O2 -> 2CO2 + 2H2O(l)} is ($\Delta_fH$ in kJ mol⁻¹: {C2H4} = −52, {CO2} = −390, {H2O} = −286)', ([(2, -390), (2, -286)], [(1, -52), (3, 0)]))
rh('P', r'ΔH for {CH4 + 2O2 -> CO2 + 2H2O(l)} is ($\Delta_fH$ in kJ mol⁻¹: {CH4} = −75, {CO2} = −394, {H2O} = −286)', ([(1, -394), (2, -286)], [(1, -75), (2, 0)]))
rh('P', r'ΔH for {4NH3 + 5O2 -> 4NO + 6H2O(g)} is ($\Delta_fH$ in kJ mol⁻¹: {NH3} = −46, NO = +90, {H2O} = −242)', ([(4, 90), (6, -242)], [(4, -46), (5, 0)]))
rh('P', r'ΔH for {Fe2O3 + 3CO -> 2Fe + 3CO2} is ($\Delta_fH$ in kJ mol⁻¹: {Fe2O3} = −824, CO = −110, {CO2} = −394)', ([(2, 0), (3, -394)], [(1, -824), (3, -110)]))
rh('P', r'ΔH for {CaCO3 -> CaO + CO2} is ($\Delta_fH$ in kJ mol⁻¹: {CaCO3} = −1207, CaO = −635, {CO2} = −394)', ([(1, -635), (1, -394)], [(1, -1207)]))
rh('P', r'ΔH for {C2H5OH(l) + 3O2 -> 2CO2 + 3H2O(l)} is ($\Delta_fH$ in kJ mol⁻¹: {C2H5OH} = −278, {CO2} = −394, {H2O} = −286)', ([(2, -394), (3, -286)], [(1, -278), (3, 0)]))
en('250421M', r'{N2 + 3H2 -> 2NH3}, $\Delta_rH^\circ=-92.0$ kJ. The standard enthalpy of formation of {NH3} is', -46, 'Enthalpy of formation is for <b>one</b> mole of the compound.', r'$\Delta_fH=\dfrac{\Delta_rH}{\text{moles formed}}$', ['The equation forms 2 moles of {NH3}.', r'$\Delta_fH=\dfrac{-92.0}{2}=-46.0\ \text{kJ mol}^{-1}$'], [-92, 46, -184])
en('240509E', '{2H2(g) + O2(g) -> 2H2O(g)}, ΔH° = −573.2 kJ. The heat of decomposition of water per mole is', 286.6, 'Reversing an equation changes the sign of ΔH. Dividing the equation by 2 halves ΔH.', None, ['Reverse: {2H2O -> 2H2 + O2}, ΔH = +573.2 kJ', r'Per mole: $\dfrac{573.2}{2}=+286.6\ \text{kJ mol}^{-1}$'], [573.2, -286.6, -573.2])
en('240503E', '{C(g) + 4H(g) -> CH4(g)}, ΔH° = −1665 kJ. The C–H bond energy is', 416.25, 'Bond energy is the energy needed to break one mole of bonds. Making bonds releases the same energy.', r'$\dfrac{1665}{4}$', ['4 C–H bonds are formed and release 1665 kJ.', r'One mole of bonds: $\dfrac{1665}{4}=416.25\ \text{kJ mol}^{-1}$'], [1665, 832.5, 333], sig=5)
en('240502E', '{CH2=CH2 + H2 -> CH3-CH3}. Bond energies in kJ mol⁻¹: C–H 414, C–C 347, C=C 615, H–H 435. ΔH is', -125, 'Energy is absorbed to break bonds and released when bonds form.', r'$\Delta H=\sum\text{bonds broken}-\sum\text{bonds formed}$', ['Broken: C=C + H–H $=615+435=1050$', 'Formed: C–C + 2 C–H $=347+828=1175$', r'$\Delta H=1050-1175=-125$ kJ'], [125, -289, -539], 'It is broken − formed, the opposite order to formation enthalpies.', kJ)
C.add('enthalpy', '240503E', '{C + O2 -> CO2}, ΔH = Q; {C + 1/2 O2 -> CO}, ΔH = −x; {CO + 1/2 O2 -> CO2}, ΔH = −y. The value of Q is', '−(x + y)', ['x − y', 'y − x', 'x + y'], '@hess', None, ['Add the second and third equations: CO cancels.', 'The sum is {C + O2 -> CO2}, the first equation.', '$Q=-x-y=-(x+y)$'])
for cd, nm, W, M_, q_ in [('250420M', 'ethanol', 11.5, 46, 11.8), ('250419E', 'benzene', 13, 78, 5.1), ('P', 'water', 9, 18, 20.35), ('P', 'acetone', 14.5, 58, 7.5)]:
    v = q_ * M_ / W; en(cd, f'{q_} kJ of heat vaporises {W} g of {nm} (M = {M_}). Its molar enthalpy of vaporisation is', v, 'Enthalpy of vaporisation is for one mole, so find the moles vaporised.', r'$\Delta_{vap}H=\dfrac qn$', [rf'$n=\dfrac{{{W}}}{{{M_}}}={n(W / M_)}$ mol', rf'$\Delta_{{vap}}H=\dfrac{{{q_}}}{{{n(W / M_)}}}={n(v)}\ \text{{kJ mol}}^{{-1}}$'], [q_, v / 2, v * 2], sig=3)
def hu(cd, eq, p, r_, T, U=None, H_=None):
    d = p - r_; w = d * 8.314 * T / 1000; v = (U + w) if U is not None else (H_ - w); g_ = 'ΔU' if U is not None else 'ΔH'; a_ = 'ΔH' if U is not None else 'ΔU'
    C.num('enthalpy', cd, f'For {eq} at {T} K, {g_} = {n(U if U is not None else H_, 6)} kJ. {a_} is ($R=8.314$)', v, kJ, [(U - w) if U is not None else (H_ + w), U if U is not None else H_, v + 2 * w], '@hu', r'$\Delta H=\Delta U+\Delta n_gRT$', [rf'$\Delta n_g={p}-{r_}={d:g}$ (gases only)', rf'$\Delta n_gRT={d:g}\times8.314\times10^{{-3}}\times{T}={n(w)}$ kJ', f'{a_} $={n(v, 6)}$ kJ'], 'Use R in kJ: $8.314\\times10^{-3}$.', 6)
hu('230514M', '{NH2CN(s) + 3/2 O2(g) -> N2(g) + CO2(g) + H2O(l)}', 2, 1.5, 298, U=-740.5); hu('P', '{N2(g) + 3H2(g) -> 2NH3(g)}', 2, 4, 298, H_=-92.4); hu('P', '{C(s) + 1/2 O2(g) -> CO(g)}', 1, .5, 298, H_=-110.5); hu('P', '{2SO2(g) + O2(g) -> 2SO3(g)}', 2, 3, 300, U=-195); hu('P', '{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)}', 1, 3, 298, H_=-890.3)
C.add('enthalpy', '240509M', 'For {C3H8(g) + 5O2(g) -> 3CO2(g) + 4H2O(l)} at constant temperature, ΔH − ΔU is', '−3RT', ['+3RT', '−RT', '+RT'], '@hu', r'$\Delta H-\Delta U=\Delta n_gRT$', ['Gaseous products: 3 ({CO2}). Water is a liquid.', 'Gaseous reactants: 1 + 5 = 6', r'$\Delta n_g=3-6=-3$, so the difference is −3RT.'])
PH = {'endothermic': {'Melting of ice': 'absorbs heat', 'Boiling of water': 'absorbs heat', 'Sublimation of iodine': 'absorbs heat', 'Decomposition of {CaCO3}': 'absorbs heat'}, 'exothermic': {'Freezing of water': 'releases heat', 'Condensation of steam': 'releases heat', 'Combustion of petrol': 'releases heat', 'Neutralisation of HCl by NaOH': 'releases heat'}}
for t in PH: C.pick('enthalpy', f'Which of the following is an {t} process?', PH, t, '@phase', extra=4)
# basics
EX = {'extensive': {'Volume': 'doubles when the amount doubles', 'Internal energy': 'doubles when the amount doubles', 'Entropy': 'doubles when the amount doubles', 'Heat capacity': 'doubles when the amount doubles', 'Gibbs energy': 'doubles when the amount doubles'}, 'intensive': {'Density': 'same for any amount', 'Temperature': 'same for any amount', 'Boiling point': 'same for any amount', 'Molar heat capacity': 'per mole, so same for any amount', 'Surface tension': 'same for any amount', 'Viscosity': 'same for any amount'}}
C.pick('basics', 'Identify the intensive property.', EX, 'intensive', '@ext', codes='250421E', extra=4); C.pick('basics', 'Identify the extensive property.', EX, 'extensive', '@ext', codes='240502M', extra=3)
SF = {'state': {'Enthalpy': 'depends only on the state', 'Pressure': 'depends only on the state', 'Entropy': 'depends only on the state', 'Internal energy': 'depends only on the state'}, 'path': {'Work': 'depends on the path', 'Heat': 'depends on the path'}}
C.pick('basics', 'Which of the following is a path function?', SF, 'path', '@state', codes='230514E', extra=1)
IZ = {'Isothermal': 'temperature', 'Isobaric': 'pressure', 'Isochoric': 'volume', 'Adiabatic': 'heat content exchanged (q = 0)'}
C.ask('basics', '@ process: which quantity does not change (or is zero)?', {k: (v, f'{k}: the prefix tells the fixed quantity. > It is {v}.') for k, v in IZ.items()}, 'Each process is named after the quantity that stays constant.')
C.add('basics', '240511E', 'In which process does the volume of the system remain constant?', 'Isochoric', ['Isobaric', 'Isothermal', 'Adiabatic'], 'Each process is named after the quantity that stays constant.', None, ['“chor” means volume. Isochoric: ΔV = 0, so W = 0 and $q_v=\\Delta U$.'])
C.add('work', '240509E', '10 g each of {NH3}, {N2}, {Cl2} and {H2S} expand isothermally and reversibly between the same volumes at the same temperature. Which does the maximum work?', '{NH3}', ['{N2}', '{Cl2}', '{H2S}'], '@rev', r'$W=-2.303\,nRT\log\dfrac{V_2}{V_1}$', ['T, $V_1$ and $V_2$ are the same, so work depends only on moles n.', 'For equal mass, n is largest for the smallest molar mass.', 'M: {NH3} 17, {N2} 28, {H2S} 34, {Cl2} 71. So {NH3}.'])
C.add('work', '230512E', 'Equal masses of {H2}, {N2}, {Cl2} and {O2} at 300 K expand isothermally and reversibly between the same volumes. Which does the maximum work?', '{H2}', ['{N2}', '{Cl2}', '{O2}'], '@rev', r'$W=-2.303\,nRT\log\dfrac{V_2}{V_1}$', ['Work is proportional to the number of moles.', 'Equal masses: moles = m/M. {H2} has M = 2, the smallest, so it has the most moles.'])
# entropy and gibbs
def st(cd, H_, S_):
    s = -H_ * 1000 / 298; v = s + S_; C.num('entropy', cd, f'For a reaction at 298 K, ΔH = {H_} kJ and ΔS = {S_} J K⁻¹. $\\Delta S_{{total}}$ is', v, r'\text{J K}^{-1}', [s, s - S_, -v], '@surr', r'$\Delta S_{total}=\Delta S_{sys}-\dfrac{\Delta H}{T}$', [rf'$\Delta S_{{surr}}=-\dfrac{{({n(H_ * 1000, 6)})}}{{298}}={n(s, 4)}\ \text{{J K}}^{{-1}}$', rf'$\Delta S_{{total}}={S_}+({n(s, 4)})={n(v, 4)}\ \text{{J K}}^{{-1}}$', 'Positive: spontaneous.' if v > 0 else 'Negative: non-spontaneous.'], sig=4)
for a in [('250419M', -208.6, -36), ('P', -100, -150), ('P', 50, 120), ('P', -286, -163), ('P', 30, 200)]: st(*a)
for cd, H_, T, q in [('250419E', -525, 300, '2 mol of {H2} and 1 mol of {O2} form 2 mol of {H2O(l)} and release 525 kJ at 300 K. The entropy change of the surroundings is'), ('230514M', 7, 300, 'For {H2O(s) -> H2O(l)}, ΔH = +7 kJ mol⁻¹ at 300 K. The entropy change of the surroundings is'), ('P', -89.4, 298, 'A reaction releases 89.4 kJ of heat at 298 K. The entropy change of the surroundings is')]:
    v = -H_ * 1000 / T; C.num('entropy', cd, q, v, r'\text{J K}^{-1}', [-v, v / 1000, v * 2], '@surr', r'$\Delta S_{surr}=-\dfrac{\Delta H}{T}$', [f'ΔH $={n(H_ * 1000, 6)}$ J', rf'$\Delta S_{{surr}}=-\dfrac{{({n(H_ * 1000, 6)})}}{{{T}}}={n(v, 4)}\ \text{{J K}}^{{-1}}$'], sig=4)
for cd, H_, S_, nm in [('240516M', 30, 75, 'a liquid'), ('P', 40.8, 109.4, 'water'), ('P', 29, 85, 'a solvent')]:
    v = H_ * 1000 / S_; C.num('entropy', cd, f'For {nm}, $\\Delta_{{vap}}H={H_}$ kJ mol⁻¹ and $\\Delta_{{vap}}S={S_}$ J K⁻¹ mol⁻¹. Its boiling point at 1 atm is', v, r'\text{K}', [v / 2, v - 273, v + 27], 'At the boiling point liquid and vapour are in equilibrium, so ΔG = 0.', r'$T_b=\dfrac{\Delta_{vap}H}{\Delta_{vap}S}$', [rf'$T_b=\dfrac{{{n(H_ * 1000, 6)}}}{{{S_}}}={n(v)}$ K'])
C.num('entropy', 'P', 'The heat of fusion of ice is 80 cal g⁻¹. The entropy change when 1 g of ice melts at 0 °C is', 80 / 273, r'\text{cal K}^{-1}\text{g}^{-1}', [3.41, 80, .586], 'At a phase change the system is at equilibrium, so entropy change = heat ÷ kelvin temperature.', r'$\Delta S=\dfrac{q}{T}$', ['$T=0+273=273$ K', r'$\Delta S=\dfrac{80}{273}=0.293$ (per kelvin per gram)'])
SN = {'increase': {'Melting of ice': 'solid to liquid, S increases', 'Dissolving sugar in water': 'particles spread out, S increases', '{2H2O2(l) -> 2H2O(l) + O2(g)}': 'gas is formed, S increases', '{N2O4(g) -> 2NO2(g)}': '1 mole gas to 2 moles, S increases'}, 'decrease': {'Freezing of water': 'liquid to solid, S decreases', 'Condensation of steam': 'gas to liquid, S decreases', '{2H2(g) + O2(g) -> 2H2O(l)}': 'gas is used up, S decreases', '{N2(g) + 3H2(g) -> 2NH3(g)}': '4 moles gas to 2 moles, S decreases', '{NH3(g) + HCl(g) -> NH4Cl(s)}': 'gases to solid, S decreases'}}
C.pick('entropy', 'In which process does the entropy of the system decrease?', SN, 'decrease', '@ent', codes='250420E 250419E', extra=3); C.pick('entropy', 'In which process does the entropy of the system increase?', SN, 'increase', '@ent', codes='240510M', extra=3)
def gb(cd, H_, S_, T):
    v = H_ - T * S_ / 1000; C.num('gibbs', cd, f'ΔH = {n(H_, 5)} kJ and ΔS = {S_} J K⁻¹ for a reaction. ΔG at {T} K is', v, kJ, [H_ + T * S_ / 1000, -v, H_ - T * S_], '@gibbs', r'$\Delta G=\Delta H-T\Delta S$', [rf'$\Delta S={n(S_ / 1000)}\ \text{{kJ K}}^{{-1}}$', rf'$T\Delta S={T}\times({n(S_ / 1000)})={n(T * S_ / 1000, 4)}$ kJ', rf'$\Delta G={n(H_, 5)}-({n(T * S_ / 1000, 4)})={n(v)}$ kJ. ' + ('Spontaneous.' if v < 0 else 'Non-spontaneous.')], 'Change ΔS to kJ first.')
for a in [('240515M', 57.44, 176, 300), ('240503M', 31.4, 32, 1273), ('P', -92, -199, 298), ('P', 178, 161, 298), ('P', 178, 161, 1200), ('P', -40, 85, 300), ('P', 25, 100, 200)]: gb(*a)
for cd, H_, S_ in [('230514E', -84.2, -200), ('P', 178, 161), ('P', -92, -199), ('P', 30, 105), ('P', 57.4, 176)]:
    v = H_ * 1000 / S_; C.num('gibbs', cd, f'A reaction has ΔH = {H_} kJ and ΔS = {S_} J K⁻¹. The temperature at which it reaches equilibrium ({"highest temperature for spontaneity" if H_ < 0 else "above which it is spontaneous"}) is', v, r'\text{K}', [v - 273, v / 2, v + 100], '@gibbs', r'$T=\dfrac{\Delta H}{\Delta S}$', ['At equilibrium ΔG = 0, so ΔH = TΔS.', rf'$T=\dfrac{{{n(H_ * 1000, 6)}}}{{{S_}}}={n(v)}$ K'], 'Both must be in joule.')
def kg(cd, K_):
    v = -5.706 * log10(K_); C.num('gibbs', cd, rf'The equilibrium constant of a reaction at 298 K is ${n(K_, 4)}$. ΔG° is ($R=8.314$)', v, kJ, [-v, v / 2.303, v / 10], '@geq', r'$\Delta G^\circ=-2.303RT\log K$', [r'$2.303RT=2.303\times8.314\times298=5706$ J', rf'$\log({n(K_, 4)})={n(log10(K_), 4)}$', rf'$\Delta G^\circ=-5.706\times{n(log10(K_), 4)}={n(v)}$ kJ'])
kg('240510E', 3.356e17)
for K_ in (100, 1e5, 2e3, 1e-4, 5e8): kg('P', K_)
# ── end of sets ──
C.bank('Chemical Thermodynamics', {'Work in expansion': ('work', '@rev'), 'Spontaneity': ('gibbs', '@gibbs'), 'Enthalpy and internal energy': ('enthalpy', '@hu'), 'Properties of systems': ('basics', '@ext'), 'Gibbs energy and equilibrium': ('gibbs', '@geq'), 'Entropy change': ('entropy', 'At a phase change the system is at equilibrium, so entropy change = heat ÷ kelvin temperature.'),
       'State and path functions': ('basics', '@state'), 'Thermodynamic processes': ('basics', '@first'), 'Extensive and intensive properties': ('basics', '@ext'), "Hess's law": ('enthalpy', '@hess'), 'Work in thermodynamic processes': ('work', '@pv'), 'Internal energy': ('firstlaw', 'Internal energy is the total energy stored in a system, including the kinetic energy of its molecules.')})
C.write()
