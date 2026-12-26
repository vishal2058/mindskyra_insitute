#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 13 – Amines (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch13-amines', 'Amines')
C.dsl(r"""
K cls :: Class of an amine = number of carbon groups on <b>nitrogen</b> (not on carbon): 1° {RNH2}, 2° {R2NH}, 3° {R3N}. Four groups on N give a quaternary ammonium salt.
K bp :: N–H bonds allow hydrogen bonding. For isomers: 1° (two N–H) &gt; 2° (one) &gt; 3° (none). O–H bonds are more polar than N–H, so alcohols boil higher than amines.
K gab :: Gabriel phthalimide synthesis makes only pure <b>primary aliphatic</b> amines. Aryl halides do not react with potassium phthalimide.
K red :: Nitriles, amides and nitro compounds are reduced to amines. R–CN gives an amine with one carbon more than RX; {RCONH2} keeps the number of carbons.
K hof :: Hofmann degradation: amide + {Br2} + KOH gives a primary amine with <b>one carbon less</b>, because C=O is lost as carbonate.
K basic :: Basic strength depends on how easily N gives its lone pair. Alkyl groups increase it; an aromatic ring decreases it because the lone pair spreads into the ring. Large $K_b$ = small $\text{p}K_b$ = strong base.
K carb :: Carbylamine test: primary amine (aliphatic or aromatic) + {CHCl3} + alcoholic KOH gives a foul-smelling isocyanide. 2° and 3° amines do not.
K hins :: Hinsberg's reagent is benzenesulphonyl chloride, {C6H5SO2Cl}. 1° amine: product dissolves in KOH. 2°: product does not dissolve in KOH. 3°: no reaction.
K exh :: Exhaustive alkylation: excess RX converts an amine step by step to 2°, 3° and finally a quaternary ammonium salt.
K elim :: Hofmann elimination: a quaternary ammonium hydroxide on heating gives a tertiary amine and the <b>least substituted</b> alkene (opposite of Saytzeff).
K diaz :: Primary aromatic amines with {HNO2} at 273–278 K give diazonium salts, {ArN2+Cl-}. The –{N2+} group is then replaced or coupled.
K hno2 :: With nitrous acid: 1° aliphatic → alcohol + {N2} gas; 1° aromatic (273 K) → diazonium salt; 2° → yellow oily N-nitrosoamine; 3° aliphatic → salt.

# class | Classification, Names & Physical Properties
N <ul><li>{(CH3)2CH-NH2} isopropylamine is <b>1°</b>, although the carbon is secondary.</li><li>Isomers of {C3H9N}: propan-1-amine, propan-2-amine (1°), N-methylethanamine (2°), N,N-dimethylmethanamine (3°).</li><li>Quaternary salts have covalent bonds in the cation and an ionic bond with the anion.</li></ul>
F Boiling point :: 1^\circ>2^\circ>3^\circ\ \text{(isomers)}
F Boiling point, solubility :: \text{alcohol}>\text{amine}>\text{alkane}
F Saturated amines :: \ce{C_{n}H_{2n+3}N}
T Classify by looking at N only: count how many carbons are joined to it.
Q 260520M | Which compound has the highest boiling point?
= Butan-1-ol
- Butan-1-amine || N-Ethylethanamine || N,N-Dimethylethanamine
c @bp
> The O–H bond is more polar than N–H, so butan-1-ol has the strongest hydrogen bonds (391 K).
> Among the amines: 1° (351 K) &gt; 2° (329 K) &gt; 3° (311 K).
Q 260416E | Tertiary amines have the lowest boiling points among isomeric amines because
= they have no N–H bond to form hydrogen bonds with each other
- they have the largest molar mass || they are ionic || they have two N–H bonds
c @bp
> Hydrogen bonding needs H joined to N.
> 1° has two N–H, 2° has one, 3° has none. So 3° molecules are held only by weak forces.
Q 260515M | The structure of phenylmethanamine is
= {C6H5-CH2-NH2}
- {C6H5-NH2} || {C6H5-NH-CH3} || {CH3-C6H4-NH2}
c In the name, “phenyl” is a group on “methanamine” ({CH3NH2}).
> Replace one H of the {CH3} group by phenyl: {C6H5-CH2-NH2} (benzylamine).
> {C6H5NHCH3} is N-methylaniline and {CH3C6H4NH2} is toluidine.
Q 260514E | How many of these are secondary amines? (a) {(CH3)2NH} (b) {(CH3)2CHNH2} (c) {C6H5NHCH3} (d) {(C2H5)3N} (e) {C2H5NHCH3}
= 3
- 1 || 2 || 4
c @cls
> (a) two C on N: 2°. (b) one C on N: 1°. (c) two C on N: 2°. (d) three: 3°. (e) two: 2°.
> So a, c and e: 3 secondary amines.
! (b) looks secondary because its <b>carbon</b> is secondary, but N has only one carbon.
Q 260513E | How many secondary amines are possible for the formula {C4H11N}?
= 3
- 2 || 4 || 1
c @cls
> A 2° amine is R–NH–R′, with 4 carbons shared between R and R′.
> 2 + 2: {C2H5-NH-C2H5}.
> 1 + 3: {CH3-NH-CH2CH2CH3} and {CH3-NH-CH(CH3)2}. Total 3.
Q 260415E | Which amine does NOT have the molecular formula {C3H9N}?
= N-Ethylethanamine
- Propan-2-amine || N-Methylethanamine || N,N-Dimethylmethanamine
c Count the carbon atoms from the name.
> Propan-2-amine 3; N-methylethanamine 1 + 2 = 3; N,N-dimethylmethanamine 2 + 1 = 3.
> N-Ethylethanamine 2 + 2 = 4: {C4H11N}.
Q 260411E | The bonds present in a quaternary ammonium salt such as {(CH3)4N+I-} are
= covalent and ionic
- only covalent || only ionic || covalent and hydrogen bonds
c A salt has ions. Inside a complex ion the atoms are joined by covalent bonds.
> In {(CH3)4N+} the N–C bonds are covalent (one is formed by the lone pair of N).
> The cation and {I-} are held by an ionic bond.
Q 250426E | Which of the following is a tertiary amine?
= N,N-Dimethylethanamine
- Butan-2-amine || 2-Methylpropan-2-amine || N-Methylpropan-1-amine
c @cls
> N,N-Dimethylethanamine: {(CH3)2N-C2H5}, three carbons on N: 3°.
> 2-Methylpropan-2-amine is {(CH3)3C-NH2}: only one carbon on N, so 1°.
Q 250426M | Which of the following is a primary amine?
= 2-Methylpropan-2-amine
- N-Methylmethanamine || N,N-Dimethylmethanamine || N-Methylaniline
c @cls
> {(CH3)3C-NH2} has one carbon on N: primary.
> An “N-” in the name shows an extra group on nitrogen, so the others are 2°, 3° and 2°.

# preparation | Preparation of Amines
N <table><tr><th>Method</th><th>Change</th></tr><tr><td>Ammonolysis</td><td>RX + {NH3} → mixture of 1°, 2°, 3°, 4°</td></tr><tr><td>Reduction of nitro</td><td>{RNO2 + 6[H] -> RNH2 + 2H2O} (Sn/HCl)</td></tr><tr><td>Mendius reduction</td><td>{R-CN + 4[H] -> R-CH2NH2} (Na/{C2H5OH})</td></tr><tr><td>Reduction of amide</td><td>{RCONH2 + 4[H] -> RCH2NH2 + H2O} ({LiAlH4})</td></tr><tr><td>Gabriel synthesis</td><td>RX → {RNH2} (pure 1°)</td></tr><tr><td>Hofmann degradation</td><td>{RCONH2 -> RNH2} (one C less)</td></tr></table>
F Mendius :: \ce{R-C#N + 4[H] ->[Na/C2H5OH] R-CH2-NH2}
F Hofmann degradation :: \ce{RCONH2 + Br2 + 4KOH -> RNH2 + K2CO3 + 2KBr + 2H2O}
F [H] needed :: \text{nitro }6,\ \text{nitrile }4,\ \text{amide }4
M Count carbons in the start and in the product.
M One C less → Hofmann degradation. Same number → amide or nitro reduction.
M One C more than RX → through KCN, then reduction.
T Amide has two roads: {LiAlH4} keeps the carbon (ethanamide → ethanamine), {Br2}/KOH drops it (ethanamide → methanamine).
Q 260413M | Which reagent converts –CN to –{CH2NH2}?
= Na and {C2H5OH}
- {Br2} and KOH || {SnCl2}/HCl followed by water || {CHCl3} and KOH
c @red
> {R-CN + 4[H] ->[Na/C2H5OH] R-CH2-NH2}: Mendius reduction.
> {SnCl2}/HCl followed by water gives an aldehyde.
Q 260513E 260411M | An alkyl cyanide on reduction with sodium and ethanol gives
= a primary amine
- a secondary amine || an aldehyde || an amide
c @red
> {R-C#N + 4[H] -> R-CH2-NH2}
> Only one carbon is joined to N, so the amine is primary.
Q 260512E | The Mendius reaction converts
= an alkyl cyanide to a primary amine
- an amide to an amine with one carbon less || a nitroalkane to an amine || an alkyl halide to an amine
c @red
> Mendius = reduction of nitriles with Na/{C2H5OH}.
> The second option is Hofmann degradation, the third is reduction with Sn/HCl, the fourth is ammonolysis.
Q 260419E | {CH3Br ->[KCN] A ->[Na/C2H5OH] B}. The product B is
= ethanamine
- methanamine || propan-1-amine || acetamide
c @red
> A: {CH3-CN} (ethanenitrile), one carbon more than {CH3Br}.
> B: {CH3-CH2-NH2}, ethanamine.
Q 260513M | Which conditions convert acetamide to ethylamine?
= {LiAlH4} in ether, followed by water
- {Br2} and aqueous KOH || {CHCl3} and KOH || Conc. HCl and heat
c @red
> Acetamide has 2 C and ethylamine has 2 C: no carbon is lost, so it is a reduction.
> {CH3CONH2 + 4[H] ->[LiAlH4] CH3CH2NH2 + H2O}
> {Br2}/KOH would give methylamine.
Q 260513M 260512E | Acetamide is converted to methanamine by bromine and aqueous KOH. This is
= Hofmann bromamide degradation
- Mendius reduction || Gabriel synthesis || Hofmann exhaustive alkylation
c @hof
> 2 carbons become 1 carbon: a carbon is lost.
> {CH3CONH2 + Br2 + 4KOH -> CH3NH2 + K2CO3 + 2KBr + 2H2O}
Q 260419E | The reaction in which the –CO– group of an amide is lost is
= Hofmann degradation
- Carbylamine reaction || Mendius reduction || Ammonolysis
c @hof
> {R-CO-NH2 -> R-NH2}: the carbonyl carbon leaves as {K2CO3}.
Q 260419M | Propionamide is heated with {Br2} and conc. aqueous KOH. The product is
= ethanamine
- propan-1-amine || methanamine || propanenitrile
c @hof
> Propionamide: {CH3CH2-CO-NH2}, 3 carbons.
> Remove CO: {CH3CH2-NH2}, 2 carbons: ethanamine.
Q 260417E | Which statement about Hofmann degradation of amides is FALSE?
= The amine has one carbon more than the amide
- A primary amine is formed || Bromine and alkali are used || The carbonyl carbon is lost as carbonate
c @hof
> The amine has one carbon <b>less</b>, so the first statement is false.
> The others describe the reaction correctly.
Q 260512M 260419M | Which amine can be obtained by Gabriel phthalimide synthesis?
= Ethanamine
- Aniline || N-Methylethanamine || Triethylamine
c @gab
> Only primary aliphatic amines are formed: ethanamine from {C2H5Br}.
> Aniline needs an aryl halide, which does not react. The other two are 2° and 3°.
Q 260413E | Which amine is NOT obtained by Gabriel phthalimide synthesis?
= Aniline
- Methanamine || Propan-1-amine || Phenylmethanamine
c @gab
> The phthalimide ion attacks RX by nucleophilic substitution.
> Chlorobenzene has a strong C–Cl bond (partial double bond), so aniline cannot be made this way.
> Benzyl chloride is reactive, so phenylmethanamine can be made.
Q 260418E | How many moles of H atoms are needed to reduce one mole of acetamide to ethanamine?
= 4
- 2 || 6 || 8
c @red
f {CH3CONH2 + 4[H] -> CH3CH2NH2 + H2O}
> The O atom leaves as {H2O}, which uses 2 H.
> C=O carbon becomes {CH2}, which uses 2 more H. Total 4.
Q 250425E | How many moles of H atoms are needed to reduce one mole of acetonitrile completely to ethanamine?
= 4
- 2 || 3 || 6
c @red
f {CH3CN + 4[H] -> CH3CH2NH2}
> C≡N has two π bonds. Each π bond takes 2 H atoms.
> Total $2\times2=4$.
Q 250505E | Nitroethane is reduced with Sn and HCl to give
= ethanamine
- ethanol || acetamide || N-methylmethanamine
c @red
> {C2H5NO2 + 6[H] ->[Sn/HCl] C2H5NH2 + 2H2O}

# basicity | Basic Strength of Amines
N <h4>Orders to remember</h4><ul><li>Gas phase: 3° &gt; 2° &gt; 1° &gt; {NH3}.</li><li>Water, methyl: {(CH3)2NH} &gt; {CH3NH2} &gt; {(CH3)3N} &gt; {NH3}.</li><li>Water, ethyl: {(C2H5)2NH} &gt; {(C2H5)3N} &gt; {C2H5NH2} &gt; {NH3}.</li><li>Aromatic amines are weaker than {NH3}: {NH3} &gt; benzene ring amines.</li></ul><p>In water three effects act together: electron push by alkyl groups, hydration of the cation, and crowding.</p>
F Relation :: \text{p}K_b=-\log K_b
F Strong base :: \text{high }K_b,\ \text{low p}K_b
T Aliphatic 2° amine is the strongest base in water for both methyl and ethyl. Diphenylamine is much weaker than aniline.
Q 260515E | Which of the following has the highest $\text{p}K_b$ value?
= {C6H5NH2}
- {CH3NH2} || {(CH3)2NH} || {NH3}
c @basic
> Highest $\text{p}K_b$ means the weakest base.
> In aniline the lone pair of N spreads into the ring, so it is less available. $\text{p}K_b$: aniline 9.38, {NH3} 4.75, {CH3NH2} 3.38, {(CH3)2NH} 3.27.
Q 250425M | Which amine has the lowest $\text{p}K_b$ value in aqueous solution?
= N-Ethylethanamine
- Ethanamine || N,N-Diethylethanamine || Aniline
c @basic
> Lowest $\text{p}K_b$ means the strongest base.
> For ethyl amines in water: 2° (3.00) &lt; 3° (3.25) &lt; 1° (3.29). Aniline is 9.38.
Q 260417M | The decreasing order of basic strength in aqueous solution is
= {(C2H5)2NH} &gt; {C2H5NH2} &gt; {NH3} &gt; {C6H5NH2}
- {C6H5NH2} &gt; {NH3} &gt; {C2H5NH2} &gt; {(C2H5)2NH} || {NH3} &gt; {(C2H5)2NH} &gt; {C2H5NH2} &gt; {C6H5NH2} || {C2H5NH2} &gt; {(C2H5)2NH} &gt; {C6H5NH2} &gt; {NH3}
c @basic
> Ethyl groups push electrons to N: 2° &gt; 1° &gt; {NH3}.
> Aniline is weaker than {NH3} because its lone pair is shared with the ring.
Q 260520M | Which statement about amides is FALSE?
= Amides are stronger bases than amines
- Amides can be hydrolysed to acids || Amides are reduced to amines by {LiAlH4} || Amides form hydrogen bonds
c In an amide the lone pair of N is pulled towards the C=O group by resonance.
> So the lone pair is not free to accept {H+}: amides are almost neutral, much weaker bases than amines.
> The other statements are true.

# reactions | Reactions & Tests of Amines
N <table><tr><th>Test</th><th>1°</th><th>2°</th><th>3°</th></tr><tr><td>Carbylamine</td><td>Foul smell</td><td>No</td><td>No</td></tr><tr><td>Hinsberg</td><td>Soluble in KOH</td><td>Insoluble in KOH</td><td>No reaction</td></tr><tr><td>{HNO2}</td><td>{N2} gas (aliphatic)</td><td>Yellow oil</td><td>Salt</td></tr></table><ul><li>Acylation (with {CH3COCl}): 1° and 2° amines react, 3° do not.</li><li>Aniline + {Br2} water → 2,4,6-tribromoaniline (white).</li><li>Aniline + conc. {H2SO4}, 453–473 K → sulphanilic acid.</li></ul>
F Carbylamine :: \ce{RNH2 + CHCl3 + 3KOH ->[\Delta] RNC + 3KCl + 3H2O}
F Hofmann elimination :: \ce{R4N+OH- ->[\Delta]}\ \text{3° amine + alkene}+\ce{H2O}
M For Hofmann elimination list the groups on N that have a β-hydrogen.
M The alkene forms from the group that gives the least substituted alkene (ethene first).
M The other three groups stay on N as a tertiary amine.
T Only a primary amine passes the carbylamine test, and it does not matter whether it is aliphatic or aromatic.
Q 260519E | {R-NH2 + CHCl3 + 3KOH ->[\Delta]} P. The product P is
= R–NC
- R–CN || {R-NHCl} || {R-CHO}
c @carb
> {RNH2 + CHCl3 + 3KOH -> R-NC + 3KCl + 3H2O}
> P is an alkyl isocyanide (carbylamine), which has a very bad smell.
Q 260519M 260411M 250425E | Which amine gives the carbylamine test?
= Propan-2-amine
- N-Methylethanamine || N,N-Dimethylmethanamine || N-Methylaniline
c @carb
> The test needs an –{NH2} group.
> Propan-2-amine {(CH3)2CH-NH2} is primary. The others are 2°, 3° and 2°.
Q 260418E 260418M | Which amine does NOT give a foul-smelling product with {CHCl3} and ethanolic KOH?
= Diethylamine
- Ethylamine || Aniline || Isopropylamine
c @carb
> Diethylamine {(C2H5)2NH} is a secondary amine, so it does not react.
> The others are primary amines. Aniline gives phenyl isocyanide.
Q 260417E | Which amine forms an aryl isocyanide with {CHCl3} and alcoholic KOH?
= Aniline
- Benzylamine || N-Methylaniline || Ethylamine
c @carb
> An <b>aryl</b> isocyanide has –NC on the ring, so –{NH2} must be on the ring: aniline.
> {C6H5NH2 + CHCl3 + 3KOH -> C6H5NC + 3KCl + 3H2O}. Benzylamine gives {C6H5CH2NC}, not an aryl isocyanide.
Q 260413M | Which reaction is given only by primary amines?
= Carbylamine reaction
- Acylation || Alkylation || Salt formation with HCl
c @carb
> Acylation is given by 1° and 2° amines. Alkylation and salt formation by all three.
> The carbylamine reaction needs both N–H bonds, so only 1° amines give it.
Q 260415M 260420E | Hinsberg's reagent is
= benzenesulphonyl chloride
- benzenesulphonic acid || acetyl chloride || benzoyl chloride
c @hins
> Formula: {C6H5SO2Cl}.
> It distinguishes 1°, 2° and 3° amines by the solubility of the product in KOH.
Q 260417M | The major product when ethylamine reacts with excess methyl iodide is
= ethyltrimethylammonium iodide
- N-methylethanamine || N,N-dimethylethanamine || tetramethylammonium iodide
c @exh
> {C2H5NH2 -> C2H5NHCH3 -> C2H5N(CH3)2 -> C2H5N(CH3)3+ I-}
> Excess {CH3I} takes it to the last stage, the quaternary salt.
Q 260514E | N,N,N-Triethylpropan-1-ammonium hydroxide is strongly heated. The products are
= ethene, N,N-diethylpropan-1-amine and water
- propene, triethylamine and water || ethene, triethylamine and water || propene, diethylamine and ethanol
c @elim
> Groups on N: three ethyl and one propyl.
> The least substituted alkene forms most easily: ethene from an ethyl group.
> Left on N: two ethyl + one propyl = N,N-diethylpropan-1-amine.
Q 260420M | A substrate A on heating gives {CH3CH2N(CH3)2}, ethene and water. A is
= diethyldimethylammonium hydroxide
- tetraethylammonium hydroxide || ethyltrimethylammonium hydroxide || triethylmethylammonium hydroxide
c @elim
> Ethene came from one ethyl group on N.
> Put it back on the amine: {(C2H5)2N(CH3)2+ OH-}, diethyldimethylammonium hydroxide.
Q 260520M | Which compound gives sulphanilic acid on heating with conc. {H2SO4} at 453–473 K?
= Aniline
- Nitrobenzene || Benzylamine || Phenol
c Aniline first forms a salt with sulphuric acid, which rearranges on heating to the para sulphonic acid.
> {C6H5NH2 ->[H2SO4] C6H5NH3+HSO4- ->[453-473 K] H2N-C6H4-SO3H}
> The product, p-aminobenzenesulphonic acid, exists as a zwitterion.

# diazonium | Diazonium Salts
N <p>{C6H5NH2 + NaNO2 + 2HCl ->[273-278 K] C6H5N2+Cl- + NaCl + 2H2O}</p><table><tr><th>Reagent</th><th>Product</th></tr><tr><td>CuCl/HCl, CuBr/HBr</td><td>Chlorobenzene, bromobenzene (Sandmeyer)</td></tr><tr><td>CuCN/KCN</td><td>Benzonitrile</td></tr><tr><td>KI</td><td>Iodobenzene</td></tr><tr><td>{HBF4}, heat</td><td>Fluorobenzene</td></tr><tr><td>{H3PO2} or {C2H5OH}</td><td>Benzene</td></tr><tr><td>{H2O}, 283 K</td><td>Phenol</td></tr><tr><td>Phenol (mild alkali)</td><td>p-Hydroxyazobenzene (orange dye)</td></tr><tr><td>Aniline (mild acid)</td><td>p-Aminoazobenzene (yellow dye)</td></tr></table>
F Diazotisation :: \ce{ArNH2 ->[NaNO2/HCl][273-278 K] ArN2+Cl-}
F Coupling with phenol :: \text{pH }9\text{–}10,\ \text{orange dye}
T Copper(I) salts are needed for Cl, Br and CN. Iodine needs only KI.
Q 260515M 260514M | Which type of amine gives a diazonium salt (and then an orange dye with phenol)?
= Primary aromatic amine
- Primary aliphatic amine || Secondary aromatic amine || Tertiary aliphatic amine
c @diaz
> Aromatic diazonium salts are stable at 273–278 K because of resonance with the ring.
> Aliphatic diazonium salts break at once to {N2} and an alcohol. 2° and 3° amines do not form them.
Q 260519M | Benzenediazonium chloride reacts with CuCl/HCl to give
= chlorobenzene and nitrogen
- phenol and nitrogen || benzene and nitrogen || aniline and chlorine
c @diaz
> {C6H5N2+Cl- ->[CuCl/HCl] C6H5Cl + N2}: Sandmeyer's reaction.
Q 260416E | Which reagent replaces the diazonium group by iodine?
= KI
- CuI/{HNO3} || {I2} in {CCl4} || {HIO3}
c @diaz
> {C6H5N2+Cl- + KI -> C6H5I + N2 + KCl}
> No copper salt is needed, because {I-} is a good nucleophile.
Q 250425M | The coupling of benzenediazonium chloride with phenol to form p-hydroxyazobenzene is carried out in
= mildly alkaline medium
- strongly acidic medium || neutral ether || conc. {H2SO4}
c The diazonium ion is a weak electrophile, so the ring it attacks must be very electron-rich.
> In mild alkali phenol changes to phenoxide ion, which is more reactive than phenol.
> So the medium is kept at pH 9–10. In strong alkali the diazonium ion itself is destroyed.
Q 260420E | Aniline → (i) {NaNO2}/HCl, 273 K → (ii) CuCN/KCN → (iii) {H2}/Ni → (iv) {HNO2} → D. The structure of D is
= {C6H5CH2OH}
- {C6H5OH} || {C6H5CH2NH2} || {C6H5COOH}
c Follow the group on the ring step by step.
> (i) {C6H5N2+Cl-} (ii) {C6H5CN} (iii) {C6H5CH2NH2}, benzylamine.
> (iv) Benzylamine behaves like a 1° aliphatic amine: with {HNO2} it gives an alcohol and {N2}.
> D = {C6H5CH2OH}, benzyl alcohol.
""")
# ── more dated PYQs and practice sets ──
AM = {'primary': {'Isopropylamine': '{NH2} joined to one carbon group: 1°', 'tert-Butylamine': 'N is joined to only one carbon group: 1°', 'Aniline': '{NH2} joined to one ring: 1°', 'Benzylamine': '{NH2} joined to one group: 1°', 'Cyclohexylamine': '{NH2} joined to one group: 1°'}, 'secondary': {'Dimethylamine': 'N joined to 2 groups: 2°', 'N-Methylaniline': 'N joined to a ring and {CH3}: 2°', 'Diethylamine': 'N joined to 2 groups: 2°', 'N-Methylethanamine': 'N joined to 2 groups: 2°'}, 'tertiary': {'Trimethylamine': 'N joined to 3 groups: 3°', 'N,N-Dimethylaniline': 'N joined to 3 groups: 3°', 'N-Ethyl-N-methylpropan-1-amine': 'N joined to 3 groups: 3°', 'Triethylamine': 'N joined to 3 groups: 3°'}}
for t in AM: C.pick('class', f'Which of the following is a {t} amine?', AM, t, '@cls', extra=4)
C.add('class', 'Y2010', 'N-Ethyl-N-methylpropan-1-amine is', 'a tertiary amine', ['a primary amine', 'a secondary amine', 'a quaternary salt'], '@cls', None, ['N is joined to {C2H5}, {CH3} and {C3H7}.', 'Three carbon groups: tertiary.'])
C.add('class', 'Y2009', 'Isopropylamine is', 'a primary amine', ['a secondary amine', 'a tertiary amine', 'a quaternary salt'], '@cls', None, ['{(CH3)2CH-NH2}: N is joined to only ONE carbon group.', 'Primary amine.'], 'Here you count groups on N, not on carbon. So isopropylamine is 1° although the carbon is secondary.')
IU = {'{CH3NH2}': ('methanamine', '1 carbon.'), '{C2H5NHCH3}': ('N-methylethanamine', 'Longest chain is {C2H5}; {CH3} is on N.'), '{(CH3)2CHNH2}': ('propan-2-amine', '–{NH2} on C2 of propane.'), '{(C2H5)3N}': ('N,N-diethylethanamine', 'Main chain ethane; two {C2H5} on N.'), '{C6H5NHCH3}': ('N-methylaniline', '{CH3} is on N of aniline.'), '{H2N-(CH2)6-NH2}': ('hexane-1,6-diamine', '6 carbons with –{NH2} at both ends.'), '{C6H5CH2NH2}': ('phenylmethanamine', '–{NH2} is on the {CH2} next to the ring.')}
C.ask('class', 'The IUPAC name of @ is', IU, 'Take the longest chain with N as the parent amine. Other groups on N get the prefix N-.')
PRP = {'{CH3CN + 4[H] ->[Na/C2H5OH]}': ('Mendius reduction', 'A nitrile is reduced to a 1° amine.'), '{RCONH2 + Br2 + 4KOH}': ('Hofmann bromamide degradation', 'An amide loses CO and gives an amine with one carbon less.'), 'phthalimide + KOH, then RX, then hydrolysis': ('Gabriel phthalimide synthesis', 'Gives pure 1° aliphatic amines.'), 'RX + excess {NH3} in alcohol': ('Ammonolysis of alkyl halides', 'The C–X bond is broken by ammonia.'), '{C6H5NO2} + Sn/HCl': ('Reduction of nitro compounds', '–{NO2} becomes –{NH2}.')}
C.ask('preparation', 'Name the reaction in which amines are prepared as: @', PRP, 'Each method of preparing amines has its own starting compound and reagent.', codes={'{CH3CN + 4[H] ->[Na/C2H5OH]}': '201016M'})
HF = {'propanamide': ('ethanamine', '3 C becomes 2 C.'), 'ethanamide': ('methanamine', '2 C becomes 1 C.'), 'benzamide': ('aniline', 'The CO group is lost: {C6H5CONH2 -> C6H5NH2}.'), 'butanamide': ('propan-1-amine', '4 C becomes 3 C.'), '2-methylpropanamide': ('propan-2-amine', '{(CH3)2CHCONH2} loses CO.'), 'phenylacetamide': ('phenylmethanamine', '{C6H5CH2CONH2} loses CO.')}
C.ask('preparation', 'The amine formed when @ is heated with {Br2} and aqueous alkali is', HF, '@hof', codes={'benzamide': '201016M', 'ethanamide': 'Y2008'})
RDN = {'ethanenitrile': ('ethanamine', '–CN becomes {-CH2NH2}. The number of carbons stays the same.'), 'propanenitrile': ('propan-1-amine', '–CN becomes {-CH2NH2}.'), 'benzonitrile': ('phenylmethanamine', '–CN becomes {-CH2NH2}.'), 'propanamide': ('propan-1-amine', '–{CONH2} becomes {-CH2NH2} with the same number of carbons.'), 'nitrobenzene': ('aniline', '–{NO2} becomes –{NH2}.'), 'butanenitrile': ('butan-1-amine', '–CN becomes {-CH2NH2}.')}
C.ask('preparation', '{LiAlH4} reduction of @ gives', {k: v for k, v in RDN.items() if k != 'nitrobenzene'}, '@red')
C.add('preparation', '201012M', 'An alkyl halide is heated with excess of alcoholic ammonia in a sealed tube. The main product is', 'a primary amine', ['a secondary amine', 'a tertiary amine', 'a quaternary ammonium salt'], '@exh', None, ['With excess {NH3}, each RX meets {NH3} rather than the amine formed.', 'So the reaction mostly stops at {RNH2}.'])
GB = {'no': {'Aniline': 'needs an aryl halide, which does not react with potassium phthalimide', 'Diethylamine': 'secondary amine, not formed', 'Trimethylamine': 'tertiary amine, not formed', 'N-Methylaniline': 'secondary aromatic amine, not formed'}, 'yes': {'Ethanamine': '1° aliphatic amine: formed', 'Benzylamine': '1° amine from benzyl halide: formed', 'Propan-1-amine': '1° aliphatic amine: formed', 'Methanamine': '1° aliphatic amine: formed'}}
C.pick('preparation', 'Which amine is NOT prepared by Gabriel phthalimide synthesis?', GB, 'no', '@gab', codes='201015M', extra=2); C.pick('preparation', 'Which amine can be prepared by Gabriel phthalimide synthesis?', GB, 'yes', '@gab', extra=2)
C.add('preparation', '201015E', 'A ketoxime is reduced with sodium and ethanol. The product is', 'a primary amine with a secondary alkyl group', ['a secondary amine', 'a tertiary amine', 'a primary amine with a primary alkyl group'], 'C=N–OH is reduced to CH–{NH2}.', None, ['{R2C=N-OH + 4[H] -> R2CH-NH2 + H2O}', '–{NH2} is on N with only one carbon group: 1° amine. The carbon is secondary.'])
BO = [('aqueous solution, methyl amines', '{(CH3)2NH} > {CH3NH2} > {(CH3)3N} > {NH3}', 'H-bonding with water and the size of {CH3} mix with the +I effect.'), ('aqueous solution, ethyl amines', '{(C2H5)2NH} > {(C2H5)3N} > {C2H5NH2} > {NH3}', '2° is highest; 3° is above 1° for ethyl groups.'), ('gas phase, methyl amines', '{(CH3)3N} > {(CH3)2NH} > {CH3NH2} > {NH3}', 'Only the +I effect works in the gas phase.')]
for n_, o_, w_ in BO:
    p_ = o_.split(' > '); C.add('basicity', '201013E' if 'methyl amines' in n_ and 'aqueous' in n_ else 'P', f'The decreasing order of basic strength ({n_}) is', o_, [' > '.join(p_[::-1]), ' > '.join([p_[1], p_[0], p_[2], p_[3]]), ' > '.join([p_[0], p_[2], p_[1], p_[3]])], '@basic', None, [w_, o_])
    C.add('basicity', 'P', f'The strongest base ({n_}) is', p_[0], p_[1:], '@basic', None, [w_, f'Order: {o_}'])
for cd, q, r_, w, s in [('Y2011', 'Which is the strongest base in water?', 'Dimethylamine', ['Aniline', 'Ammonia', 'Methylamine'], ['2° amine > 1° amine > {NH3} > aniline.']), ('Y2008', 'Which is the weakest base?', 'Aniline', ['Ammonia', 'Methylamine', 'Dimethylamine'], ['The lone pair on N of aniline is spread into the ring by resonance.']), ('P', 'Which is the strongest base?', 'Benzylamine', ['Aniline', 'p-Nitroaniline', 'Diphenylamine'], ['In benzylamine N is not joined to the ring directly, so its lone pair is free.', 'In the other three the lone pair is spread into rings.']), ('P', 'Which is the weakest base?', 'p-Nitroaniline', ['Aniline', 'p-Methylaniline', 'p-Methoxyaniline'], ['–{NO2} pulls electrons away from N.', '–{CH3} and –{OCH3} push electrons.']), ('P', 'Which has the largest p$K_b$ value?', 'Aniline', ['Methylamine', 'Diethylamine', 'Ammonia'], ['A larger p$K_b$ means a weaker base.', 'Aniline is the weakest base here (p$K_b$ = 9.38).'])]: C.add('basicity', cd, q, r_, w, '@basic', None, s)
C.add('basicity', '201014M', 'Which isomer of {C4H11N} has the highest boiling point?', 'Butan-1-amine', ['N-Ethylethanamine', 'N,N-Dimethylethanamine', '2-Methylpropan-2-amine'], '@bp', None, ['1° amines have 2 N–H bonds, 2° have 1 and 3° have none.', 'The straight chain also gives more contact than the branched 1° amine.'])
C.add('basicity', '201013M', 'The decreasing order of boiling points of isomeric amines is', '1° > 2° > 3°', ['3° > 2° > 1°', '2° > 1° > 3°', '1° > 3° > 2°'], '@bp', None, ['More N–H bonds mean more hydrogen bonds.', '1° has 2 N–H, 2° has 1, 3° has none.'])
CY = {'yes': {'Ethanamine': '1° amine', 'Aniline': '1° aromatic amine', 'Benzylamine': '1° amine', 'Propan-2-amine': '1° amine'}, 'no': {'Dimethylamine': '2° amine', 'N-Methylaniline': '2° amine', 'Trimethylamine': '3° amine', 'N,N-Dimethylaniline': '3° amine'}}
C.pick('reactions', 'Which amine does NOT give the carbylamine test?', CY, 'no', '@carb', codes='201015E', extra=3); C.pick('reactions', 'Which amine gives a foul-smelling isocyanide with {CHCl3} and alcoholic KOH?', CY, 'yes', '@carb', extra=3)
CP = {'ethylamine': ('ethyl isocyanide', '{C2H5NH2 + CHCl3 + 3KOH -> C2H5NC + 3KCl + 3H2O}'), 'aniline': ('phenyl isocyanide', '{C6H5NH2 + CHCl3 + 3KOH -> C6H5NC + 3KCl + 3H2O}'), 'benzylamine': ('benzyl isocyanide', '{C6H5CH2NH2 + CHCl3 + 3KOH -> C6H5CH2NC + 3KCl + 3H2O}'), 'methylamine': ('methyl isocyanide', '{CH3NH2 + CHCl3 + 3KOH -> CH3NC + 3KCl + 3H2O}')}
C.ask('reactions', 'The product when @ is heated with chloroform and alcoholic KOH is', CP, '@carb', codes={'ethylamine': 'Y2007', 'benzylamine': 'Y2008'})
HN = {'ethanamine': ('ethanol, with {N2} gas', '1° aliphatic: the diazonium salt breaks at once.'), 'aniline at 273 K': ('benzenediazonium chloride', '1° aromatic: the salt is stable in the cold.'), 'dimethylamine': ('a yellow oily nitrosoamine', '2° amine: {(CH3)2N-N=O} forms.'), 'trimethylamine': ('a soluble nitrite salt', '3° aliphatic amine only forms a salt.')}
C.ask('reactions', 'The action of nitrous acid ({NaNO2} + HCl) on @ gives', HN, '@hno2')
for cd in ('Y2016', 'Y2010', 'Y2009'): C.add('reactions', cd, 'Which type of amine gives a yellow oily compound with nitrous acid?', 'Secondary amine', ['Primary aliphatic amine', 'Primary aromatic amine', 'Tertiary aliphatic amine'], '@hno2', None, ['{R2NH + HNO2 -> R2N-N=O + H2O}', 'The nitrosoamine is a yellow oil.'])
C.add('reactions', 'Y2016', 'Which amine gives nitrogen gas with nitrous acid at room temperature?', 'Ethylamine', ['Diethylamine', 'Triethylamine', 'N-Methylaniline'], '@hno2', None, ['Only a 1° amine forms a diazonium salt, which loses {N2}.', 'Diethylamine and N-methylaniline are 2°, triethylamine is 3°.'])
HS = {'a primary amine': ('a precipitate that dissolves in alkali', 'The sulphonamide still has an acidic N–H.'), 'a secondary amine': ('a precipitate that does not dissolve in alkali', 'No H is left on N.'), 'a tertiary amine': ('no reaction', 'There is no H on N to replace.')}
for k, (a, s) in HS.items(): C.add('reactions', 'P', f'With Hinsberg’s reagent, {k} gives', a, [v[0] for v in HS.values() if v[0] != a] + ['a red azo dye'], '@hins', None, [s, a[0].upper() + a[1:] + '.'])
C.add('reactions', '190503M', 'Hinsberg’s reagent is', 'benzenesulphonyl chloride', ['benzoyl chloride', 'acetyl chloride', 'benzenediazonium chloride'], '@hins', None, ['Its formula is {C6H5SO2Cl}.', 'It separates 1°, 2° and 3° amines.'])
C.add('reactions', '190502E', 'Ethyltrimethylammonium iodide is treated with moist silver oxide and heated. The products are', 'trimethylamine and ethene', ['ethyldimethylamine and methanol', 'triethylamine and methane', 'dimethylamine and propene'], '@elim', None, ['{AgOH} changes the iodide into the hydroxide.', 'Heat removes a β-H, which is present only in the ethyl group.', '{(CH3)3N} + {CH2=CH2} + {H2O}'])
C.add('reactions', '201015E', 'The reagent used in Hofmann elimination to change the quaternary iodide into the hydroxide is', 'moist {Ag2O}', ['{AgNO3}', 'alcoholic KOH', '{NaNO2}/HCl'], '@elim', None, ['{2R4NI + Ag2O + H2O -> 2R4NOH + 2AgI}'])
C.add('reactions', '201012E', 'A quaternary ammonium hydroxide is strongly heated. The products are', 'an alkene, a tertiary amine and water', ['an alcohol and ammonia', 'an alkane and a primary amine', 'an alkyne and a secondary amine'], '@elim', None, ['{OH-} removes a β-H and the C–N bond breaks.'])
DZ = {'CuCl/HCl': ('chlorobenzene', 'Sandmeyer reaction.'), 'CuCN/KCN': ('benzonitrile', 'Sandmeyer reaction.'), 'KI': ('iodobenzene', 'KI alone works; no copper salt is needed.'), '{H3PO2}': ('benzene', 'The diazonium group is replaced by H.'), '{HBF4}, then heat': ('fluorobenzene', 'Balz–Schiemann reaction.'), 'warm water': ('phenol', '–OH replaces the diazonium group.'), 'phenol in mild alkali': ('p-hydroxyazobenzene (orange)', 'Coupling: the N=N group is kept.'), 'aniline': ('p-aminoazobenzene (yellow)', 'Coupling: the N=N group is kept.')}
C.ask('diazonium', 'Benzenediazonium chloride reacts with @ to give', DZ, '@diaz', codes={'{H3PO2}': '230510M', '{HBF4}, then heat': 'Y2018'})
CPL = {'coupling': {'With phenol to give p-hydroxyazobenzene': 'N=N is kept', 'With aniline to give p-aminoazobenzene': 'N=N is kept'}, 'replacement': {'With CuCl/HCl to give chlorobenzene': '{N2} is lost', 'With KI to give iodobenzene': '{N2} is lost', 'With {H3PO2} to give benzene': '{N2} is lost', 'With warm water to give phenol': '{N2} is lost'}}
C.pick('diazonium', 'Which reaction of benzenediazonium chloride is a coupling reaction?', CPL, 'coupling', '@diaz', codes='201015M'); C.pick('diazonium', 'Which reaction of benzenediazonium chloride is NOT a replacement of the diazonium group?', CPL, 'coupling', '@diaz', codes='201014E')
# ── end of sets ──
C.bank('Amines', {'Basicity of amines': ('basicity', '@basic'), 'Carbylamine test': ('reactions', '@carb'), 'Hofmann bromamide degradation': ('preparation', '@hof'), 'Distinguishing amines': ('reactions', '@hins'), 'Physical properties of amines': ('class', '@bp'), 'Hinsberg test': ('reactions', '@hins'), 'Classification of amines': ('class', '@cls'), 'Carbylamine reaction': ('reactions', '@carb')})
C.write()
