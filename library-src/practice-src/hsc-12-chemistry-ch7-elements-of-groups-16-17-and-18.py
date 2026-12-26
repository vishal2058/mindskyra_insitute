#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 7 – Elements of Groups 16, 17 and 18 (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch7-elements-of-groups-16-17-and-18', 'Elements of Groups 16, 17 and 18')
C.dsl(r"""
K conf :: Valence shell configuration: group 16 $ns^2np^4$ (needs 2 electrons), group 17 $ns^2np^5$ (needs 1), group 18 $ns^2np^6$ (full, He is $1s^2$).
K anom :: The first member of a group (O, F) behaves differently because of its small size, high electronegativity and absence of d orbitals.
K hyd :: Down the group the atom gets bigger, so the bond with hydrogen gets longer and weaker. A weaker bond means less thermal stability, more acidity and more reducing power.
K bde :: Bond dissociation enthalpy normally falls down the group as atoms get bigger. {F2} is an exception: its small atoms bring lone pairs very close and they repel.
K ox :: Oxidation state: H = +1, O = −2 (except in peroxides and with F), F = −1. The sum equals the charge on the species.
K oxy :: Acid strength of chlorine oxoacids rises with the oxidation state of Cl, that is, with the number of O atoms without H: HOCl &lt; {HClO2} &lt; {HClO3} &lt; {HClO4}.
K inter :: Interhalogens are compounds of two halogens, XX′, XX′₃, XX′₅, XX′₇. The bigger, less electronegative halogen X is the central atom. Fluorine is the smallest and most electronegative, so it is never central.
K shape :: Shape = (bond pairs + lone pairs) arranged as far apart as possible (VSEPR). Count the valence electrons of the central atom, subtract those used in bonds, and the rest are lone pairs.
K noble :: Xenon is large, so its outer electrons are held loosely (low ionisation enthalpy). Only Xe forms many compounds, mainly with the most electronegative elements F and O.
K uses :: Match the property with the use: He is light and has the lowest boiling point, Ne gives a red-orange glow, Ar is cheap and inert.
K so2 :: {SO2} is a reducing agent in moist conditions: sulphur goes from +4 to +6. Concentrated {H2SO4} is a dehydrating and oxidising agent.
K cl2 :: Chlorine disproportionates in alkali: part of it is oxidised and part reduced. Cold dilute alkali gives hypochlorite, hot concentrated alkali gives chlorate.

# group16 | Group 16: Oxygen Family
N <p>Members (chalcogens): O, S, Se, Te, Po. Configuration $ns^2np^4$. Po is a radioactive metal.</p><h4>Allotropes</h4><ul><li>S: rhombic (α) and monoclinic (β), both {S8} puckered rings with S–S–S angle 107°.</li><li>Se: red (non-metallic) and grey (metallic). Te: crystalline and amorphous. Po: α and β, both metallic.</li></ul>
N <h4>Hydrides {H2E}</h4><p>Central atom is $sp^3$ with 2 bond pairs and 2 lone pairs: bent shape.</p><table><tr><th>Property</th><th>Order</th></tr><tr><td>Thermal stability</td><td>{H2O} &gt; {H2S} &gt; {H2Se} &gt; {H2Te}</td></tr><tr><td>Acidity and reducing power</td><td>{H2O} &lt; {H2S} &lt; {H2Se} &lt; {H2Te}</td></tr></table>
F Configuration :: ns^2np^4
F Common oxidation states :: -2,\,+2,\,+4,\,+6
T Longer E–H bond: weaker, easier to break, more acidic, more reducing, less stable. One idea gives all four orders.
Q 260519M | Which factors are responsible for the anomalous behaviour of oxygen? (A) small size (B) high electronegativity (C) low O–O bond dissociation energy (D) absence of d orbitals (E) vacant d orbitals
= A, B and D
- A, B and E || C, D and E || B, C and E
c @anom
> The three reasons are small size, high electronegativity and no d orbitals in the valence shell.
> Oxygen is in period 2, so it has only 2s and 2p orbitals: (E) is wrong and (D) is right.
> So A, B and D.
Q 260519M | How many allotropic forms does tellurium have under ordinary conditions?
= 2
- 1 || 3 || 4
c Allotropes are different forms of the same element.
> Tellurium exists as crystalline and amorphous forms, so the number is 2.
Q 260512M | The number of metallic allotropes of polonium is
= 2
- 1 || 3 || 0
c Allotropes are different forms of the same element. Metallic character rises down group 16.
> Polonium, the last member, is a metal and has two forms, α and β.
> Both are metallic, so the number is 2.
Q Y2021 | How many allotropes of selenium are commonly known?
= 2
- 1 || 3 || 5
c Allotropes are different forms of the same element.
> Red selenium is non-metallic and grey selenium is metallic: 2 allotropes.
Q 260419E | In the hydrides of group 16, the number of bond pairs and lone pairs on the chalcogen atom are respectively
= 2 and 2
- 2 and 1 || 1 and 3 || 3 and 1
c @shape
> The chalcogen atom has 6 valence electrons.
> 2 of them are used in two E–H bonds: 2 bond pairs.
> The remaining 4 electrons make 2 lone pairs.
Q 240511M | The hybridisation of the central atom in the hydrides of group 16 elements is
= $sp^3$
- $sp^2$ || $sp$ || $sp^3d$
c @shape
> 2 bond pairs + 2 lone pairs = 4 electron pairs.
> 4 pairs need 4 hybrid orbitals: $sp^3$. The shape is bent because 2 positions hold lone pairs.
Q 250505E | The correct order of acidity of the hydrides of group 16 is
= {H2O} &lt; {H2S} &lt; {H2Se} &lt; {H2Te}
- {H2Te} &lt; {H2Se} &lt; {H2S} &lt; {H2O} || {H2S} &lt; {H2O} &lt; {H2Se} &lt; {H2Te} || {H2O} &lt; {H2Te} &lt; {H2Se} &lt; {H2S}
c @hyd
> From O to Te the atom gets bigger, so the E–H bond gets longer and weaker.
> A weaker bond releases {H+} more easily, so acidity increases from {H2O} to {H2Te}.
Q 250419M | The correct order of thermal stability of the hydrides of group 16 is
= {H2O} &gt; {H2S} &gt; {H2Se} &gt; {H2Te}
- {H2Te} &gt; {H2Se} &gt; {H2S} &gt; {H2O} || {H2S} &gt; {H2O} &gt; {H2Se} &gt; {H2Te} || {H2O} &gt; {H2Te} &gt; {H2Se} &gt; {H2S}
c @hyd
> O–H is the shortest and strongest bond, so {H2O} is hardest to break by heat.
> Bond strength falls down the group, so stability falls in the same order.
Q 260411M | Which group 16 hydride has the highest reducing property?
= {H2Te}
- {H2O} || {H2S} || {H2Se}
c @hyd
> A good reducing agent gives hydrogen easily, so it needs a weak E–H bond.
> Te is the largest of the four, so the Te–H bond is the weakest: {H2Te} is the strongest reducing agent.
Q 230514M | The S–S–S bond angle in the puckered {S8} ring of rhombic sulphur is
= 107°
- 120° || 90° || 180°
c @shape
> Each S atom forms 2 bonds and has 2 lone pairs: $sp^3$.
> Lone pairs push the bonds closer than 109.5°, giving an angle of 107° and a crown-shaped (puckered) ring.
Q 230512M | In which compound does oxygen show an oxidation state of +2?
= {OF2}
- {H2O2} || {H2O} || {O2F2}
c @ox
> F is more electronegative than O, so F is always −1.
> In {OF2}: $x+2(-1)=0$, so $x=+2$.
> In {O2F2} it is +1, in {H2O2} −1 and in {H2O} −2.
Q 250426M | Which statement about oxygen and sulphur is FALSE?
= Oxygen shows oxidation states up to +6
- Oxygen exists as diatomic molecules || Sulphur exists as {S8} molecules || Sulphur can expand its octet
c @anom
> Oxygen has no d orbitals, so it cannot show +4 or +6. Its positive state is at most +2 (in {OF2}). The first statement is false.
> {O2} is diatomic with O=O, sulphur forms {S8}, and sulphur has 3d orbitals to expand its octet: all true.

# compounds16 | Ozone, Sulphur Dioxide, Sulphuric Acid & Oxoacids of Sulphur
N <ul><li><b>Ozone {O3}:</b> bent, 117°, both O–O bonds equal (128 pm) due to resonance; diamagnetic; strong oxidising agent.</li><li><b>{SO2}:</b> bent, sulphur +4; turns acidified {K2Cr2O7} from orange to green; decolourises {KMnO4}.</li><li><b>Contact process:</b> {2SO2 + O2 <=>[V2O5] 2SO3}, then {SO3 + H2SO4 -> H2S2O7} (oleum), then dilute with water.</li><li><b>Conc. {H2SO4}</b> removes water from sugar, leaving black carbon (sugar charcoal).</li></ul>
N <h4>Oxoacids of sulphur</h4><table><tr><th>Name</th><th>Formula</th><th>Note</th></tr><tr><td>Sulphurous</td><td>{H2SO3}</td><td>S = +4</td></tr><tr><td>Sulphuric</td><td>{H2SO4}</td><td>S = +6</td></tr><tr><td>Thiosulphuric</td><td>{H2S2O3}</td><td>has S=S</td></tr><tr><td>Pyrosulphuric (oleum)</td><td>{H2S2O7}</td><td>S–O–S link</td></tr><tr><td>Peroxydisulphuric (Marshall's acid)</td><td>{H2S2O8}</td><td>S–O–O–S link</td></tr></table>
F Contact process :: \ce{2SO2 + O2 <=>[V2O5] 2SO3}
F Oleum :: \ce{SO3 + H2SO4 -> H2S2O7}
F Dichromate test :: \ce{K2Cr2O7 + H2SO4 + 3SO2 -> K2SO4 + Cr2(SO4)3 + H2O}
T “Thio” = one O replaced by S. “Peroxy” = contains O–O. “Pyro” = two molecules joined by losing water.
Q 260520M | The black mass of carbon left when concentrated {H2SO4} dehydrates sugar is called
= sugar charcoal
- coke || lampblack || graphite
c @so2
> {C12H22O11 ->[conc. H2SO4] 12C + 11H2O}
> The acid removes all the water. The carbon left behind is called sugar charcoal.
Q 260413M | In the charring of sugar, concentrated {H2SO4} acts as
= a dehydrating agent
- an oxidising agent || a reducing agent || a catalyst
c @so2
> {C12H22O11 -> 12C + 11H2O}: only water is taken away.
> Removing water is dehydration. (With copper or carbon on heating it acts as an oxidising agent.)
Q 260417M | The catalyst used for {2SO2 + O2 <=> 2SO3} in the contact process is
= {V2O5}
- Fe || Ni || Pt–Rh gauze
c Each industrial process has its own catalyst.
> Contact process ({H2SO4}): {V2O5}.
> Haber process ({NH3}): Fe. Ostwald process ({HNO3}): Pt–Rh. Hydrogenation of oils: Ni.
Q 250419E | The molecular formula of oleum is
= {H2S2O7}
- {H2S2O8} || {H2S2O3} || {H2SO5}
c Oleum is formed when {SO3} is absorbed in concentrated sulphuric acid.
> {SO3 + H2SO4 -> H2S2O7}
> Count the atoms: H 2, S 1 + 1 = 2, O 3 + 4 = 7.
! {H2S2O8} is peroxydisulphuric acid, with one more oxygen.
Q 220811M | In the contact process, oleum is formed by
= absorbing {SO3} in 98% {H2SO4}
- dissolving {SO3} in water || oxidising {SO2} with air || burning sulphur in air
c Oleum is formed when {SO3} is absorbed in concentrated sulphuric acid.
> Direct mixing of {SO3} with water gives a dense acid fog that is hard to condense, so it is avoided.
> {SO3} is absorbed in 98% {H2SO4}: {SO3 + H2SO4 -> H2S2O7}.
Q 260512E | The formula of peroxydisulphuric acid is
= {H2S2O8}
- {H2S2O7} || {H2SO5} || {H2S2O3}
c “Disulphuric” means two S atoms. “Peroxy” means an O–O link.
> Structure: {HO3S-O-O-SO3H}. Count O: 3 + 2 + 3 = 8. So {H2S2O8}.
> {H2SO5} is peroxymonosulphuric acid (one S).
Q 250422M | In thiosulphuric acid, {H2S2O3}, the bonds between sulphur and oxygen are
= two S–O single and one S=O double
- three S=O double || one S–O single and two S=O double || three S–O single
c “Thio” acid: one =O of the parent acid is replaced by =S.
> {H2SO4} has 2 S–OH and 2 S=O bonds.
> Replace one S=O by S=S. Left: 2 S–OH (single) and 1 S=O (double).
Q 201012M | Which oxoacid of sulphur contains an S=S linkage?
= {H2S2O3}
- {H2S2O7} || {H2S2O8} || {H2SO3}
c “Thio” acid: one =O of the parent acid is replaced by =S.
> {H2S2O3} is thiosulphuric acid: the central S is joined to another S by a double bond.
> {H2S2O7} has S–O–S, {H2S2O8} has S–O–O–S and {H2SO3} has only one S.
Q 201020M | When {SO2} is passed through acidified {K2Cr2O7}, the green product formed is
= {Cr2(SO4)3}
- {CrO3} || {K2CrO4} || {CrO2Cl2}
c @so2
> {K2Cr2O7 + H2SO4 + 3SO2 -> K2SO4 + Cr2(SO4)3 + H2O}
> Cr is reduced from +6 (orange) to +3 (green). This is a test for {SO2}.
Q 260413E | The O–O bond length in ozone is
= 128 pm
- 148 pm || 121 pm || 110 pm
c Ozone is a resonance hybrid of two structures, so both its O–O bonds are equal and lie between a single and a double bond.
> O=O in {O2} is 121 pm and O–O in {H2O2} is 148 pm.
> The bond in {O3} lies between them: 128 pm.
Q 250425M | Which statement about ozone is INCORRECT?
= It is a linear molecule
- It is a powerful oxidising agent || Both its O–O bonds are equal || It protects the earth from UV rays
c Ozone is a resonance hybrid of two structures, so both its O–O bonds are equal and lie between a single and a double bond.
> The central O has one lone pair, which bends the molecule to 117°. So “linear” is wrong.
> The other three statements are correct.
Q 250419E | Which statement about {O2} and {O3} is correct?
= {O2} is paramagnetic and {O3} is diamagnetic
- {O2} is diamagnetic and {O3} is paramagnetic || Both are paramagnetic || Both are diamagnetic
c A molecule with unpaired electrons is paramagnetic. If all electrons are paired it is diamagnetic.
> {O2} has 2 unpaired electrons in π* orbitals: paramagnetic.
> {O3} has all its electrons paired: diamagnetic.
Q 260418E | In which reaction does ozone act as a reducing agent?
= {H2O2 + O3 -> H2O + 2O2}
- {PbS + 4O3 -> PbSO4 + 4O2} || {2KI + H2O + O3 -> 2KOH + I2 + O2} || {NO + O3 -> NO2 + O2}
c A reducing agent removes oxygen from the other substance (or gives electrons to it).
> PbS → {PbSO4}, {I-} → {I2} and NO → {NO2} are oxidations, so ozone is the oxidising agent there.
> {H2O2} is changed to {H2O}: it loses oxygen, so it is reduced. Here ozone acts as the reducing agent.

# group17 | Group 17: Halogens & Hydrogen Halides
N <p>F, Cl (gases), Br (liquid), I (solid), At (radioactive). Configuration $ns^2np^5$. Common oxidation state −1; Cl, Br and I also show +1, +3, +5, +7. <b>F shows only −1.</b></p><table><tr><th>Property</th><th>Order</th></tr><tr><td>Bond dissociation enthalpy</td><td>{Cl2} &gt; {Br2} &gt; {F2} &gt; {I2}</td></tr><tr><td>Electron gain enthalpy (−ve)</td><td>Cl &gt; F &gt; Br &gt; I</td></tr><tr><td>Oxidising power</td><td>{F2} &gt; {Cl2} &gt; {Br2} &gt; {I2}</td></tr><tr><td>Acid strength of HX</td><td>HF &lt; HCl &lt; HBr &lt; HI</td></tr><tr><td>Thermal stability of HX</td><td>HF &gt; HCl &gt; HBr &gt; HI</td></tr></table>
F Cold, dilute alkali :: \ce{2NaOH + Cl2 -> NaCl + NaOCl + H2O}
F Hot, conc. alkali :: \ce{6NaOH + 3Cl2 -> 5NaCl + NaClO3 + 3H2O}
T Two exceptions to learn: F–F bond is weaker than Cl–Cl, and Cl has a more negative electron gain enthalpy than F. Both are because F is too small.
Q 260514E | The correct order of bond dissociation enthalpy of halogens is
= {Cl2} &gt; {Br2} &gt; {F2} &gt; {I2}
- {F2} &gt; {Cl2} &gt; {Br2} &gt; {I2} || {I2} &gt; {Br2} &gt; {Cl2} &gt; {F2} || {Cl2} &gt; {F2} &gt; {Br2} &gt; {I2}
c @bde
> From Cl to I the bond gets longer and weaker: {Cl2} (243) &gt; {Br2} (193) &gt; {I2} (151 kJ mol⁻¹).
> {F2} (159) is weak because its lone pairs repel. It falls between {Br2} and {I2}.
Q 260515M | Which halogen molecule has the highest bond dissociation enthalpy?
= {Cl2}
- {F2} || {Br2} || {I2}
c @bde
> Expected: {F2}, but strong repulsion between lone pairs on the small F atoms weakens the bond.
> So the maximum shifts to {Cl2}.
Q 250505E | Which halogen always shows the oxidation state −1 in its compounds?
= F
- Cl || Br || I
c @ox
> Fluorine is the most electronegative element, so no other element can take electrons from it.
> It also has no d orbitals, so it cannot show +3, +5 or +7. It is always −1.
Q 250420M | Which statement about fluorine is FALSE?
= It forms several oxoacids
- It has the highest electronegativity || It has no d orbitals in its valence shell || Its hydride is a liquid because of hydrogen bonding
c @anom
> Fluorine forms only one oxoacid, HOF. So the first statement is false.
> The rest are true. HF boils at 293 K because of strong hydrogen bonds.
Q 230514E | Which element is a liquid at room temperature?
= Bromine
- Chlorine || Iodine || Fluorine
c van der Waals forces increase with molecular size, so the halogens change from gas to liquid to solid down the group.
> {F2} and {Cl2}: gases. {Br2}: reddish-brown liquid. {I2}: solid.
Q 240502M | Which element has the outer electronic configuration $ns^2np^5$?
= Chlorine
- Sulphur || Argon || Phosphorus
c @conf
> $2+5=7$ valence electrons, so the element is in group 17.
> Chlorine ($3s^23p^5$) is in group 17. S is in 16, Ar in 18 and P in 15.
Q 230511E | Which of the following is the weakest acid?
= HF
- HCl || HBr || HI
c @hyd
> H–F is the shortest and strongest bond in the series, so it breaks least easily in water.
> So HF is the weakest acid, although F is the most electronegative.
! Do not judge halogen acids by electronegativity. Judge by bond strength.
Q 220807M | Which hydrogen halide is thermally the least stable?
= HI
- HF || HCl || HBr
c @hyd
> Iodine is the largest, so the H–I bond is the longest and weakest.
> It breaks most easily on heating.
Q 260512M | Which of the halogens {F2}, {Cl2}, {Br2}, {I2} undergo disproportionation?
= {Cl2}, {Br2} and {I2}
- {F2} and {Cl2} only || {F2} only || all four
c In disproportionation the same element is oxidised and reduced at the same time, so it must be able to show both positive and negative states.
> {Cl2}, {Br2} and {I2} can go to −1 and also to positive states (+1, +5).
> F has no positive state, so {F2} cannot disproportionate.
Q 220810E | The products of the reaction of chlorine with hot concentrated NaOH are
= {NaCl}, {NaClO3} and {H2O}
- NaCl, NaOCl and {H2O} || {NaClO4} and {H2O} || {NaOCl} and {H2}
c @cl2
> {6NaOH + 3Cl2 -> 5NaCl + NaClO3 + 3H2O}
> Cl goes from 0 to −1 (NaCl) and +5 ({NaClO3}).
! NaOCl is formed with <b>cold dilute</b> NaOH.
Q 210921E | The average oxidation state of iodine in {I3-} is
= $-\dfrac13$
- −1 || 0 || −3
c @ox
> Three iodine atoms share a total charge of −1.
> $3x=-1$, so $x=-\dfrac13$. (Actually {I3-} is {I2} + {I-}: two atoms at 0 and one at −1.)

# oxoacids17 | Oxoacids of Halogens & Interhalogen Compounds
N <h4>Oxoacids of chlorine</h4><table><tr><th>Acid</th><th>Formula</th><th>State of Cl</th><th>Lone pairs on Cl</th></tr><tr><td>Hypochlorous</td><td>HOCl</td><td>+1</td><td>3</td></tr><tr><td>Chlorous</td><td>{HClO2}</td><td>+3</td><td>2</td></tr><tr><td>Chloric</td><td>{HClO3}</td><td>+5</td><td>1</td></tr><tr><td>Perchloric</td><td>{HClO4}</td><td>+7</td><td>0</td></tr></table><p>Acid strength and thermal stability increase down this table.</p>
N <h4>Interhalogens</h4><table><tr><th>Type</th><th>Examples</th><th>Shape</th></tr><tr><td>XX′</td><td>ClF, BrF, ICl</td><td>Linear</td></tr><tr><td>XX′₃</td><td>{ClF3}, {BrF3}, {ICl3}</td><td>Bent T</td></tr><tr><td>XX′₅</td><td>{ClF5}, {BrF5}, {IF5}</td><td>Square pyramidal</td></tr><tr><td>XX′₇</td><td>{IF7}</td><td>Pentagonal bipyramidal</td></tr></table>
F Acid strength :: \ce{HOCl}<\ce{HClO2}<\ce{HClO3}<\ce{HClO4}
F Oxidation state in HClOₙ :: x=2n-1
F Perhalate oxidising power :: \ce{BrO4-}>\ce{IO4-}>\ce{ClO4-}
T For {HClO_n} the state of Cl is $2n-1$: n = 1, 2, 3, 4 gives +1, +3, +5, +7.
Q 260515E | Which halogen never acts as the central atom in interhalogen compounds?
= F
- Cl || Br || I
c @inter
> The central atom must be the larger and less electronegative halogen.
> F is the smallest and most electronegative and has no d orbitals. So it is always outside.
Q 260513M | Which of the following is chlorous acid?
= {HClO2}
- HOCl || {HClO3} || {HClO4}
c Names of oxoacids: hypo…ous (+1), …ous (+3), …ic (+5), per…ic (+7).
> “Chlorous” means Cl = +3.
> In {HClO2}: $1+x+2(-2)=0$, so $x=+3$. Correct.
Q 260419M | In which oxoacid does chlorine show the +3 state?
= {HClO2}
- HOCl || {HClO3} || {HClO4}
c @ox
f $x=2n-1$ for {HClO_n}
> HOCl: +1. {HClO2}: $2(2)-1=+3$. {HClO3}: +5. {HClO4}: +7.
Q 250422E | The molecular formula of the halous acid of chlorine is
= {HClO2}
- HOCl || {HClO3} || {HClO4}
c Names of oxoacids: hypo…ous (+1), …ous (+3), …ic (+5), per…ic (+7).
> Halous acid has the general formula {HXO2} with X = +3.
> For chlorine it is {HClO2}.
Q 260418E | The oxidation state of chlorine in its weakest oxoacid is
= +1
- +3 || +5 || +7
c @oxy
> The weakest oxoacid is the one with the fewest oxygen atoms: HOCl.
> $1+(-2)+x=0$, so $x=+1$.
Q 250426M | How many oxygen atoms are bonded to chlorine in its strongest oxoacid?
= 4
- 1 || 2 || 3
c @oxy
> The strongest oxoacid of chlorine is {HClO4}, with Cl = +7.
> Cl is joined to 4 oxygen atoms: 3 Cl=O and 1 Cl–OH.
Q 230510M | Which of the following is the strongest oxoacid?
= {HClO4}
- HOCl || {HClO2} || {HClO3}
c @oxy
> More oxygen atoms pull electrons away from the O–H bond, so {H+} leaves more easily.
> {ClO4-} is also very stable because its charge is spread over 4 oxygen atoms.
Q 201013M | Which oxoacid of chlorine has the highest thermal stability?
= {HClO4}
- HOCl || {HClO2} || {HClO3}
c Thermal stability of chlorine oxoacids rises with the number of Cl–O bonds and the oxidation state of Cl.
> The number of Cl–O bonds increases: HOCl 1, {HClO2} 2, {HClO3} 3, {HClO4} 4.
> So {HClO4} is the most stable.
Q 201015M | Which oxoacid of chlorine has no lone pair of electrons on the chlorine atom?
= {HClO4}
- HOCl || {HClO2} || {HClO3}
c @shape
> Cl has 7 valence electrons. In {HClO4} it forms 3 Cl=O (6 electrons) and 1 Cl–O (1 electron): all 7 are used.
> So no lone pair is left.
Q 201012E | The number of lone pairs on chlorine in chlorous acid is
= 2
- 1 || 3 || 0
c @shape
> {HClO2} is H–O–Cl=O.
> Cl uses 1 electron for Cl–O and 2 for Cl=O: 3 of its 7 electrons.
> 4 electrons remain = 2 lone pairs.
Q 250422E | Which halogen forms the maximum number of oxoacids?
= Cl
- F || Br || I
c @oxy
> F forms only HOF.
> Cl forms all four: HOCl, {HClO2}, {HClO3} and {HClO4}. Stable bromous and iodous acids are not known.
Q 250425M | Which of the following oxoacids of fluorine exists?
= HOF
- {HFO2} || {HFO3} || {HFO4}
c @anom
> F cannot show positive oxidation states or form more than one bond, because it has no d orbitals and the highest electronegativity.
> So only HOF (hypofluorous acid) is known.
Q 260413M | The decreasing order of oxidising power of perhalate ions is
= {BrO4-} &gt; {IO4-} &gt; {ClO4-}
- {ClO4-} &gt; {BrO4-} &gt; {IO4-} || {IO4-} &gt; {BrO4-} &gt; {ClO4-} || {BrO4-} &gt; {ClO4-} &gt; {IO4-}
c Oxidising power is compared with standard reduction potentials. A higher value means a stronger oxidising agent.
> $E^\circ$: {BrO4-} 1.74 V, {IO4-} 1.65 V, {ClO4-} 1.19 V.
> So the order is {BrO4-} &gt; {IO4-} &gt; {ClO4-}. It is not a regular group trend, so learn it.
Q 260418M | Which of the following has a square pyramidal structure?
= {BrF5}
- {ClF3} || {IF7} || ICl
c @shape
> Br has 7 valence electrons. 5 are used in bonds, 2 are left = 1 lone pair.
> 5 bond pairs + 1 lone pair = 6 pairs, octahedral arrangement with one corner empty: square pyramidal.
> {ClF3} is bent T, {IF7} pentagonal bipyramidal, ICl linear.
Q 250423E | Which interhalogen compound is a liquid at room temperature?
= {BrF3}
- ClF || {ICl3} || IBr
c The physical state of an interhalogen depends on its molar mass: light ones are gases, heavy ones are solids.
> ClF is a gas. {ICl3} (orange) and IBr (black) are solids.
> {BrF3} is a yellow-green liquid.
Q 201016M | Which pair of halogens forms an interhalogen of the type XX′₇?
= I and F
- Br and F || Cl and F || I and Cl
c @inter
> Seven atoms must fit round the central atom. This needs the largest central atom (I) and the smallest outer atom (F).
> Only {IF7} is known.
Q 260411M | Which of the following is NOT a characteristic of interhalogen compounds?
= They are paramagnetic
- They are covalent || They are more reactive than halogens (except {F2}) || They are strong oxidising agents
c @inter
> All electrons in interhalogens are paired, so they are <b>dia</b>magnetic. The first statement is wrong.
> They are covalent, and the X–X′ bond is weaker than X–X, so they are more reactive.
Q 210924E | In which compound does chlorine show its highest oxidation state?
= {Cl2O7}
- {ClO2} || {HClO3} || {Cl2O}
c @ox
> {Cl2O7}: $2x+7(-2)=0$, so $x=+7$, the maximum for group 17.
> {ClO2} +4, {HClO3} +5, {Cl2O} +1.
Q 240502E | In which compound does chlorine show the +5 oxidation state?
= {KClO3}
- {KClO4} || NaOCl || {NaClO2}
c @ox
> {KClO3}: $1+x+3(-2)=0$, so $x=+5$.
> {KClO4} +7, NaOCl +1, {NaClO2} +3.

# group18 | Group 18: Noble Gases & Xenon Compounds
N <p>He, Ne, Ar, Kr, Xe, Rn. Full valence shell, so they are monoatomic and have very low reactivity.</p><h4>Xenon compounds</h4><table><tr><th>Compound</th><th>Lone pairs on Xe</th><th>Hybridisation</th><th>Shape</th></tr><tr><td>{XeF2}</td><td>3</td><td>$sp^3d$</td><td>Linear</td></tr><tr><td>{XeF4}</td><td>2</td><td>$sp^3d^2$</td><td>Square planar</td></tr><tr><td>{XeF6}</td><td>1</td><td>$sp^3d^3$</td><td>Distorted octahedral</td></tr><tr><td>{XeO3}</td><td>1</td><td>$sp^3$</td><td>Trigonal pyramidal</td></tr><tr><td>{XeOF4}</td><td>1</td><td>$sp^3d^2$</td><td>Square pyramidal</td></tr></table>
N <h4>Uses</h4><ul><li><b>He:</b> balloons, cooling MRI magnets, supersonic wind tunnels, diving gas with {O2}.</li><li><b>Ne:</b> advertising signs. <b>Ar:</b> electric bulbs (with {N2}), welding.</li><li><b>Kr:</b> miner's cap lamps. <b>Rn:</b> treatment of cancer.</li></ul>
F Lone pairs on Xe :: \dfrac{8-(\text{electrons used in bonds})}{2}
F Oxidation state in XeOF₄ :: x+(-2)+4(-1)=0\Rightarrow x=+6
F Bartlett's compound :: \ce{Xe + PtF6 -> Xe+[PtF6]-}
M Xe has 8 valence electrons.
M Each F uses 1 and each O uses 2.
M Left over electrons ÷ 2 = lone pairs. Then use VSEPR.
T {XeF2}, {XeF4}, {XeF6} have 3, 2, 1 lone pairs. Shapes: line, square, distorted octahedron.
Q 250426E | The oxidation state of Xe in {XeOF4} is
= +6
- +4 || +8 || +2
c @ox
> O = −2 and F = −1.
> $x+(-2)+4(-1)=0$, so $x=+6$.
Q 260411E | The structures of {XeF4}, {XeF6}, {XeOF4} and {XeO3} are respectively
= square planar, distorted octahedral, square pyramidal, trigonal pyramidal
- tetrahedral, octahedral, square pyramidal, planar || square planar, octahedral, trigonal bipyramidal, trigonal planar || square pyramidal, distorted octahedral, square planar, trigonal pyramidal
c @shape
f $\text{lone pairs}=\dfrac{8-\text{electrons used in bonds}}{2}$
> {XeF4}: $(8-4)/2=2$ lone pairs + 4 bonds → square planar.
> {XeF6}: $(8-6)/2=1$ lone pair + 6 bonds → distorted octahedral.
> {XeOF4}: $(8-2-4)/2=1$ lone pair + 5 bonded atoms → square pyramidal.
> {XeO3}: $(8-6)/2=1$ lone pair + 3 bonded atoms → trigonal pyramidal.
Q 201020E | Which inert gas is used for filling balloons?
= Helium
- Argon || Krypton || Neon
c @uses
> Helium is very light and does not burn.
> Hydrogen is lighter but it is inflammable, so helium is preferred.
Q 201020M | Which noble gas is used in miner's cap lamps?
= Krypton
- Helium || Radon || Neon
c @uses
> Krypton gives a bright white light with little loss of heat, so it is used in miner's cap lamps.
Q 220808M | Which gases are used to fill electric bulbs?
= Argon and nitrogen
- Helium and oxygen || Neon and hydrogen || Radon and nitrogen
c @uses
> The hot filament burns if oxygen is present, so an inert gas is needed.
> A mixture of argon and nitrogen is cheap and unreactive.
Q 210922E | Which of the following is a use of argon?
= Providing an inert atmosphere in welding
- Filling weather balloons || Treating cancer || Cooling the magnets of MRI machines
c @uses
> Argon keeps air away from hot metal during arc welding.
> Balloons and MRI magnets use helium; radon is used for cancer.
""")
# ── more dated PYQs and practice sets ──
OXS = {'{H2SO4}': ('+6', '$2(+1)+x+4(-2)=0$ > $x=+6$'), '{H2SO3}': ('+4', '$2(+1)+x+3(-2)=0$ > $x=+4$'), '{H2S}': ('−2', '$2(+1)+x=0$ > $x=-2$'), '{SF6}': ('+6', '$x+6(-1)=0$ > $x=+6$'), '{S2Cl2}': ('+1', '$2x+2(-1)=0$ > $x=+1$'), '{S8}': ('0', 'It is the free element. > So the oxidation state is 0.'), '{H2S2O7}': ('+6', '$2(+1)+2x+7(-2)=0$ > $x=+6$'), '{SO2}': ('+4', '$x+2(-2)=0$ > $x=+4$'), '{SCl2}': ('+2', '$x+2(-1)=0$ > $x=+2$')}
C.ask('compounds16', 'The oxidation state of sulphur in @ is', OXS, '@ox')
OXC = {'HOCl': '+1', '{HClO2}': '+3', '{HClO3}': '+5', '{HClO4}': '+7', '{ClO2}': '+4', '{Cl2O}': '+1', '{Cl2O7}': '+7', '{ClF3}': '+3', 'HCl': '−1', '{NaClO3}': '+5', '{ClF5}': '+5'}
C.ask('oxoacids17', 'The oxidation state of chlorine in @ is', {k: (v, f'Take H or Na = +1, O = −2, F = −1. > The sum must be zero, so Cl = {v}.') for k, v in OXC.items()}, '@ox')
OXX = {'{XeF2}': ('+2', '$x+2(-1)=0$'), '{XeF4}': ('+4', '$x+4(-1)=0$'), '{XeF6}': ('+6', '$x+6(-1)=0$'), '{XeO3}': ('+6', '$x+3(-2)=0$'), '{XeO4}': ('+8', '$x+4(-2)=0$'), '{XeO2F2}': ('+6', '$x+2(-2)+2(-1)=0$'), '{XeOF2}': ('+4', '$x+(-2)+2(-1)=0$')}
C.ask('group18', 'The oxidation state of xenon in @ is', {k: (a, f'{b} > $x={a}$') for k, (a, b) in OXX.items()}, '@ox')
SH = {'{XeF2}': ('Linear', '2 bond pairs + 3 lone pairs. > The three lone pairs take the middle positions, so F–Xe–F is a straight line.'), '{XeF4}': ('Square planar', '4 bond pairs + 2 lone pairs. > The lone pairs are above and below the plane.'), '{XeF6}': ('Distorted octahedral', '6 bond pairs + 1 lone pair. > The lone pair distorts the octahedron.'), '{XeO3}': ('Trigonal pyramidal', '3 bonded atoms + 1 lone pair. > Shape like ammonia.'), '{XeOF4}': ('Square pyramidal', '5 bonded atoms + 1 lone pair. > One corner of the octahedron is a lone pair.')}
C.ask('group18', 'The shape of @ is', SH, '@shape')
LP = {'{XeF2}': ('3', '$(8-2)/2=3$'), '{XeF4}': ('2', '$(8-4)/2=2$'), '{XeF6}': ('1', '$(8-6)/2=1$'), '{XeO3}': ('1', '$(8-6)/2=1$'), '{XeO4}': ('0', '$(8-8)/2=0$'), '{XeOF4}': ('1', '$(8-2-4)/2=1$')}
C.ask('group18', 'The number of lone pairs of electrons on xenon in @ is', {k: (a, f'Xe has 8 valence electrons. F uses 1, O uses 2. > {b}') for k, (a, b) in LP.items()}, '@shape', f=r'$\dfrac{8-\text{electrons used in bonds}}{2}$')
IH = {'ClF': ('Linear', '1 bond pair and 3 lone pairs on Cl. > Two atoms always lie on a line.'), '{BrF3}': ('Bent T-shape', '3 bond pairs + 2 lone pairs. > Lone pairs push the bonds into a bent T.'), '{IF5}': ('Square pyramidal', '5 bond pairs + 1 lone pair. > One corner of the octahedron is a lone pair.'), '{IF7}': ('Pentagonal bipyramidal', '7 bond pairs, no lone pair. > 5 in a plane, 1 above and 1 below.'), '{ClF5}': ('Square pyramidal', '5 bond pairs + 1 lone pair. > One corner of the octahedron is a lone pair.')}
C.ask('oxoacids17', 'The shape of the interhalogen compound @ is', IH, '@shape')
US = {'Helium': ('Filling balloons and cooling MRI magnets', 'It is light, does not burn and has the lowest boiling point.'), 'Neon': ('Advertising signs', 'It gives a red-orange glow in a discharge tube.'), 'Argon': ('Inert atmosphere in arc welding', 'It is cheap and does not react with hot metal.'), 'Krypton': ('Miner’s cap lamps', 'It gives a bright white light.'), 'Radon': ('Treatment of cancer', 'It is radioactive.')}
C.ask('group18', 'Which of the following is a use of @?', US, '@uses')
GP = {'halogen': {'Fluorine': 'group 17', 'Bromine': 'group 17', 'Iodine': 'group 17', 'Astatine': 'group 17'}, 'chalcogen': {'Oxygen': 'group 16', 'Selenium': 'group 16', 'Tellurium': 'group 16', 'Polonium': 'group 16', 'Sulphur': 'group 16'}, 'noble gas': {'Neon': 'group 18', 'Argon': 'group 18', 'Krypton': 'group 18', 'Radon': 'group 18'}}
for t in GP: C.pick('group16' if t == 'chalcogen' else 'group17' if t == 'halogen' else 'group18', f'Which of the following is a {t}?', GP, t, '@conf', extra=3)
OA = {'Sulphurous acid': '{H2SO3}', 'Sulphuric acid': '{H2SO4}', 'Thiosulphuric acid': '{H2S2O3}', 'Pyrosulphuric acid': '{H2S2O7}', 'Peroxydisulphuric acid': '{H2S2O8}', 'Peroxymonosulphuric acid': '{H2SO5}'}
C.ask('compounds16', 'The molecular formula of @ is', {k.lower(): (v, f'{k} is {v}. > “Thio” adds S, “peroxy” adds O–O and “pyro” joins two molecules with loss of water.') for k, v in OA.items()}, 'The name of an oxoacid of sulphur shows its structure.')
OH = {'Hypochlorous acid': 'HOCl', 'Chlorous acid': '{HClO2}', 'Chloric acid': '{HClO3}', 'Perchloric acid': '{HClO4}'}
C.ask('oxoacids17', 'The formula of @ is', {k.lower(): (v, 'hypo…ous = +1, …ous = +3, …ic = +5, per…ic = +7. > ' + f'So {k.lower()} is {v}.') for k, v in OH.items()}, 'Names of oxoacids follow the oxidation state of the halogen.')
RX = {'Chlorine + cold dilute NaOH': ('{NaCl + NaOCl + H2O}', '{2NaOH + Cl2 -> NaCl + NaOCl + H2O} > Cl goes from 0 to −1 and +1.'), 'Chlorine + hot concentrated NaOH': ('{NaCl + NaClO3 + H2O}', '{6NaOH + 3Cl2 -> 5NaCl + NaClO3 + 3H2O} > Cl goes from 0 to −1 and +5.'), 'Chlorine + excess ammonia': ('{NH4Cl + N2}', '{8NH3 + 3Cl2 -> 6NH4Cl + N2} > Ammonia is in excess, so {NH4Cl} forms.'), 'Excess chlorine + ammonia': ('{NCl3 + HCl}', '{NH3 + 3Cl2 -> NCl3 + 3HCl} > {NCl3} is explosive.'), 'Chlorine + dry slaked lime': ('{Ca(OCl)2 + CaCl2 + H2O}', '{2Ca(OH)2 + 2Cl2 -> Ca(OCl)2 + CaCl2 + 2H2O} > This gives bleaching powder.')}
C.ask('group17', 'The products of the reaction “@” are', RX, 'The products of chlorine depend on the temperature, the concentration and which reactant is in excess.')
XR = {'{Xe + F2} (excess Xe, 673 K, 1 bar)': ('{XeF2}', 'Excess xenon gives the lowest fluoride.'), '{Xe + F2} (1 : 5, 873 K, 7 bar)': ('{XeF4}', 'A 1 : 5 ratio gives the tetrafluoride.'), '{Xe + F2} (1 : 20, 573 K, 60–70 bar)': ('{XeF6}', 'A large excess of fluorine and high pressure give the hexafluoride.'), '{XeF6 + 3H2O}': ('{XeO3}', '{XeF6 + 3H2O -> XeO3 + 6HF} > Complete hydrolysis gives the oxide.'), '{XeF6 + H2O} (partial hydrolysis)': ('{XeOF4}', '{XeF6 + H2O -> XeOF4 + 2HF}')}
C.ask('group18', 'The xenon compound formed from @ is', XR, 'The amount of fluorine or water decides which xenon compound is formed.')
for t, q, r_, w, s in [('group16', 'The hydride of group 16 with the highest boiling point is', '{H2O}', ['{H2S}', '{H2Se}', '{H2Te}'], '{H2O} molecules form strong hydrogen bonds because O is small and highly electronegative.'), ('group16', 'The weakest acid among the hydrides of group 16 is', '{H2O}', ['{H2S}', '{H2Se}', '{H2Te}'], 'O–H is the strongest bond of the four, so {H+} leaves least easily.'), ('group17', 'The strongest oxidising agent among the halogens is', '{F2}', ['{Cl2}', '{Br2}', '{I2}'], 'The F–F bond is weak and {F-} is strongly hydrated, so {F2} accepts electrons most easily.'), ('group17', 'The halogen with the most negative electron gain enthalpy is', 'Chlorine', ['Fluorine', 'Bromine', 'Iodine'], 'Fluorine should be first, but its very small 2p shell repels the new electron. So chlorine is highest.'), ('group17', 'The strongest reducing agent among the hydrogen halides is', 'HI', ['HF', 'HCl', 'HBr'], 'H–I is the weakest bond, so HI gives hydrogen most easily.'), ('group17', 'The hydrogen halide with the highest thermal stability is', 'HF', ['HCl', 'HBr', 'HI'], 'H–F is the shortest and strongest bond.'), ('group17', 'The hydrogen halide that is a liquid near room temperature because of hydrogen bonds is', 'HF', ['HCl', 'HBr', 'HI'], 'Only F is small and electronegative enough to form strong H-bonds. HF boils at 293 K.'), ('group18', 'The noble gas with the lowest boiling point is', 'Helium', ['Neon', 'Argon', 'Krypton'], 'Helium is the smallest, so its van der Waals forces are the weakest (4.2 K).'), ('group18', 'The most abundant noble gas in dry air is', 'Argon', ['Helium', 'Neon', 'Krypton'], 'Argon is about 0.93% of air by volume.'), ('compounds16', 'The bond angle in ozone is', '117°', ['180°', '104.5°', '90°'], 'The lone pair on the central O bends the molecule to 117°.')]:
    C.add(t, 'P', q, r_, w, 'Trends in a group follow from atomic size and bond strength. Learn the exceptions separately.', None, [s, f'So the answer is {r_}.'])
# ── end of sets ──
C.bank('Elements of Groups 16, 17 and 18', {'Oxoacids of sulfur': ('compounds16', '@ox'), 'Xenon compounds': ('group18', '@shape'), 'Hydrogen halides': ('group17', '@hyd'), 'Interhalogen compounds': ('oxoacids17', '@shape'), 'Noble gases': ('group18', '@noble'), 'Chlorine': ('group17', 'Moist chlorine gives nascent oxygen: {Cl2 + H2O -> 2HCl + [O]}. The nascent oxygen bleaches coloured matter.'),
       'Group 17: anomalous behaviour of fluorine': ('group17', '@anom'), 'Group 18: uses of noble gases': ('group18', '@uses'), 'Group 17: oxoacids': ('oxoacids17', '@anom'), 'Group 18: chemical properties': ('group18', '@noble'), 'Group 16: general characteristics': ('group16', '@conf'), 'Group 17: chemical properties': ('group17', 'Reactivity of halogens with hydrogen falls down the group: {F2} reacts even in the dark at very low temperature, {I2} only on heating.')})
C.write()
