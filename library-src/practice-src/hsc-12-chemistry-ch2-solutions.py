#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 2 – Solutions (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem12 import Chapter, n
C = Chapter('hsc-12-chemistry-ch2-solutions', 'Solutions')
C.dsl(r"""
K type :: Name a solution as “solute in solvent”. The solvent decides the physical state of the solution.
K henry :: Henry's law: at constant temperature, the solubility of a gas in a liquid is directly proportional to the pressure of that gas above the solution.
K raoult :: Raoult's law: the vapour pressure of a solvent above a solution equals its mole fraction multiplied by the vapour pressure of the pure solvent. A non-volatile solute lowers the vapour pressure.
K dev :: Compare the new A–B attraction with the old A–A and B–B attractions. Weaker → molecules escape easily → positive deviation. Stronger → negative deviation. Equal → ideal.
K coll :: Colligative properties depend only on the number of solute particles, not on what the particles are.
K rlvp :: Relative lowering of vapour pressure equals the mole fraction of the solute.
K tb :: A non-volatile solute lowers the vapour pressure, so the solution must be heated more before it boils. The rise in boiling point is proportional to molality.
K tf :: A solute lowers the freezing point of the solvent. The depression is proportional to molality.
K osm :: Osmotic pressure is the extra pressure needed to stop solvent flowing into the solution through a semipermeable membrane. It follows an equation like the gas equation. Always use kelvin.
K iso :: Isotonic solutions have equal osmotic pressure. At the same temperature this means equal molar concentration of particles.
K vh :: An electrolyte breaks into ions, so there are more particles than you dissolved. The van't Hoff factor $i$ corrects for this: $i$ = particles after dissociation ÷ formula units dissolved.
K effect :: For the same molality, the solution with more particles ($i\times m$ larger) has higher $\Delta T_b$, $\Delta T_f$ and $\pi$, and lower vapour pressure and freezing point.
K temp :: How solubility of a solid changes with temperature depends on whether dissolving absorbs heat (solubility rises) or releases heat (solubility falls).

# types | Types of Solutions, Solubility & Henry's Law
N <h4>Types of solutions</h4><table><tr><th>Solute in solvent</th><th>Example</th></tr><tr><td>Solid in liquid</td><td>Sea water, sugar in water</td></tr><tr><td>Solid in solid</td><td>Alloys: brass, bronze</td></tr><tr><td>Solid in gas</td><td>Iodine in air</td></tr><tr><td>Liquid in liquid</td><td>Gasoline, ethanol in water</td></tr><tr><td>Liquid in solid</td><td>Amalgam (Hg in Na)</td></tr><tr><td>Liquid in gas</td><td>Chloroform in {N2}</td></tr><tr><td>Gas in liquid</td><td>Soda water, {O2} in water</td></tr><tr><td>Gas in solid</td><td>{H2} in palladium</td></tr><tr><td>Gas in gas</td><td>Air</td></tr></table>
N <h4>Solubility</h4><p>Solubility of a <b>gas</b> falls when temperature rises and rises when pressure rises (Henry's law). Pressure has almost no effect on solids and liquids.</p>
F Henry's law :: S=K_H\,P
F Two pressures, same gas :: \dfrac{S_1}{S_2}=\dfrac{P_1}{P_2}
F Pressure units :: 1\ \text{atm}=1.013\ \text{bar}=760\ \text{mmHg}
M Look at the unit of $K_H$ (bar⁻¹ or atm⁻¹). Convert the pressure to that same unit first.
M Multiply $K_H$ by the pressure of <b>that gas</b> (its partial pressure).
T If the question gives the solubility at one pressure and asks at another, use the ratio. You do not need $K_H$.
Q Y2025 | What type of solution is hydrogen in palladium?
= Gas in solid
- Solid in gas || Gas in liquid || Solid in solid
c @type
> Hydrogen is a gas and it is the substance being dissolved: solute = gas.
> Palladium is a solid metal that absorbs it: solvent = solid.
> So it is a gas-in-solid solution.
Q 260411E | Which of the following is a solution of a solid solute in a liquid solvent?
= Sea water
- Gasoline || Brass || Carbonated water
c @type
> Gasoline = liquid in liquid. Brass = solid in solid. Carbonated water = gas ({CO2}) in liquid.
> Sea water has salts (solids) dissolved in water (liquid).
Q 260520M | On raising the temperature of water, which of the following salts shows a large increase in solubility?
= {NaNO3}
- NaCl || {Na2SO4} (above 32 °C) || All show the same change
c @temp
> NaCl: solubility hardly changes with temperature.
> {Na2SO4}: solubility rises up to about 32 °C and then falls.
> {NaNO3}: dissolving absorbs a good amount of heat, so its solubility rises sharply with temperature.

# raoult | Raoult's Law, Ideal & Non-ideal Solutions
N <h4>Raoult's law</h4><p>For two volatile liquids, $P=P_1^0x_1+P_2^0x_2$. If the solute is non-volatile, only the solvent gives vapour: $P=P_1^0x_1$.</p>
N <h4>Ideal and non-ideal</h4><table><tr><th></th><th>Ideal</th><th>Positive deviation</th><th>Negative deviation</th></tr><tr><td>A–B attraction</td><td>Equal</td><td>Weaker</td><td>Stronger</td></tr><tr><td>$\Delta_{mix}H$</td><td>0</td><td>&gt; 0</td><td>&lt; 0</td></tr><tr><td>$\Delta_{mix}V$</td><td>0</td><td>&gt; 0</td><td>&lt; 0</td></tr><tr><td>Example</td><td>Benzene + toluene</td><td>Ethanol + acetone, {CS2} + acetone</td><td>Phenol + aniline, chloroform + acetone</td></tr></table>
F Raoult's law :: P_1=P_1^0\,x_1
F Two volatile liquids :: P=P_2^0+(P_1^0-P_2^0)x_1
F Relative lowering :: \dfrac{P_1^0-P_1}{P_1^0}=x_2\approx\dfrac{W_2M_1}{M_2W_1}
M Find the mole fraction of the <b>solvent</b> for vapour pressure, or of the <b>solute</b> for relative lowering.
M $x_1+x_2=1$, so one gives the other.
M For molar mass, use $M_2=\dfrac{W_2M_1}{W_1}\times\dfrac{1}{\text{relative lowering}}$ (dilute solution).
T Subscript 1 = solvent, 2 = solute, all through this chapter. $M_1$ of water = 18.
Q 260416M | The vapour pressure of a solvent falls by 20% when a non-volatile solute is added. The mole fraction of the solvent is
= 0.8
- 0.2 || 0.4 || 0.6
c @rlvp
f $\dfrac{P_1^0-P_1}{P_1^0}=x_2$
> A fall of 20% means relative lowering $=\dfrac{20}{100}=0.2$.
> So mole fraction of solute $x_2=0.2$.
> Mole fraction of solvent $x_1=1-x_2=1-0.2=0.8$.
! 0.2 is for the solute. The question asks for the solvent.
Q P | At a certain temperature the vapour pressures of pure A and B are 400 mmHg and 200 mmHg. The total vapour pressure of an ideal solution with mole fraction of A = 0.25 is
= 250 mmHg
- 300 mmHg || 350 mmHg || 600 mmHg
c In an ideal solution of two volatile liquids each one gives vapour in proportion to its own mole fraction.
f $P=P_A^0x_A+P_B^0x_B$
> $x_A=0.25$, so $x_B=1-0.25=0.75$.
> $P_A=400\times0.25=100$ mmHg and $P_B=200\times0.75=150$ mmHg.
> $P=100+150=250$ mmHg.

# boiling | Elevation of Boiling Point
N <p>Boiling happens when vapour pressure = outside pressure. A solute lowers the vapour pressure, so a higher temperature is needed. $\Delta T_b=T_b-T_b^0$ is always positive.</p><p>$K_b$ (molal elevation constant, ebullioscopic constant) depends only on the <b>solvent</b>. Unit: K kg mol⁻¹.</p>
F Elevation :: \Delta T_b=K_b\,m
F With masses in gram :: \Delta T_b=\dfrac{1000\,K_b\,W_2}{M_2\,W_1}
F Molar mass :: M_2=\dfrac{1000\,K_b\,W_2}{\Delta T_b\,W_1}
M Find $\Delta T_b$ (boiling point of solution − boiling point of solvent).
M Find molality: moles of solute ÷ <b>kilograms</b> of solvent.
M Use $\Delta T_b=K_bm$. To report the new boiling point, <b>add</b> $\Delta T_b$.
T A difference of 1 K equals a difference of 1 °C, so do not convert $\Delta T$.

# freezing | Depression of Freezing Point
N <p>At the freezing point the solid and the liquid have equal vapour pressure. A solute lowers the vapour pressure of the liquid, so the two become equal only at a lower temperature. $\Delta T_f=T_f^0-T_f$ is always positive.</p><p>$K_f$ is the cryoscopic constant. For water $K_f=1.86$ and $K_b=0.52$ K kg mol⁻¹.</p>
F Depression :: \Delta T_f=K_f\,m
F Molar mass :: M_2=\dfrac{1000\,K_f\,W_2}{\Delta T_f\,W_1}
F For electrolytes :: \Delta T_f=i\,K_f\,m
M Water freezes at 0 °C, so if a solution freezes at −0.6 °C then $\Delta T_f=0.6$ K.
M Find molality, then use $\Delta T_f=iK_fm$ (i = 1 for sugar, urea, glucose).
M To report the new freezing point, <b>subtract</b> $\Delta T_f$.
T Boiling point goes up, freezing point goes down. Same formula, only the constant changes.

# osmosis | Osmosis & Osmotic Pressure
N <p><b>Osmosis:</b> solvent flows through a semipermeable membrane from pure solvent (or dilute solution) to the more concentrated solution.</p><ul><li><b>Isotonic:</b> same osmotic pressure.</li><li><b>Hypertonic:</b> higher osmotic pressure than the other. <b>Hypotonic:</b> lower.</li><li><b>Reverse osmosis:</b> apply a pressure greater than $\pi$ and the solvent flows out. Used to purify sea water.</li></ul>
F Osmotic pressure :: \pi=MRT=\dfrac{W_2RT}{M_2V}
F Molar mass :: M_2=\dfrac{W_2RT}{\pi V}
F Isotonic, same T :: \dfrac{W_A}{M_AV_A}=\dfrac{W_B}{M_BV_B}
F Change of temperature :: \dfrac{\pi_1}{\pi_2}=\dfrac{T_1}{T_2}
M Convert temperature to kelvin and volume to dm³ (litre).
M With $\pi$ in atm use $R=0.0821$ dm³ atm K⁻¹ mol⁻¹.
M Write the formula for the unknown, then substitute.
T For isotonic questions the easy path is: equal molarity. A 5% solution means 50 g per dm³.
Q 260419M | Which of the following pairs of solutions is isotonic at the same temperature?
= 0.1 M urea and 0.1 M glucose
- 0.1 M urea and 0.1 M NaCl || 0.1 M glucose and 0.1 M {CaCl2} || 0.1 M NaCl and 0.1 M {AlCl3}
c @iso
f $\pi=iMRT$
> Same temperature, so only $i\times M$ has to match.
> Urea and glucose do not dissociate ($i=1$), so $iM$ = 0.1 and 0.1: equal.
> NaCl has $i=2$, {CaCl2} has $i=3$ and {AlCl3} has $i=4$, so the other pairs are 0.1/0.2, 0.1/0.3 and 0.2/0.4.
Q 260520M | A glucose solution is isotonic with 0.1 M NaCl (completely dissociated) at the same temperature. The mass of glucose (M = 180) in 1 dm³ of the solution is
= 36 g
- 18 g || 9 g || 54 g
c @iso
f $i_1M_1=i_2M_2$
> NaCl → {Na+ + Cl-}, so $i=2$ and its particle concentration is $2\times0.1=0.2$ M.
> Glucose does not dissociate ($i=1$), so its molarity must be 0.2 M.
> Mass in 1 dm³ $=0.2\times180=36$ g.
! Taking i = 1 for NaCl gives 18 g.
Q 260418M | Which statement about 0.2 M urea and 0.2 M sucrose solutions at the same temperature is correct?
= They have the same osmotic pressure
- Sucrose solution has the higher osmotic pressure || Urea solution has the higher osmotic pressure || Solvent flows from urea to sucrose solution
c @coll
f $\pi=MRT$
> Both are non-electrolytes, so $i=1$ for each.
> Both have M = 0.2 and the same T, so $\pi$ is equal: they are isotonic.
> The heavier sucrose molecule makes no difference, because only the number of particles counts. No net flow of solvent occurs.

# vanthoff | van't Hoff Factor & Abnormal Molar Mass
N <h4>Meaning of i</h4><ul><li>No dissociation (urea, glucose, sucrose): $i=1$</li><li>Full dissociation: $i$ = number of ions. NaCl, KCl 2; {BaCl2}, {K2SO4} 3; {AlCl3}, {K3[Fe(CN)6]} 4; {K4[Fe(CN)6]}, {Al2(SO4)3} 5</li><li>Association (benzoic acid or acetic acid in benzene forms dimers): $i<1$, about 0.5</li></ul>
N <h4>Partial dissociation</h4><p>If one formula unit gives $n$ ions and the degree of dissociation is $\alpha$, then $i=1+(n-1)\alpha$.</p>
F Definition :: i=\dfrac{\text{observed colligative property}}{\text{theoretical value}}=\dfrac{\text{theoretical molar mass}}{\text{observed molar mass}}
F Degree of dissociation :: \alpha=\dfrac{i-1}{n-1}
F Modified formulas :: \Delta T=iKm,\quad\pi=iMRT
M Count the ions n from one formula unit.
M Find i: from the observed value ÷ calculated value, or from $i=1+(n-1)\alpha$.
M Use i in the colligative formula, or find $\alpha$ from it.
T Inside a complex ion nothing breaks: {K4[Fe(CN)6]} gives 4 {K+} + 1 complex ion = 5, not 11.
Q 260519M | Equimolar aqueous solutions of the following are prepared (complete dissociation). Which one shows the maximum elevation in boiling point?
= {AlCl3}
- KCl || {MgCl2} || Glucose
c @effect
f $\Delta T_b=i\,K_b\,m$
> $K_b$ and m are the same for all, so compare only $i$.
> Glucose $i=1$; KCl $i=2$; {MgCl2} $i=3$; {AlCl3} → {Al^3+ + 3Cl-}, $i=4$.
> Largest $i$ gives the largest elevation: {AlCl3}.
Q 260413M | Which 0.1 M aqueous solution has the highest vapour pressure at 300 K?
= Urea
- NaCl || {Na2SO4} || {K3[Fe(CN)6]}
c @effect
> More particles → more lowering of vapour pressure → lower vapour pressure.
> $i$ values: urea 1, NaCl 2, {Na2SO4} 3, {K3[Fe(CN)6]} 4.
> Urea has the fewest particles, so the vapour pressure is lowered least and stays highest.
! Highest vapour pressure needs the <b>smallest</b> i, not the largest.
Q 260419E | Which 0.1 m aqueous solution shows the least depression in freezing point (complete dissociation)?
= Sucrose
- KCl || {CaCl2} || {Al2(SO4)3}
c @effect
f $\Delta T_f=i\,K_f\,m$
> $K_f$ and m are equal, so $\Delta T_f$ depends only on $i$.
> Sucrose 1, KCl 2, {CaCl2} 3, {Al2(SO4)3} 5.
> The smallest $i$ is for sucrose, so it has the least depression.
Q 260415M | For which solute is the ratio of theoretical molar mass to observed molar mass equal to 3 (complete dissociation)?
= {BaCl2}
- KCl || {AlCl3} || Urea
c @vh
f $i=\dfrac{\text{theoretical molar mass}}{\text{observed molar mass}}$
> The given ratio is the van't Hoff factor, so $i=3$: one formula unit must give 3 ions.
> {BaCl2 -> Ba^2+ + 2Cl-} gives 3 ions. KCl gives 2, {AlCl3} gives 4, urea gives none ($i=1$).
""")
g = r'\text{g mol}^{-1}'; K = r'\text{K}'
# Henry
def henry(codes, q, S, P, kh=None, S1=None, steps=None, unit=r'\text{mol dm}^{-3}', c=()): C.num('types', codes, q, S, unit, c, '@henry', '$S=K_HP$' if kh else r'$S_2=S_1\times\dfrac{P_2}{P_1}$', steps)
P = 130 / 760 * 1.013
henry('260519E', 'Calculate the solubility of a gas R–X in water at 25 °C and 130 mmHg. ($K_H=0.160\\ \\text{mol dm}^{-3}\\text{bar}^{-1}$)', .16 * P, P, .16, c=[.16 * 130, .16 / P, .16 * 130 / 1000],
      steps=[r'$K_H$ is per bar, so change the pressure to bar.', rf'$P=\dfrac{{130}}{{760}}\times1.013={n(P)}$ bar', rf'$S=0.160\times{n(P)}={n(.16 * P)}\ \text{{mol dm}}^{{-3}}$'])
henry('260514M', 'What is the solubility of a gas in water at 152 mmHg and 300 K? ($K_H=0.16\\ \\text{mol dm}^{-3}\\text{atm}^{-1}$)', .032, .2, .16, c=[.8, .16, .064],
      steps=[r'$K_H$ is per atm: $P=\dfrac{152}{760}=0.2$ atm', r'$S=0.16\times0.2=0.032\ \text{mol dm}^{-3}$'])
henry('260419E', 'The Henry’s law constant of a gas at 25 °C is $3.0\\times10^{-2}\\ \\text{mol dm}^{-3}\\text{atm}^{-1}$. Its solubility at 3 atm is', .09, 3, .03, c=[.01, .03, .9], steps=['Pressure is already in atm, the unit of $K_H$.', r'$S=3.0\times10^{-2}\times3=9.0\times10^{-2}=0.09\ \text{mol dm}^{-3}$'])
henry('260411E', 'Calculate the concentration of a gas dissolved in water at 25 °C and 0.18 atm. ($K_H=0.15\\ \\text{mol dm}^{-3}\\text{atm}^{-1}$)', .027, .18, .15, c=[.833, 1.2, .27], steps=['Units match (atm and atm⁻¹).', r'$S=0.15\times0.18=0.027\ \text{mol dm}^{-3}$'])
for codes, p in [('260515E', .5), ('260411M', .7)]:
    henry(codes, f'The solubility of {{N2}} in water at 25 °C and 1 bar is $6.85\\times10^{{-4}}\\ \\text{{mol dm}}^{{-3}}$. Its solubility at a partial pressure of {n(p)} bar is', 6.85e-4 * p, p, None, c=[6.85e-4 / p, 6.85e-4, 6.85e-4 * p * p],
          steps=['Same gas, same temperature, so $K_H$ is the same and S is proportional to P.', rf'$S_2=6.85\times10^{{-4}}\times\dfrac{{{n(p)}}}{{1}}$', rf'$S_2={n(6.85e-4 * p)}\ \text{{mol dm}}^{{-3}}$. Lower pressure gives lower solubility, so the answer is sensible.'])
# RLVP
x = 136.8 / 342; x1 = (1000 / 18) / (1000 / 18 + x)
C.num('raoult', '260515M', 'Calculate the vapour pressure of a solution of 136.8 g sucrose (M = 342) in 1 kg water at 298 K. (vapour pressure of pure water = 18 mmHg)', 18 * x1, r'\text{mmHg}', [18 * (1 - x1), 18 * .95, 18.13], '@raoult', '$P_1=P_1^0x_1$',
      [r'Moles of sucrose $=\dfrac{136.8}{342}=0.4$', r'Moles of water $=\dfrac{1000}{18}=55.56$', r'Mole fraction of water $x_1=\dfrac{55.56}{55.56+0.4}=0.9929$', r'$P_1=18\times0.9929=17.87$ mmHg'], 'Vapour pressure of the solution must be a little <b>less</b> than that of pure water, never more.', sig=4)
C.num('raoult', '260413E', 'The mole fraction of water in a sucrose solution is 0.9964. If the vapour pressure of pure water at 298 K is 18 mmHg, the vapour pressure of the solution is', 18 * .9964, r'\text{mmHg}', [18 * .0036, 18 / .9964, 17.5], '@raoult', '$P_1=P_1^0x_1$', ['Mole fraction of the <b>solvent</b> is given, so use Raoult’s law directly.', r'$P_1=18\times0.9964=17.94$ mmHg'], sig=4)
C.num('raoult', '260513E', r'72 g of a non-volatile solute in 1000 g water gives a relative lowering of vapour pressure of $7.2\times10^{-3}$. The molar mass of the solute is', 180, g, [18, 90, 342], '@rlvp', r'$\dfrac{P_1^0-P_1}{P_1^0}=\dfrac{W_2M_1}{M_2W_1}$',
      [r'$W_2=72$ g, $W_1=1000$ g, $M_1=18$ (water).', r'$M_2=\dfrac{W_2M_1}{W_1\times\text{relative lowering}}=\dfrac{72\times18}{1000\times7.2\times10^{-3}}$', r'$M_2=\dfrac{1296}{7.2}=180\ \text{g mol}^{-1}$'])
C.num('raoult', '260417E', 'The relative lowering of vapour pressure of a solution of 6.4 g of a non-volatile solute in 100 g water is 0.016 at 300 K. Molar mass of the solute is', 72, g, [36, 180, 144], '@rlvp', r'$\dfrac{P_1^0-P_1}{P_1^0}=\dfrac{W_2M_1}{M_2W_1}$',
      ['$W_2=6.4$ g, $W_1=100$ g, $M_1=18$.', r'$M_2=\dfrac{6.4\times18}{100\times0.016}=\dfrac{115.2}{1.6}$', r'$M_2=72\ \text{g mol}^{-1}$'], 'The temperature is given only to distract. It is not needed.')
W1 = 158; x2 = (.5 / 65) / (W1 / 154)
C.num('raoult', '260411M', 'The vapour pressure of pure {CCl4} at 25 °C is 143 mmHg. 0.5 g of a non-volatile solute (M = 65) is dissolved in 100 cm³ of {CCl4} (density 1.58 g cm⁻³). The vapour pressure of the solution is about', 143 * (1 - x2), r'\text{mmHg}', [143 * x2, 144.1, 139.2], '@raoult', r'$P_1=P_1^0(1-x_2)$',
      [r'Mass of {CCl4} $=100\times1.58=158$ g; moles $=\dfrac{158}{154}=1.026$', r'Moles of solute $=\dfrac{0.5}{65}=7.69\times10^{-3}$', rf'$x_2\approx\dfrac{{7.69\times10^{{-3}}}}{{1.026}}={n(x2)}$', rf'$P_1=143(1-{n(x2)})={n(143 * (1 - x2), 4)}$ mmHg'], sig=4)
# elevation / depression
def dT(tid, codes, q, find, k, dt=None, W2=None, W1=None, M=None, m=None, base=None, extra=()):
    B = tid == 'boiling'; sy, ks = (r'\Delta T_b', 'K_b') if B else (r'\Delta T_f', 'K_f'); s = []; c = '@tb' if B else '@tf'; f = f'${sy}={ks}\\,m$'
    if base: s.append(rf'${sy}={base[1]}-{base[0]}={n(dt)}$ K')
    if W2 and W1 and M and not m:
        m = 1000 * W2 / M / W1; s.append(rf'Moles of solute $=\dfrac{{{W2}}}{{{M}}}={n(W2 / M)}$; solvent $={n(W1 / 1000)}$ kg'); s.append(rf'Molality $m=\dfrac{{{n(W2 / M)}}}{{{n(W1 / 1000)}}}={n(m)}\ \text{{mol kg}}^{{-1}}$')
    if find == 'dT': v = k * m; s.append(rf'${sy}={k}\times{n(m)}={n(v)}$ K'); u = K; cc = [v * 10, v / 10, m / k]
    if find == 'm': v = dt / k; s.append(rf'$m=\dfrac{{{sy}}}{{{ks}}}=\dfrac{{{n(dt)}}}{{{k}}}={n(v)}\ \text{{mol kg}}^{{-1}}$'); u = r'\text{mol kg}^{-1}'; cc = [k / dt, dt * k, v * 10]
    if find == 'k': v = dt / m; s.append(rf'${ks}=\dfrac{{{sy}}}{{m}}=\dfrac{{{dt}}}{{{m}}}={n(v)}\ \text{{K kg mol}}^{{-1}}$'); u = r'\text{K kg mol}^{-1}'; cc = [dt * m, m / dt, v / 2]
    if find == 'M': v = 1000 * k * W2 / dt / W1; f = rf'$M_2=\dfrac{{1000\,{ks}\,W_2}}{{{sy}\,W_1}}$'; s += [rf'$W_2={W2}$ g, $W_1={n(W1, 4)}$ g', rf'$M_2=\dfrac{{1000\times{k}\times{W2}}}{{{n(dt)}\times{n(W1, 4)}}}={n(v)}\ \text{{g mol}}^{{-1}}$']; u = g; cc = [v / 10, v / 2, v * 1.5]
    if find == 'W2': v = dt * M * W1 / 1000 / k; f = rf'$W_2=\dfrac{{{sy}\,M_2\,W_1}}{{1000\,{ks}}}$'; s += [rf'$W_2=\dfrac{{{dt}\times{M}\times{W1}}}{{1000\times{k}}}={n(v)}$ g']; u = r'\text{g}'; cc = [v / 2, v * 2, v * 10]
    C.num(tid, codes, q, v, u, list(extra) + cc, c, f, s, 'Molality uses the mass of the <b>solvent</b> in kilograms, not of the solution and not in grams.')
kk = ' K kg mol⁻¹'
dT('boiling', '260515E', f'Calculate the elevation in boiling point when 0.5 g glucose (M = 180) is dissolved in 20 g water. ($K_b=0.52$ {kk})', 'dT', .52, W2=.5, W1=20, M=180)
dT('boiling', '260420M', f'The elevation in boiling point of a 0.45 m solution of a non-electrolyte is ($K_b=3.0$ {kk})', 'dT', 3.0, m=.45)
dT('boiling', '260514E', f'10.0 g of a non-volatile non-electrolyte in 0.2 kg benzene boils at 81.2 °C. Pure benzene boils at 80.1 °C and $K_b=2.53$ {kk}. The molar mass of the solute is', 'M', 2.53, dt=1.1, W2=10, W1=200, base=(80.1, 81.2))
dT('boiling', '260417M', f'A solution of 4 g solute in 100 g solvent boils at 319.4 K. The pure solvent boils at 319 K. ($K_b=2.4$ {kk}) The molar mass of the solute is', 'M', 2.4, dt=.4, W2=4, W1=100, base=(319, 319.4))
dT('boiling', '260411E', f'50 g of solute X in 150 g of solvent Y boils at 357.27 K. If pure Y boils at 350.06 K and $K_b=2.77$ {kk}, the molar mass of X is about', 'M', 2.77, dt=7.21, W2=50, W1=150, base=(350.06, 357.27))
dT('boiling', '260418M', f'A solution boils at 319.8 K and its pure solvent at 319.5 K. If $K_b=2.5$ {kk}, the molality of the solution is', 'm', 2.5, dt=.3, base=(319.5, 319.8))
dT('boiling', '260419M', f'What molality of a non-electrolyte solution gives an elevation in boiling point of 0.70 K? ($K_b=2.44$ {kk})', 'm', 2.44, dt=.7)
dT('boiling', '260416E', f'Ethyl acetate boils at 77 °C. A solution in it boils at 78 °C. ($K_b=2.77$ {kk}) The molality of the solution is', 'm', 2.77, dt=1, base=(77, 78))
dT('boiling', '260513E', f'What mass of a solute (M = 120) in 100 g of solvent raises the boiling point by 0.5 K? ($K_b=2$ {kk})', 'W2', 2, dt=.5, W1=100, M=120)
dT('boiling', '260413M', f'2 g of a non-electrolyte in 50 g water raises the boiling point by 0.13 K. The molar mass of the solute is ($K_b=0.52$ {kk})', 'M', .52, dt=.13, W2=2, W1=50)
C.num('boiling', '260416M', f'The boiling point of a solution of 18 g glucose (M = 180) in 100 g water is ($K_b=0.5$ {kk}, water boils at 100 °C)', 100.5, r'^\circ\text{C}', [99.5, 100.05, 105], '@tb', r'$T_b=T_b^0+K_bm$', [r'Moles of glucose $=\dfrac{18}{180}=0.1$; molality $=\dfrac{0.1}{0.1\ \text{kg}}=1$', r'$\Delta T_b=0.5\times1=0.5$', r'$T_b=100+0.5=100.5\,^\circ$C'], 'Boiling point of a solution is always higher than that of the solvent, so 99.5 can be rejected at once.', sig=4)
v = 2.93 / 32 / .059 * 3.85
C.num('boiling', '260512E', f'2.93 g of solute (M = 32) is dissolved in 0.059 kg of a solvent of boiling point 61.2 °C. The boiling point of the solution is ($K_b=3.85$ {kk})', 61.2 + v, r'^\circ\text{C}', [61.2 - v, v, 63.2], '@tb', r'$T_b=T_b^0+K_bm$', [r'Moles $=\dfrac{2.93}{32}=0.0916$; molality $=\dfrac{0.0916}{0.059}=1.552$', rf'$\Delta T_b=3.85\times1.552={n(v)}$', rf'$T_b=61.2+{n(v)}={n(61.2 + v)}\,^\circ$C'])
C.num('boiling', '260415M', '5 g urea (M = 60) in 100 g water has some boiling point. What mass of glucose (M = 180) in 120 g water gives the same boiling point?', 18, r'\text{g}', [15, 6, 12], '@coll', '$m_1=m_2$', ['Same solvent and same boiling point means the same $\\Delta T_b$, so the two molalities are equal.', r'Molality of urea $=\dfrac{5/60}{0.1}=0.8333$', r'Moles of glucose needed $=0.8333\times0.120=0.1$', r'Mass of glucose $=0.1\times180=18$ g'], 'The two masses of water are different (100 g and 120 g). Ignoring this gives 15 g.')
dT('freezing', '260519M', f'0.6 g of a non-electrolyte in 30 g water freezes at −0.6 °C. The molar mass of the solute is ($K_f=1.8$ {kk})', 'M', 1.8, dt=.6, W2=.6, W1=30)
dT('freezing', '260519E', f'0.643 g of a compound in 50 mL benzene (density 0.879 g mL⁻¹) lowers the freezing point from 5.51 °C to 5.03 °C. ($K_f=5.12$ {kk}) The molar mass of the compound is about', 'M', 5.12, dt=.48, W2=.643, W1=43.95, base=(5.03, 5.51))
dT('freezing', '260417E', 'A 0.3 m solution of a non-electrolyte lowers the freezing point by 0.48 K. The cryoscopic constant of the solvent is', 'k', None, dt=.48, m=.3)
dT('freezing', '260415E', 'A 0.4 molal solution of a non-electrolyte lowers the freezing point by 2.4 K. The molal depression constant is', 'k', None, dt=2.4, m=.4)
C.num('freezing', '260512E', f'What is the freezing point of a 0.05 m aqueous solution of a non-electrolyte? ($K_f=1.86$ {kk})', -.093, r'^\circ\text{C}', [.093, -.93, -.0372], '@tf', r'$T_f=T_f^0-K_fm$', [r'$\Delta T_f=1.86\times0.05=0.093$', r'Pure water freezes at 0 °C.', r'$T_f=0-0.093=-0.093\,^\circ$C'], 'The depression is +0.093, but the freezing <b>point</b> is −0.093 °C.')
C.num('freezing', '260419E', f'The freezing point of an aqueous electrolyte solution is −0.93 °C. If $i=1.25$ and $K_f=1.86$ {kk}, its molality is', .4, r'\text{mol kg}^{-1}', [.5, .625, .25], '@vh', r'$m=\dfrac{\Delta T_f}{i\,K_f}$', [r'$\Delta T_f=0-(-0.93)=0.93$ K', r'$m=\dfrac{0.93}{1.25\times1.86}=\dfrac{0.93}{2.325}$', r'$m=0.4\ \text{mol kg}^{-1}$'], 'Leaving out i gives 0.5.')
C.num('freezing', '260512M', f'What mass of KCl (M = 74.5, 90% dissociated) must be added to 100 g water to lower its freezing point by 0.3535 K? ($K_f=1.86$ {kk})', .3535 * 74.5 * 100 / 1000 / 1.86 / 1.9, r'\text{g}', [1.416, .708, 1.49], '@vh', r'$\Delta T_f=\dfrac{1000\,i\,K_fW_2}{M_2W_1}$',
      ['KCl gives 2 ions: $i=1+(2-1)(0.9)=1.9$', r'$W_2=\dfrac{\Delta T_f\,M_2W_1}{1000\,i\,K_f}=\dfrac{0.3535\times74.5\times100}{1000\times1.9\times1.86}$', r'$W_2=\dfrac{2633.6}{3534}=0.745$ g'], 'Forgetting i gives 1.416 g.')
# osmosis
def osm(codes, q, find, M=None, T=None, p=None, W=None, V=None, mm=None, R=.082, extra=(), pre=()):
    s = list(pre); un = r'\text{atm}'
    if find == 'p':
        f = r'$\pi=MRT$'
        if W: M = W / mm / V; s.append(rf'Molarity $=\dfrac{{W_2}}{{M_2V}}=\dfrac{{{W}}}{{{mm}\times{V}}}={n(M)}$ M')
        v = M * R * T; s.append(rf'$\pi={n(M)}\times{R}\times{T}={n(v)}$ atm'); c = [M * R * (T - 273), v / 10, v * 2]
    if find == 'mm': f = r'$M_2=\dfrac{W_2RT}{\pi V}$'; v = W * R * T / p / V; s.append(rf'$M_2=\dfrac{{{W}\times{R}\times{T}}}{{{p}\times{V}}}={n(v)}\ \text{{g mol}}^{{-1}}$'); un = g; c = [v / 2, v * 2, v / 10]
    if find == 'M': f = r'$M=\dfrac{\pi}{RT}$'; v = p / R / T; s.append(rf'$M=\dfrac{{{p}}}{{{R}\times{T}}}={n(v)}$ M'); un = r'\text{M}'; c = [v / 2, v * 2, v / 10]
    if find == 'W': f = r'$W_2=\dfrac{\pi VM_2}{RT}$'; v = p * V * mm / R / T; s.append(rf'$W_2=\dfrac{{{p}\times{V}\times{mm}}}{{{R}\times{T}}}={n(v)}$ g'); un = r'\text{g}'; c = [v * 10, v / 2, v * 2]
    if find == 'V': f = r'$V=\dfrac{W_2RT}{M_2\pi}$'; v = W / mm * R * T / p; s.append(rf'$V=\dfrac{{{W}\times{R}\times{T}}}{{{mm}\times{p}}}={n(v)}\ \text{{dm}}^3$'); un = r'\text{dm}^3'; c = [v / 2, v * 2, v / 3]
    if find == 'T': f = r'$T=\dfrac{\pi VM_2}{W_2R}$'; v = p * V * mm / W / R; s.append(rf'$T=\dfrac{{{p}\times{V}\times{mm}}}{{{W}\times{R}}}={n(v)}$ K'); un = K; c = [v - 273, v + 25, v - 25]
    C.num('osmosis', codes, q, v, un, list(extra) + c, '@osm', f, s, 'Temperature must be in kelvin and volume in dm³.')
osm('260519M', 'Calculate the osmotic pressure of 3.42 g fructose (M = 180) in 1 dm³ solution at 400 K. ($R=0.082$)', 'p', W=3.42, mm=180, V=1, T=400)
osm('260420E', 'The osmotic pressure of a 0.01 M solution of a non-electrolyte at 25 °C is ($R=0.0821$)', 'p', M=.01, T=298, R=.0821, pre=['$T=25+273=298$ K'])
osm('260416E', 'Calculate the osmotic pressure of a solution of 18 g glucose (M = 180) in 500 mL at 15 °C. ($R=0.0821$)', 'p', W=18, mm=180, V=.5, T=288, R=.0821, pre=['$T=15+273=288$ K and $V=500$ mL $=0.5\\ \\text{dm}^3$'])
osm('260513M', '0.8 g of a solute in 0.3 dm³ solution has an osmotic pressure of 0.2 atm at 300 K. The molar mass of the solute is ($R=0.082$)', 'mm', W=.8, V=.3, p=.2, T=300)
osm('260418E', '6 g of a non-electrolyte in 1 dm³ solution has an osmotic pressure of 2.4 atm at 300 K. Its molar mass is ($R=0.0821$)', 'mm', W=6, V=1, p=2.4, T=300, R=.0821)
osm('260413E', 'The molarity of an aqueous solution with osmotic pressure 4.92 atm at 300 K is ($R=0.082$)', 'M', p=4.92, T=300)
osm('260420M', 'What mass of a solute (M = 328) in 0.3 dm³ solution gives an osmotic pressure of 0.1 atm at 300 K? ($R=0.082$)', 'W', p=.1, V=.3, mm=328, T=300)
osm('260418M', '40 g of a non-electrolyte (M = 180) gives a solution with osmotic pressure 2 atm at 300 K. The volume of the solution is ($R=0.0821$)', 'V', W=40, mm=180, p=2, T=300, R=.0821)
osm('260512M', '10 g of a solute (M = 180) in 0.4 dm³ solution has an osmotic pressure of 3.4 atm. The temperature is ($R=0.082$)', 'T', W=10, V=.4, mm=180, p=3.4)
C.num('osmosis', '260514E', 'The osmotic pressure of a solution is 8 atm at 298 K. Its osmotic pressure at 313 K is', 8 * 313 / 298, r'\text{atm}', [8 * 298 / 313, 8, 15], 'For a fixed solution M and R are constant, so osmotic pressure is directly proportional to kelvin temperature.', r'$\dfrac{\pi_2}{\pi_1}=\dfrac{T_2}{T_1}$', [r'$\pi_2=8\times\dfrac{313}{298}$', r'$\pi_2=8\times1.0503=8.40$ atm. Temperature rises, so $\pi$ rises: sensible.'])
C.num('osmosis', '260519E', '1 L of a glucose solution of osmotic pressure 1.5 atm is mixed with 2 L of another glucose solution of osmotic pressure 2.5 atm at the same temperature. The osmotic pressure of the mixture is', 6.5 / 3, r'\text{atm}', [2.0, 4.0, 1.83], 'Moles of solute add up when solutions are mixed. Since $\\pi V=nRT$, the products $\\pi V$ also add up.', r'$\pi=\dfrac{\pi_1V_1+\pi_2V_2}{V_1+V_2}$', [r'$\pi_1V_1=1.5\times1=1.5$ and $\pi_2V_2=2.5\times2=5.0$', r'Total volume $=1+2=3$ L', r'$\pi=\dfrac{1.5+5.0}{3}=\dfrac{6.5}{3}=2.17$ atm'], '2.0 atm is a simple average. It is wrong because the volumes are not equal.')
C.num('osmosis', '260512E', 'A 0.1 M solution of solute A is isotonic with a solution containing 1.5 g of solute B in 100 cm³. The molar mass of B is', 150, g, [15, 75, 300], '@iso', r'$M_A=M_B$', ['Isotonic at the same temperature means equal molarity: molarity of B = 0.1 M.', r'1.5 g in 100 cm³ means 15 g in 1 dm³.', r'$\dfrac{15}{M_B}=0.1\Rightarrow M_B=150\ \text{g mol}^{-1}$'])
C.num('osmosis', '260514M', 'A 5% (w/v) solution of a non-volatile solute is isotonic with a urea solution (M = 60) of 10 g dm⁻³. The molar mass of the solute is', 300, g, [30, 180, 150], '@iso', r'$\dfrac{W_A}{M_A}=\dfrac{W_B}{M_B}$ (per dm³)', ['5% (w/v) means 5 g in 100 cm³ = 50 g in 1 dm³.', r'Molarity of urea $=\dfrac{10}{60}=0.1667$ M', r'$\dfrac{50}{M}=\dfrac{10}{60}\Rightarrow M=\dfrac{50\times60}{10}=300\ \text{g mol}^{-1}$'])
# van't Hoff
a = '$i=\\dfrac{\\Delta T_{obs}}{\\Delta T_{calc}}$'
C.num('vanthoff', '260520M', 'The observed boiling point elevation of a {K2SO4} solution is 0.1352 °C. The elevation for a non-electrolyte of the same molality is 0.052 °C. The degree of dissociation of {K2SO4} is', .8, '', [.6, .9, .7], '@vh', r'$i=\dfrac{\text{observed}}{\text{theoretical}},\quad\alpha=\dfrac{i-1}{n-1}$', [r'$i=\dfrac{0.1352}{0.052}=2.6$', '{K2SO4 -> 2K+ + SO4^2-}, so $n=3$ ions', r'$\alpha=\dfrac{2.6-1}{3-1}=\dfrac{1.6}{2}=0.8$ (80%)'])
C.num('vanthoff', '260515M', 'A 0.01 m solution of {K3[Fe(CN)6]} freezes at −0.062 °C. Its percentage dissociation is ($K_f=1.8$ K kg mol⁻¹)', (.062 / .018 - 1) / 3 * 100, r'\%', [61, 72.2, 90], '@vh', r'$\Delta T_f=iK_fm,\quad\alpha=\dfrac{i-1}{n-1}$', [r'$i=\dfrac{\Delta T_f}{K_fm}=\dfrac{0.062}{1.8\times0.01}=3.444$', '{K3[Fe(CN)6]} gives 3 {K+} + 1 complex ion, so $n=4$', r'$\alpha=\dfrac{3.444-1}{4-1}=\dfrac{2.444}{3}=0.815$, that is 81.5%'], 'Do not break the complex ion. n is 4, not 10.')
C.num('vanthoff', '260515E', 'At the same concentration and temperature, the osmotic pressures of {CaCl2} and urea solutions are 0.65 atm and 0.27 atm. The van’t Hoff factor of {CaCl2} is', .65 / .27, '', [3, .415, 1.5], '@vh', r'$i=\dfrac{\pi_{\text{CaCl}_2}}{\pi_{\text{urea}}}$', ['Urea does not dissociate, so its osmotic pressure is the theoretical (i = 1) value.', r'$i=\dfrac{0.65}{0.27}=2.41$'], '3 is the value for 100% dissociation. The data show it is less.')
C.num('vanthoff', '260513M', 'A 0.1 molal solution of {K3[Fe(CN)6]} freezes at −0.85 °C. Its van’t Hoff factor is ($K_f=1.86$ K kg mol⁻¹)', .85 / .186, '', [.457, 1.86, 3], '@vh', r'$i=\dfrac{\Delta T_f}{K_fm}$', [r'Theoretical $\Delta T_f=1.86\times0.1=0.186$ K', r'Observed $\Delta T_f=0.85$ K', r'$i=\dfrac{0.85}{0.186}=4.57$ (value from the reported data)'])
C.num('vanthoff', '260417M', 'A 0.02 m solution of formic acid freezes at −0.045 °C. Its van’t Hoff factor is ($K_f=1.86$ K kg mol⁻¹)', .045 / .0372, '', [2, .827, 1.5], '@vh', r'$i=\dfrac{\Delta T_f}{K_fm}$', [r'Theoretical $\Delta T_f=1.86\times0.02=0.0372$ K', r'$i=\dfrac{0.045}{0.0372}=1.21$', 'Formic acid is a weak acid. It dissociates only partly, so $i$ lies between 1 and 2.'])
C.num('vanthoff', '260419M', 'The van’t Hoff factor of a {BaCl2} solution is 2.47. Its percentage dissociation is', 73.5, r'\%', [82.3, 49, 147], '@vh', r'$\alpha=\dfrac{i-1}{n-1}$', ['{BaCl2 -> Ba^2+ + 2Cl-}, so $n=3$', r'$\alpha=\dfrac{2.47-1}{3-1}=\dfrac{1.47}{2}=0.735$', 'Percentage $=73.5\\%$'])
C.num('vanthoff', '260415M', 'A 0.01 M solution of potassium ferrocyanide, {K4[Fe(CN)6]}, is 60% dissociated at 300 K. Its van’t Hoff factor is', 3.4, '', [5, 2.4, 3], '@vh', r'$i=1+(n-1)\alpha$', ['One unit gives 4 {K+} + 1 {[Fe(CN)6]^4-}, so $n=5$', r'$i=1+(5-1)(0.60)=1+2.4=3.4$'], 'Do not forget to add 1; 2.4 is only the extra particles.')
# ── more dated PYQs and practice sets ──
from math import log
def rl(codes, q, x2, s, unit=''): C.num('raoult', codes, q, x2, unit, [1 - x2, x2 * 10, x2 * 2], '@rlvp', r'$\dfrac{P_1^0-P_1}{P_1^0}=x_2$', s)
v = .56 / 60 / (100 / 18); rl('250421E', 'Calculate the relative lowering of vapour pressure when 0.56 g of a non-volatile solute (M = 60) is dissolved in 100 g water.', v, [r'Moles of solute $=\dfrac{0.56}{60}=9.33\times10^{-3}$', r'Moles of water $=\dfrac{100}{18}=5.556$', rf'Relative lowering $\approx\dfrac{{9.33\times10^{{-3}}}}{{5.556}}={n(v)}$'])
def dp(codes, p0, p):
    x = (p0 - p) / p0; rl(codes, f'The vapour pressure of a pure solvent is {p0} mmHg and that of its solution is {p} mmHg. The relative lowering of vapour pressure (mole fraction of solute) is', x, [rf'Lowering $={p0}-{p}={n(p0 - p)}$ mmHg', rf'Relative lowering $=\dfrac{{{n(p0 - p)}}}{{{p0}}}={n(x)}$', 'By Raoult’s law this equals the mole fraction of the solute.'])
dp('240516E', 32, 30); dp('240511M', 550, 510); dp('230514M', 640, 590)
for a, b in [(760, 722), (400, 380), (250, 240), (120, 117), (500, 460), (80, 76)]: dp('P', a, b)
def mrl(codes, W2, W1, rlv):
    m = W2 * 18 / W1 / rlv; C.num('raoult', codes, f'{W2} g of a non-volatile solute in {W1} g water gives a relative lowering of vapour pressure of {rlv}. The molar mass of the solute is', m, g, [m / 2, m * 10, m / 18], '@rlvp', r'$M_2=\dfrac{W_2M_1}{W_1\times\text{relative lowering}}$', [f'$W_2={W2}$ g, $W_1={W1}$ g, $M_1=18$', rf'$M_2=\dfrac{{{W2}\times18}}{{{W1}\times{rlv}}}={n(m)}\ \text{{g mol}}^{{-1}}$'])
mrl('250419M', 20, 200, .02)
for a in [(5, 90, .01), (12, 180, .02), (9, 162, .005), (3, 50, .018)]: mrl('P', *a)
def two(codes, PA, PB, xA):
    v = PA * xA + PB * (1 - xA); C.num('raoult', codes, f'The vapour pressures of pure liquids A and B are {PA} and {PB} mmHg. The vapour pressure of an ideal solution in which the mole fraction of A is {xA:g} is', v, r'\text{mmHg}', [PA * (1 - xA) + PB * xA, (PA + PB) / 2, PA + PB], 'In an ideal solution each liquid gives vapour in proportion to its mole fraction, and the two pressures add up.', r'$P=P_A^0x_A+P_B^0x_B$', [f'$x_B=1-{xA:g}={n(1 - xA)}$', rf'$P_A={PA}\times{xA:g}={n(PA * xA)}$, $P_B={PB}\times{n(1 - xA)}={n(PB * (1 - xA))}$', f'$P={n(PA * xA)}+{n(PB * (1 - xA))}={n(v, 4)}$ mmHg'], 'Do not interchange the two mole fractions.', sig=4)
two('240504M', 420, 610, .4)
for a in [(300, 500, .3), (100, 150, .5), (640, 200, .25), (450, 700, .4), (72, 22, .6), (55, 95, .2)]: two('P', *a)
C.num('raoult', '250420E', r'In an ideal solution $x_B=0.4$, $P_A^0=400$ mmHg and the total vapour pressure is 600 mmHg. The vapour pressure of pure B is', 900, r'\text{mmHg}', [500, 600, 1500], '@raoult', r'$P=P_A^0x_A+P_B^0x_B$', [r'$x_A=1-0.4=0.6$', r'$600=400\times0.6+P_B^0\times0.4$', r'$P_B^0=\dfrac{600-240}{0.4}=900$ mmHg'])
def vps(codes, q, P0, n2, n1):
    x = n1 / (n1 + n2); C.num('raoult', codes, q, P0 * x, r'\text{mmHg}', [P0 * (1 - x), P0 / x, P0 * .9], '@raoult', '$P_1=P_1^0x_1$', [rf'Moles: solvent ${n(n1, 4)}$, solute ${n(n2, 4)}$', rf'$x_1=\dfrac{{{n(n1, 4)}}}{{{n(n1 + n2, 4)}}}={n(x, 4)}$', rf'$P_1={P0}\times{n(x, 4)}={n(P0 * x, 4)}$ mmHg'], 'The answer must be less than the vapour pressure of the pure solvent.', sig=4)
vps('240515E', '0.1 mol of a non-volatile solute is dissolved in 16.2 g water (vapour pressure 24 mmHg). The vapour pressure of the solution is', 24, .1, .9)
vps('240502M', '2 g of a solute (M = 64) is dissolved in 50 g benzene (M = 78, vapour pressure 640 mmHg). The vapour pressure of the solution is', 640, 2 / 64, 50 / 78)
for W, M_, w, P0 in [(18, 180, 180, 24), (34.2, 342, 90, 20), (6, 60, 72, 30)]: vps('P', f'{W} g of a non-volatile solute (M = {M_}) is dissolved in {w} g water. If the vapour pressure of pure water is {P0} mmHg, that of the solution is', P0, W / M_, w / 18)
# Henry
def hen(codes, KH, P, u):
    v = KH * P; C.num('types', codes, rf'$K_H$ of a gas at 25 °C is {KH} mol dm⁻³ {u}⁻¹. Its solubility at a partial pressure of {P} {u} is', v, r'\text{mol dm}^{-3}', [KH / P, P / KH, v / 10], '@henry', '$S=K_HP$', [f'Pressure is in {u}, the same unit as in $K_H$.', rf'$S={KH}\times{P}={n(v)}\ \text{{mol dm}}^{{-3}}$'], 'Multiply, do not divide.')
hen('250420M', .15, .15, 'atm'); hen('240510E', .16, .15, 'bar'); hen('230512E', .159, .346, 'bar')
for a in [(.034, 2, 'atm'), (.16, .25, 'bar'), (1.3e-3, .8, 'bar'), (.05, 1.5, 'atm')]: hen('P', *a)
def kh(codes, S, P):
    v = S / P; C.num('types', codes, rf'The solubility of a gas at 25 °C is ${n(S)}$ mol dm⁻³ at {P} bar. Henry’s constant is', v, r'\text{mol dm}^{-3}\text{bar}^{-1}', [S * P, P / S, v * 2], '@henry', r'$K_H=\dfrac SP$', [rf'$K_H=\dfrac{{{n(S)}}}{{{P}}}={n(v)}\ \text{{mol dm}}^{{-3}}\text{{bar}}^{{-1}}$'])
kh('240515M', 5.14e-4, .75); kh('230514E', .028, .346); kh('P', 1.2e-3, 2); kh('P', .064, .4)
TS = {'solid in liquid': {'Sea water': 'salts (solid) in water (liquid)', 'Sugar syrup': 'sugar (solid) in water (liquid)'}, 'liquid in liquid': {'Gasoline': 'liquid hydrocarbons mixed together', 'Ethanol in water': 'both are liquids', 'Vinegar': 'acetic acid (liquid) in water'}, 'gas in liquid': {'Carbonated water': '{CO2} (gas) in water (liquid)', 'Oxygen in water': 'gas in liquid'}, 'solid in solid': {'Brass': 'Zn in Cu, both solids', 'Bronze': 'Sn in Cu, both solids'}, 'solid in gas': {'Iodine in air': 'iodine (a solid) spread in air (a gas)'}, 'liquid in solid': {'Sodium amalgam': 'mercury (liquid) in sodium (solid)'}, 'gas in solid': {'Hydrogen in palladium': 'gas absorbed by a solid metal'}, 'gas in gas': {'Air': '{O2} and other gases in {N2}'}}
AK = {i: (t[0].upper() + t[1:], f'{i}: {w}. > The solute is named first and the solvent last: {t}.') for t, d in TS.items() for i, w in d.items()}
C.ask('types', 'What type of solution is this: @?', AK, '@type', codes={'Iodine in air': '240516E', 'Carbonated water': '240515E', 'Gasoline': '230514E'})
# boiling and freezing
for a in [('250421M', .2, .52), ('240509E', .5, 2.4), ('240503M', 1.75, 3.5), ('230513E', 7.15, 2.75), ('P', .26, .52), ('P', 1.2, 2.4), ('P', .9, 3), ('P', .35, .5)]: dT('boiling', a[0], f'The elevation in boiling point of a solution of a non-electrolyte is {a[1]} K. If $K_b={a[2]}${kk}, its molality is', 'm', a[2], dt=a[1])
for a in [('240516E', .18, 1.6), ('240502M', .93, 1.86), ('250420E', .95, 1.86), ('P', .372, 1.86), ('P', 2.56, 5.12), ('P', .6, 1.5)]: dT('freezing', a[0], f'A non-electrolyte solution lowers the freezing point of its solvent by {a[1]} K. If $K_f={a[2]}${kk}, the molality is', 'm', a[2], dt=a[1])
for a in [('240510E', .35, 100, .01, .5), ('230513M', 5.6, 50, 1.75, 3), ('P', 3, 100, .26, .52), ('P', 1.8, 45, .4, 2), ('P', 6, 200, .26, .52), ('P', 2.5, 50, 1.25, 2.5)]: dT('boiling', a[0], f'{a[1]} g of a non-volatile solute in {a[2]} g solvent raises the boiling point by {a[3]} K. If $K_b={a[4]}${kk}, the molar mass of the solute is', 'M', a[4], dt=a[3], W2=a[1], W1=a[2])
for a in [('240504M', 1, 100, .2, 1.2), ('240503M', 1.5, 90, .25, 1.2), ('230514E', 15, 200, .75, 1.86), ('P', 1.8, 100, .186, 1.86), ('P', 3.42, 50, .372, 1.86), ('P', 1.28, 50, 1.024, 5.12), ('P', 4.5, 150, .93, 1.86)]: dT('freezing', a[0], f'{a[1]} g of a non-electrolyte in {a[2]} g solvent lowers the freezing point by {a[3]} K. If $K_f={a[4]}${kk}, the molar mass of the solute is', 'M', a[4], dt=a[3], W2=a[1], W1=a[2])
dT('boiling', '240502E', f'A solution of 5 g solute in 50 g solvent boils at 119.6 °C. The pure solvent boils at 118 °C and $K_b=3.2${kk}. The molar mass of the solute is', 'M', 3.2, dt=1.6, W2=5, W1=50, base=(118, 119.6))
dT('boiling', '250419E', 'A 0.12 m solution boils at 319.8 K and the pure solvent at 319.5 K. The molal elevation constant is', 'k', None, dt=.3, m=.12)
for dt, m in [(.52, 1), (1.5, .5), (.78, .3)]: dT('boiling', 'P', f'A {m} m solution of a non-electrolyte has a boiling point elevation of {dt} K. $K_b$ of the solvent is', 'k', None, dt=dt, m=m)
v = 3 * 117 * 35 / 1000 / 2.5
C.num('freezing', '240509M', '2.5 g of a solute (M = 117) in 35 g solvent lowers the freezing point by 3 K. The cryoscopic constant is', v, r'\text{K kg mol}^{-1}', [v * 2, v / 2, v / 10], '@tf', r'$K_f=\dfrac{\Delta T_f\,M_2W_1}{1000\,W_2}$', [r'$K_f=\dfrac{3\times117\times35}{1000\times2.5}$', rf'$K_f={n(v)}\ \text{{K kg mol}}^{{-1}}$'])
for W, M_, w, nm, cd in [(4, 126, 80, 'a non-electrolyte', '230514M'), (9, 180, 250, 'glucose', 'P'), (6, 60, 500, 'urea', 'P'), (17.1, 342, 200, 'sucrose', 'P')]: dT('freezing', cd, f'{W} g of {nm} (M = {M_}) is dissolved in {w} g water. The depression in freezing point is ($K_f=1.86${kk})', 'dT', 1.86, W2=W, W1=w, M=M_)
for W, M_, w, nm in [(12, 60, 400, 'urea'), (9, 180, 100, 'glucose'), (34.2, 342, 500, 'sucrose')]: dT('boiling', 'P', f'{W} g of {nm} (M = {M_}) is dissolved in {w} g water. The elevation in boiling point is ($K_b=0.52${kk})', 'dT', .52, W2=W, W1=w, M=M_)
v = .1 / .2 * .513
C.num('boiling', '240503E', 'The boiling point of a solution of 0.1 mol sugar in 200 g water is ($K_b=0.513$ °C kg mol⁻¹)', 100 + v, r'^\circ\text{C}', [100 - v, 100.05, 100.51], '@tb', r'$T_b=T_b^0+K_bm$', [r'$m=\dfrac{0.1}{0.2}=0.5$', rf'$\Delta T_b=0.513\times0.5={n(v)}$', rf'$T_b=100+{n(v)}={n(100 + v, 5)}\,^\circ$C'], sig=5)
C.num('boiling', '240510M', 'A 0.1 molal glucose solution boils at 100.16 °C. The boiling point of a 0.5 molal glucose solution is', 100.8, r'^\circ\text{C}', [100.5, 100.32, 500.8], '@tb', r'$\dfrac{\Delta T_{b,2}}{\Delta T_{b,1}}=\dfrac{m_2}{m_1}$', [r'$\Delta T_{b,1}=0.16$ for 0.1 m', r'5 times the molality gives 5 times the elevation: $0.16\times5=0.80$', r'$T_b=100+0.80=100.80\,^\circ$C'], 'Multiply the elevation by 5, not the boiling point.', sig=4)
C.num('boiling', '240511E', 'A glucose solution (18 g dm⁻³, M = 180) and a solution of A (6 g dm⁻³) boil at the same temperature. The molar mass of A is', 60, g, [540, 180, 30], '@coll', r'$\dfrac{W_A}{M_A}=\dfrac{W_G}{M_G}$', ['Same boiling point means equal moles of particles in the same volume.', r'$\dfrac{6}{M_A}=\dfrac{18}{180}=0.1$', r'$M_A=60\ \text{g mol}^{-1}$'])
# osmosis
for cd, M_, T in [('P', .2, 300), ('P', .05, 298), ('P', .5, 310), ('P', .15, 293)]: osm(cd, f'The osmotic pressure of a {M_} M solution of a non-electrolyte at {T} K is ($R=0.0821$)', 'p', M=M_, T=T, R=.0821)
osm('250420M', 'A solution contains 0.03 mol of a non-electrolyte in 0.1 dm³ at 300 K. Its osmotic pressure is ($R=0.082$)', 'p', M=.3, T=300, pre=[r'Molarity $=\dfrac{0.03}{0.1}=0.3$ M'])
osm('240509M', '3 g of a solute (M = 60) is present in 2 dm³ solution at 300 K. The osmotic pressure is ($R=0.0821$)', 'p', W=3, mm=60, V=2, T=300, R=.0821)
for cd, W, V, p, T, Rr in [('240515E', .4, .3, .2, 300, .0821), ('240515M', .8, .3, .2, 300, .082), ('240509E', 1, .3, .2, 300, .082), ('240504E', 4, 1, 2, 300, .082), ('P', 3, .5, 2.46, 300, .082), ('P', 5, 1, .82, 300, .082), ('P', 2, .25, 1.2, 298, .0821), ('P', 10, 2, .7, 298, .0821)]:
    osm(cd, f'{W} g of a non-volatile solute in {V} dm³ solution has an osmotic pressure of {p} atm at {T} K. Its molar mass is ($R={Rr}$)', 'mm', W=W, V=V, p=p, T=T, R=Rr)
for cd, p, T in [('250419E', 12, 300), ('P', 2.46, 300), ('P', 7.4, 310)]: osm(cd, f'The osmotic pressure of a non-electrolyte solution is {p} atm at {T} K. Its concentration is ($R=0.0821$)', 'M', p=p, T=T, R=.0821)
osm('240503E', 'What mass of a solute (M = 58) in 2.5 dm³ solution gives an osmotic pressure of 0.245 atm at 300 K? ($R=0.0821$)', 'W', p=.245, V=2.5, mm=58, T=300, R=.0821)
osm('P', 'What mass of urea (M = 60) in 1 dm³ solution gives an osmotic pressure of 4.92 atm at 300 K? ($R=0.082$)', 'W', p=4.92, V=1, mm=60, T=300)
v = 1.5 / .05 / .0821; C.num('osmosis', '250421M', 'The osmotic pressure of 0.05 M sucrose is 1.5 atm at what temperature? ($R=0.0821$)', v, r'\text{K}', [v - 273, 300, 298], '@osm', r'$T=\dfrac{\pi}{MR}$', [r'$T=\dfrac{1.5}{0.05\times0.0821}$', rf'$T={n(v)}$ K'])
C.add('osmosis', '240503M', 'Solution X has 6 g urea (M = 60) per litre and solution Y has 17.12 g sucrose (M = 342) per litre. Which statement is correct at the same temperature?', 'X has a higher osmotic pressure than Y', ['Y has a higher osmotic pressure than X', 'X and Y are isotonic', 'Neither has an osmotic pressure'], '@iso', r'$\pi=MRT$', [r'X: $\dfrac{6}{60}=0.1$ M', r'Y: $\dfrac{17.12}{342}=0.05$ M', 'X has twice the concentration, so its osmotic pressure is twice.'])
# van't Hoff
def ivh(codes, name, m, dt, K_=1.86):
    v = dt / K_ / m; C.num('vanthoff', codes, f'A {m} m solution of {name} freezes at −{dt} °C. Its van’t Hoff factor is ($K_f={K_}${kk})', v, '', [1 / v, v * 2, v / 2], '@vh', r'$i=\dfrac{\Delta T_f}{K_f\,m}$', [rf'Theoretical $\Delta T_f={K_}\times{m}={n(K_ * m)}$ K', rf'Observed $\Delta T_f={dt}$ K', rf'$i=\dfrac{{{dt}}}{{{n(K_ * m)}}}={n(v)}$'], '$i$ = observed ÷ theoretical, not the reverse.')
for a in [('240516M', 'an electrolyte', .15, .5), ('240511M', 'an electrolyte', .2, .66, 1.84), ('240510M', 'KCl', .2, .68), ('240502E', 'an electrolyte', .2, .7), ('230513E', 'an electrolyte', .01, .056), ('230513M', '{K2SO4}', .1, .43), ('230512E', 'KCl', .15, .511), ('P', 'NaCl', .1, .35), ('P', '{BaCl2}', .05, .25), ('P', '{MgSO4}', .1, .28)]: ivh(*a)
ION = {'NaCl': (2, '{Na+ + Cl-}'), '{CaCl2}': (3, '{Ca^2+ + 2Cl-}'), '{AlCl3}': (4, '{Al^3+ + 3Cl-}'), '{Na2SO4}': (3, '{2Na+ + SO4^2-}'), '{K3[Fe(CN)6]}': (4, '3 {K+} + {[Fe(CN)6]^3-}'), '{Al2(SO4)3}': (5, '{2Al^3+ + 3SO4^2-}'), '{Na3PO4}': (4, '{3Na+ + PO4^3-}'), '{MgSO4}': (2, '{Mg^2+ + SO4^2-}'), 'Glucose': (1, 'no ions, it stays as molecules')}
C.ask('vanthoff', 'The van’t Hoff factor of @, assuming complete dissociation if it is an electrolyte, is', {k: (str(a), f'{k} gives {b}. > Number of particles from one unit $={a}$, so $i={a}$.') for k, (a, b) in ION.items()}, '@vh', f=r'$i=$ number of particles from one formula unit')
for nm, nn, al in [('NaCl', 2, .8), ('{BaCl2}', 3, .7), ('{AlCl3}', 4, .6), ('{K4[Fe(CN)6]}', 5, .5), ('{Na2SO4}', 3, .9)]:
    v = 1 + (nn - 1) * al; C.num('vanthoff', 'P', f'{nm} is {n(al * 100)}% dissociated in a solution. Its van’t Hoff factor is', v, '', [nn, (nn - 1) * al, nn * al], '@vh', r'$i=1+(n-1)\alpha$', [f'One unit of {nm} gives $n={nn}$ particles.', rf'$i=1+({nn}-1)\times{al}={n(v)}$'], 'Do not forget to add 1.')
def al_(codes, nm, nn, m, dt, K_=1.86):
    i = dt / K_ / m; v = (i - 1) / (nn - 1) * 100; C.num('vanthoff', codes, f'A {m} m solution of {nm} has a freezing point depression of {dt} K. Its percentage dissociation is ($K_f={K_}${kk})', v, r'\%', [i / nn * 100, v / 2, 100 - v], '@vh', r'$\alpha=\dfrac{i-1}{n-1}$', [rf'$i=\dfrac{{{dt}}}{{{K_}\times{m}}}={n(i, 4)}$', f'Ions from one unit: $n={nn}$', rf'$\alpha=\dfrac{{{n(i, 4)}-1}}{{{nn}-1}}={n(v / 100)}$, that is {n(v)}%'])
al_('250419M', 'an electrolyte AB', 2, .02, .046); al_('P', 'NaCl', 2, .1, .335); al_('P', '{CaCl2}', 3, .1, .484); al_('P', '{K2SO4}', 3, .05, .2418)
for cd, nm, i, m, w in [('250420E', '{AlCl3}', 4, 1, 'boiling point elevation'), ('240515M', '{CaCl2}', 3, 1.25, 'freezing point depression'), ('P', 'NaCl', 2, .5, 'boiling point elevation'), ('P', '{Na2SO4}', 3, .2, 'freezing point depression')]:
    C.add('vanthoff', cd, f'A {m} m solution of a non-electrolyte has a {w} of x K. For a {m} m {nm} solution in the same solvent (complete dissociation) it is', f'{i}x K', [f'{k}x K' for k in (1.5, 2, 3, 4, 5) if k != i][:3], '@effect', r'$\Delta T=iKm$', ['K and m are the same for both solutions.', f'One unit of {nm} gives {i} ions, so $i={i}$.', f'The effect is {i} times: {i}x K.'])
EF = [('{AlCl3}', 4), ('{BaCl2}', 3), ('KCl', 2), ('Urea', 1)]; EG = [('{Al2(SO4)3}', 5), ('{Na2SO4}', 3), ('KBr', 2), ('Glucose', 1)]; EH = [('{K3[Fe(CN)6]}', 4), ('{MgCl2}', 3), ('{NaNO3}', 2), ('Sucrose', 1)]
for cd, S_, prop, hi in [('250421M', EF, 'the lowest depression in freezing point', 0), ('250420M', EG, 'the highest depression in freezing point', 1), ('240504M', EH, 'the maximum elevation in boiling point', 1), ('P', EF, 'the highest osmotic pressure', 1), ('P', EG, 'the lowest boiling point', 0), ('P', EH, 'the highest freezing point', 0), ('P', EG, 'the lowest vapour pressure', 1), ('P', EF, 'the highest boiling point', 1)]:
    r_ = S_[0] if hi else S_[-1]; C.add('vanthoff', cd, f'0.1 m aqueous solutions of {", ".join(a for a, _ in S_)} are compared (complete dissociation). Which one has {prop}?', r_[0], [a for a, _ in S_ if a != r_[0]], '@effect', None, ['Values of i: ' + ', '.join(f'{a} = {b}' for a, b in S_) + '.', f'{prop[0].upper() + prop[1:]} needs the {"largest" if hi else "smallest"} number of particles.', f'So the answer is {r_[0]} ($i={r_[1]}$).'], 'More particles: higher boiling point and osmotic pressure, lower freezing point and vapour pressure.')
C.pick('raoult', 'Which mixture shows a positive deviation from Raoult’s law?', {'positive': {'Ethanol + acetone': 'acetone breaks the H-bonds of ethanol, positive deviation', 'Carbon disulphide + acetone': 'A–B forces are weaker, positive deviation'}, 'negative': {'Phenol + aniline': 'new H-bonds form, negative deviation', 'Chloroform + acetone': 'new H-bonds form, negative deviation'}, 'ideal': {'Benzene + toluene': 'similar molecules, nearly ideal', 'n-Hexane + n-heptane': 'similar molecules, nearly ideal'}}, 'positive', '@dev', extra=2)
C.pick('raoult', 'Which mixture obeys Raoult’s law nearly at all concentrations?', {'ideal': {'n-Hexane + n-heptane': 'similar molecules, nearly ideal', 'Benzene + toluene': 'similar molecules, nearly ideal'}, 'x': {'Phenol + aniline': 'new H-bonds form, negative deviation', 'Chloroform + acetone': 'new H-bonds form, negative deviation', 'Ethanol + acetone': 'H-bonds are broken, positive deviation'}}, 'ideal', '@dev', codes='250419M', extra=1)
C.pick('vanthoff', 'Which of the following is NOT a colligative property?', {'no': {'Vapour pressure': 'depends on the nature of the liquid', 'Boiling point': 'depends on the nature of the liquid', 'Freezing point': 'depends on the nature of the liquid'}, 'yes': {'Osmotic pressure': 'colligative', 'Elevation of boiling point': 'colligative', 'Depression of freezing point': 'colligative', 'Relative lowering of vapour pressure': 'colligative'}}, 'no', '@coll', codes='230514M', extra=2)
# ── end of sets ──
C.bank('Solutions', {'Elevation of boiling point': ('boiling', '@tb'), "van't Hoff factor": ('vanthoff', '@vh'), 'Osmotic pressure': ('osmosis', '@osm'), "Raoult's law": ('raoult', '@raoult'), 'Colligative properties': ('vanthoff', '@effect'),
       'Ideal and non-ideal solutions': ('raoult', '@dev'), 'Types of solutions': ('types', '@type'), "Raoult's law and deviations": ('raoult', '@dev'), 'Relative lowering of vapour pressure': ('raoult', '@rlvp')})
C.write()
