#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 10 – Halogen Derivatives (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch10-halogen-derivatives', 'Halogen Derivatives')
C.dsl(r"""
K cls :: Look at the carbon that holds the halogen. Alkyl: $sp^3$ carbon. Allylic: $sp^3$ carbon next to C=C. Benzylic: $sp^3$ carbon joined to a benzene ring. Vinylic: on the C=C carbon itself. Aryl: on the ring carbon.
K bp :: Boiling point rises with the size of the molecule (van der Waals forces) and falls with branching. For the same alkyl group: RI &gt; RBr &gt; RCl &gt; RF.
K chiral :: A carbon with four different groups is chiral. A molecule with one chiral carbon is optically active.
K prep :: Alkyl halides are made from alcohols (HX, {PCl5}, {SOCl2}), from alkenes (HX addition) and by halogen exchange.
K exch :: Halogen exchange: Finkelstein uses NaI in dry acetone to make RI. Swarts uses AgF, {Hg2F2}, {CoF2} or {SbF3} to make RF.
K sub :: In nucleophilic substitution a nucleophile (electron-rich group) attacks the carbon holding the halogen, and the halide ion leaves.
K ambi :: {CN-} and {NO2-} have two donor atoms. The ionic reagent (KCN, {KNO2}) gives RCN and RONO. The covalent silver salt (AgCN, {AgNO2}) gives RNC and {RNO2}.
K sn1 :: SN1 has two steps. The slow step forms a carbocation, so the more stable the carbocation, the faster the reaction: 3° &gt; 2° &gt; 1°. Allylic and benzylic halides are also very fast.
K sn2 :: SN2 is a single step. The nucleophile attacks from the back while the halide leaves, so crowding slows it: {CH3X} &gt; 1° &gt; 2° &gt; 3°. The configuration is inverted.
K elim :: Alcoholic KOH removes H from the β-carbon and X from the α-carbon to give an alkene. Saytzeff's rule: the more substituted alkene is the major product.
K wurtz :: Sodium in dry ether joins two groups after removing the halogens. Alkyl + alkyl = Wurtz, aryl + alkyl = Wurtz–Fittig, aryl + aryl = Fittig.
K grig :: Grignard reagent RMgX is made from RX and Mg in dry ether. The carbon joined to Mg is strongly negative, so any compound with acidic H (water, alcohol) turns it into an alkane RH.
K aryl :: In haloarenes a lone pair of X spreads into the ring (resonance), so the C–X bond has partial double-bond character. The bond is short and strong, and nucleophilic substitution is very slow.
K eas :: Halogen on a benzene ring is deactivating but ortho–para directing. The para product is usually the major one because of less crowding.
K uses :: Learn each polyhalogen compound with its use and its harm.

# types | Classification, Names & Physical Properties
N <ul><li>General formula of alkyl halides: C<sub>n</sub>H<sub>2n+1</sub>X.</li><li>Primary, secondary, tertiary: count the carbons joined to the C–X carbon (1, 2, 3).</li><li>Allyl chloride {CH2=CH-CH2Cl} (allylic); vinyl chloride {CH2=CHCl} (vinylic); benzyl chloride {C6H5CH2Cl} (benzylic); chlorobenzene {C6H5Cl} (aryl).</li><li>Alkyl halides are polar but do not form H-bonds with water, so they are insoluble in water.</li></ul>
F Alkyl halide :: \ce{C_{n}H_{2n+1}X}
F Boiling point (same R) :: \text{RI}>\text{RBr}>\text{RCl}>\text{RF}
F Boiling point (same X, isomers) :: 1^\circ>2^\circ>3^\circ
T “Allylic” = one carbon away from C=C. “Vinylic” = on C=C. Check the position of the halogen carefully.
Q 260415M | The general molecular formula of alkyl halides is
= C<sub>n</sub>H<sub>2n+1</sub>X
- C<sub>n</sub>H<sub>2n</sub>X<sub>2</sub> || C<sub>n</sub>H<sub>2n−1</sub>X || C<sub>n</sub>H<sub>2n+2</sub>X
c An alkyl halide is an alkane in which one H is replaced by a halogen.
> Alkane: C<sub>n</sub>H<sub>2n+2</sub>.
> Remove one H and put X: C<sub>n</sub>H<sub>2n+1</sub>X. Check with {C2H5Br}: n = 2, H = 5.
Q 260419E 260417M | Which of the following is an allylic halide?
= 3-Chloropropene
- 1-Chloropropene || Chlorobenzene || 1-Chloropropane
c @cls
> 3-Chloropropene is {CH2=CH-CH2Cl}. Cl is on the $sp^3$ carbon next to C=C: allylic.
> 1-Chloropropene {CH3-CH=CHCl} has Cl on the C=C: vinylic.
> Chlorobenzene is an aryl halide and 1-chloropropane an alkyl halide.
Q 260417M | Which of the following is a haloalkyne?
= {CH#C-CH2Br}
- {CH2=CH-CH2Br} || {CH3-CH2Br} || {C6H5Br}
c A haloalkyne is a compound with a carbon–carbon triple bond and a halogen.
> {CH#C-CH2Br} has a C≡C bond and Br.
> {CH2=CH-CH2Br} is a haloalkene, {C2H5Br} a haloalkane and {C6H5Br} a haloarene.
Q 260415E | In benzylic halides, the halogen is bonded to
= an $sp^3$ carbon attached to an aromatic ring
- an $sp^2$ carbon of the aromatic ring || an $sp^3$ carbon next to a C=C bond || an $sp^2$ carbon of a C=C bond
c @cls
> Benzyl chloride is {C6H5-CH2Cl}. Cl is on the {CH2} carbon, which is $sp^3$ and joined to the ring.
> Second option = aryl, third = allylic, fourth = vinylic.
Q 260419E | The correct decreasing order of boiling points is
= {CH3I} &gt; {CH3Br} &gt; {CH3Cl} &gt; {CH3F}
- {CH3F} &gt; {CH3Cl} &gt; {CH3Br} &gt; {CH3I} || {CH3Br} &gt; {CH3I} &gt; {CH3Cl} &gt; {CH3F} || {CH3Cl} &gt; {CH3Br} &gt; {CH3I} &gt; {CH3F}
c @bp
> The alkyl group is the same, so compare the halogens.
> From F to I the size and number of electrons increase, so van der Waals forces and boiling points increase.
Q 260418E | Which of the following compounds is NOT optically active?
= 2-Chloropropane
- 2-Chlorobutane || 2-Bromopentane || 3-Methyl-1-chloropentane
c @chiral
> 2-Chloropropane {CH3-CHCl-CH3}: C2 has two {CH3} groups, so it is not chiral.
> 2-Chlorobutane C2: H, Cl, {CH3}, {C2H5}. 2-Bromopentane C2: H, Br, {CH3}, {C3H7}. 3-Methyl-1-chloropentane C3: H, {CH3}, {C2H5}, {CH2CH2Cl}. All chiral.
Q 260513M | To detect the halogen in a haloalkane in the laboratory, the compound is
= boiled with aqueous NaOH, acidified with dilute {HNO3} and treated with {AgNO3}
- shaken directly with cold {AgNO3} || treated with bromine water || heated with Tollens' reagent
c The halogen in an alkyl halide is covalently bonded, so it does not give halide ions directly.
> NaOH converts it to halide ions: {RX + NaOH -> ROH + NaX}.
> Dilute {HNO3} removes the extra NaOH, which would also give a precipitate with {AgNO3}.
> {Ag+ + X- -> AgX}: white AgCl, pale yellow AgBr, yellow AgI.

# prepare | Preparation of Alkyl & Aryl Halides
N <ul><li>{R-OH + HX -> R-X + H2O} (HCl needs anhydrous {ZnCl2}: Groves' process)</li><li>{R-OH + SOCl2 -> R-Cl + SO2 + HCl} (best method: both by-products are gases)</li><li>{R-OH + PCl5 -> R-Cl + POCl3 + HCl}</li><li>Alkene + HX: Markovnikov's rule. With HBr and peroxide: anti-Markovnikov.</li><li>Sandmeyer: {C6H5N2+Cl- ->[CuCl/HCl] C6H5Cl + N2}</li></ul>
F Finkelstein :: \ce{R-Cl + NaI ->[acetone] R-I + NaCl}
F Swarts :: \ce{2R-Cl + Hg2F2 -> 2R-F + Hg2Cl2}
F Thionyl chloride :: \ce{R-OH + SOCl2 -> R-Cl + SO2 + HCl}
T Finkelstein → Iodide (NaI). Swarts → Fluoride (metal fluoride). Sandmeyer → from diazonium salt with a copper(I) salt.
Q 260520M | {CH3CH2CH2OH + SOCl2 ->} P. The product P is
= 1-chloropropane
- 2-chloropropane || propene || 1,2-dichloropropane
c @prep
> {SOCl2} replaces –OH by –Cl at the same carbon.
> {CH3CH2CH2OH + SOCl2 -> CH3CH2CH2Cl + SO2 + HCl}
> The –OH was on C1, so the product is 1-chloropropane.
Q 260519M | {CH3CH2Cl + NaI ->[acetone] CH3CH2I + NaCl} is known as
= Finkelstein reaction
- Swarts reaction || Wurtz reaction || Sandmeyer's reaction
c @exch
> Cl is replaced by I using NaI in acetone.
> NaCl does not dissolve in acetone. It separates out, so the reaction goes forward. This is the Finkelstein reaction.
Q 260420E | The reagent used in the Finkelstein reaction is
= NaI in dry acetone
- AgF || Na in dry ether || {SOCl2}
c @exch
> Finkelstein reaction makes alkyl iodides: {R-X + NaI -> R-I + NaX}.
> AgF is used in the Swarts reaction and Na in the Wurtz reaction.
Q 260515M | Which of the following is a halogen exchange reaction?
= {C2H5Cl + NaI -> C2H5I + NaCl}
- {C2H5OH + HCl -> C2H5Cl + H2O} || {C2H4 + HBr -> C2H5Br} || {C2H6 + Cl2 -> C2H5Cl + HCl}
c @exch
> In a halogen exchange one halogen is replaced by another.
> Only in the first equation does a C–Cl bond become a C–I bond.
Q 260415E | {2R-Br + Hg2F2 -> 2R-F + Hg2Br2} is
= Swarts reaction
- Finkelstein reaction || Fittig reaction || Wurtz reaction
c @exch
> A metal fluoride converts an alkyl bromide to an alkyl <b>fluoride</b>: Swarts reaction.
Q 260417M | Which reagent is used to prepare alkyl fluorides from alkyl chlorides?
= {SbF3}
- NaF in water || HF gas || NaI in acetone
c @exch
> Swarts reaction uses heavy metal fluorides: AgF, {Hg2F2}, {CoF2} or {SbF3}.
> So {SbF3} is correct.
Q 260514E | Aromatic electrophilic iodination of an arene is carried out with iodine in the presence of
= an oxidising agent such as {HNO3} or {HIO3}
- anhydrous {AlCl3} only || sodium metal || alcoholic KOH
c Iodination of an arene is reversible because the HI formed is a strong reducing agent and takes the product back.
> {C6H6 + I2 <=> C6H5I + HI}
> {HNO3} or {HIO3} oxidises HI to {I2}, so HI is removed and the reaction goes forward.
Q 260512M | Which reaction is NOT used to prepare alkyl halides?
= Wurtz reaction
- Finkelstein reaction || Swarts reaction || Addition of HBr to an alkene
c @wurtz
> The first option <b>uses up</b> alkyl halides to form alkanes: {2RX + 2Na -> R-R + 2NaX}.
> The other three form RI, RF and RBr.
Q 260413E | Sandmeyer's reaction is important because it introduces
= a halogen into a benzene ring from a diazonium salt
- an alkyl group into a benzene ring || a nitro group into an alkane || an –OH group into an alkene
c In Sandmeyer's reaction a diazonium group is replaced using a copper(I) salt.
> {C6H5N2+Cl- ->[CuCl/HCl] C6H5Cl + N2}
> It places Cl, Br (or CN) at a definite position on the ring, which direct halogenation cannot always do.

# substitution | Nucleophilic Substitution: SN1 & SN2
N <table><tr><th></th><th>SN1</th><th>SN2</th></tr><tr><td>Steps</td><td>Two</td><td>One</td></tr><tr><td>Rate</td><td>k[RX]</td><td>k[RX][Nu]</td></tr><tr><td>Middle stage</td><td>Carbocation</td><td>Transition state with 5 groups</td></tr><tr><td>Order of reactivity</td><td>3° &gt; 2° &gt; 1°</td><td>1° &gt; 2° &gt; 3°</td></tr><tr><td>Stereochemistry</td><td>Racemisation (mostly)</td><td>Inversion</td></tr><tr><td>Favoured by</td><td>Polar protic solvent, weak nucleophile</td><td>Polar aprotic solvent, strong nucleophile</td></tr></table><p>For both, the leaving group order is R–I &gt; R–Br &gt; R–Cl &gt; R–F.</p>
N <h4>Products with different reagents</h4><table><tr><th>Reagent</th><th>Product</th></tr><tr><td>aq. KOH</td><td>Alcohol</td></tr><tr><td>NaOR′</td><td>Ether</td></tr><tr><td>alc. KCN</td><td>Alkyl cyanide RCN</td></tr><tr><td>alc. AgCN</td><td>Isocyanide RNC</td></tr><tr><td>{KNO2}</td><td>Alkyl nitrite R–O–N=O</td></tr><tr><td>{AgNO2}</td><td>Nitroalkane {RNO2}</td></tr><tr><td>alc. {NH3}</td><td>Amine</td></tr></table>
F SN1 rate :: \text{rate}=k[\text{RX}]
F SN2 rate :: \text{rate}=k[\text{RX}][\text{Nu}^-]
F SN1 order :: 3^\circ>2^\circ>1^\circ>\text{CH}_3\text{X}
F SN2 order :: \text{CH}_3\text{X}>1^\circ>2^\circ>3^\circ
M Mark the α-carbon (holding X) and decide 1°, 2° or 3°.
M 3°, allylic or benzylic → think carbocation → SN1.
M Methyl or 1° → little crowding → SN2.
M Same carbon skeleton? Then compare the leaving group: I is best.
T KCN gives cyanide, AgCN gives isocyanide. Remember: silver bonds are covalent, so N attacks.
Q 260519M | When an alkyl halide is heated with alcoholic KCN, the major product is formed by attack of
= the carbon atom of {CN-}
- the nitrogen atom of {CN-} || the oxygen atom of alcohol || the {K+} ion
c @ambi
> KCN is ionic, so free {CN-} ions are present. Both C and N have lone pairs.
> Attack through carbon forms a C–C bond, which is stronger than a C–N bond. So R–CN is the major product.
Q 260513M | The compound obtained when KCN reacts with an alkyl halide is
= alkyl cyanide (nitrile)
- alkyl isocyanide || alkyl nitrite || nitroalkane
c @ambi
> {R-X + KCN -> R-CN + KX}
> The carbon chain becomes longer by one carbon.
Q 260416E | {CH3CH2Br + AgCN(alc.) ->} P. The product P is
= {CH3CH2NC}
- {CH3CH2CN} || {CH3CH2NH2} || {CH3CN}
c @ambi
> AgCN is covalent: the C atom is bonded to Ag, so only N is free to attack.
> {C2H5Br + AgCN -> C2H5NC + AgBr}: ethyl isocyanide.
Q 260519M | Ethyl bromide reacts with alcoholic silver nitrite to give
= nitroethane
- ethyl nitrite || ethyl cyanide || ethanamine
c @ambi
> {AgNO2} is covalent, so attack is through N, not O.
> {C2H5Br + AgNO2 -> C2H5NO2 + AgBr}
Q 260420M | Which reagent converts an alkyl halide into an alkyl nitrite?
= {KNO2}
- {AgNO2} || KCN || {HNO3}
c @ambi
> {KNO2} is ionic. The negative charge is on O, so O attacks the carbon.
> {R-X + KNO2 -> R-O-N=O + KX}: alkyl nitrite. {AgNO2} gives the nitroalkane.
Q 260419M | {R-X + B -> R-NO2 + AgX}. The reagent B is
= {AgNO2}
- {KNO2} || {NaNO3} || {HNO2}
c @ambi
> The by-product AgX shows that B is a silver salt.
> The product is a nitroalkane, so B = {AgNO2}.
Q 260515E | Which statement about alkyl halides is correct?
= Primary halides mostly react by SN2 and tertiary halides by SN1
- Primary halides mostly react by SN1 and tertiary by SN2 || All alkyl halides react only by SN1 || All alkyl halides react only by SN2
c @sn2
> Primary: little crowding, unstable carbocation → SN2.
> Tertiary: very crowded, stable carbocation → SN1. Secondary halides can follow either.
Q 260514M | Which statement about the SN2 mechanism is NOT correct?
= It takes place in two steps through a carbocation
- Configuration is inverted || Its rate depends on both alkyl halide and nucleophile || The nucleophile attacks from the back side
c @sn2
> SN2 is a single step through a transition state. No carbocation is formed.
> A two-step path with a carbocation is SN1.
Q 260415E | Which is a correct feature of the SN2 mechanism?
= Bond making and bond breaking take place at the same time
- A carbocation is formed || Tertiary halides react fastest || The product is a racemic mixture
c @sn2
> The nucleophile starts to bond as the halide starts to leave, in one step.
> The other three describe SN1.
Q 260420M | Which of the following is NOT a feature of SN2?
= Rate is independent of the concentration of the nucleophile
- Inversion of configuration || Single-step mechanism || Second-order kinetics
c @sn2
f $\text{rate}=k[\text{RX}][\text{Nu}^-]$
> The rate-deciding step involves both RX and the nucleophile, so the rate depends on both.
> Independence from the nucleophile is a feature of SN1.
Q 260514M | {C2H5Br + OH- -> C2H5OH + Br-} is an example of
= nucleophilic substitution
- electrophilic substitution || nucleophilic addition || elimination
c @sub
> {OH-} is electron-rich: a nucleophile.
> It takes the place of {Br-}: substitution.
Q 260514M | Which alkyl halide undergoes alkaline hydrolysis by the SN1 mechanism most easily?
= {(CH3)3C-Br}
- {CH3Br} || {C2H5Br} || {(CH3)2CHBr}
c @sn1
> Remove {Br-} from each: {(CH3)3C+} (3°), {CH3+}, {C2H5+} (1°), {(CH3)2CH+} (2°).
> The tertiary carbocation is the most stable, so tert-butyl bromide is fastest.
Q 260416M | Which alkyl halide undergoes SN1 reaction most readily?
= 2-Iodo-2-methylpropane
- 2-Chloro-2-methylpropane || 1-Iodobutane || 2-Iodobutane
c @sn1
> SN1 needs a stable carbocation: the two tertiary halides are ahead.
> Between them compare the leaving group. C–I is weaker than C–Cl, so the iodide is faster.
Q 260416M | Which alkyl halide is hydrolysed fastest by the SN2 mechanism?
= {CH3I}
- {CH3Cl} || {C2H5I} || {(CH3)3CI}
c @sn2
> Methyl halides have the least crowding, so {CH3I} and {CH3Cl} are ahead.
> {I-} is a better leaving group than {Cl-}, so {CH3I} is the fastest.
Q 260513E | Which alkyl halide is the least reactive towards SN2?
= tert-Butyl bromide
- Methyl bromide || Ethyl bromide || Isopropyl bromide
c @sn2
> Three {CH3} groups block the back of the carbon.
> The nucleophile cannot come close, so tertiary halides hardly react by SN2.
Q 260512E | Tertiary alkyl halides are practically inert to SN2 substitution because of
= steric hindrance
- resonance || strong C–X bond || hydrogen bonding
c @sn2
> In SN2 the nucleophile must attack from the back of the C–X bond.
> Three bulky alkyl groups block this path: steric hindrance.
Q 260413E | Which of the following favours the SN1 mechanism?
= A polar protic solvent
- A primary alkyl halide || A strong nucleophile in high concentration || A polar aprotic solvent
c @sn1
> Water or alcohol surrounds and stabilises both the carbocation and the halide ion, so ionisation becomes easier.
> The other three conditions favour SN2.
Q 260417E | 2-Chlorobutane is heated with aqueous KOH. The product is
= butan-2-ol
- but-2-ene || but-1-ene || butan-1-ol
c @sub
> <b>Aqueous</b> KOH supplies {OH-}, which substitutes Cl.
> {CH3-CHCl-C2H5 + KOH -> CH3-CH(OH)-C2H5 + KCl}
! <b>Alcoholic</b> KOH gives elimination (but-2-ene). Read this word every time.

# elimination | Elimination, Wurtz & Grignard Reactions
N <ul><li><b>Dehydrohalogenation:</b> {R-CH2-CH2X + KOH(alc.) -> R-CH=CH2 + KX + H2O}. Ease: 3° &gt; 2° &gt; 1°.</li><li><b>Wurtz:</b> {2R-X + 2Na ->[dry ether] R-R + 2NaX}. A mixture of two halides RX and R′X gives three alkanes: R–R, R–R′ and R′–R′.</li><li><b>Grignard:</b> {R-X + Mg ->[dry ether] R-MgX}. Water destroys it: {RMgX + H2O -> RH + Mg(OH)X}.</li></ul>
F Saytzeff's rule :: \text{more substituted alkene is major}
F Wurtz :: \ce{2R-X + 2Na ->[dry ether] R-R + 2NaX}
F Grignard + water :: \ce{RMgX + H2O -> RH + Mg(OH)X}
M For elimination mark the β-carbons on both sides of C–X.
M Remove H from the β-carbon that has <b>fewer</b> hydrogens.
M For Wurtz, cut the product in the middle to find the alkyl halide.
T Aqueous KOH → alcohol. Alcoholic KOH → alkene.
Q 260520M | The order of reactivity of alkyl halides towards dehydrohalogenation is
= 3° &gt; 2° &gt; 1°
- 1° &gt; 2° &gt; 3° || 2° &gt; 3° &gt; 1° || 3° &gt; 1° &gt; 2°
c @elim
> A tertiary halide gives the most substituted alkene, which is the most stable.
> So it loses HX most easily.
Q 260514E | 2-Bromobutane is heated with alcoholic KOH. The major product is
= but-2-ene
- but-1-ene || butan-2-ol || butane
c @elim
> β-carbons: C1 ({CH3}, 3 H) and C3 ({CH2}, 2 H).
> Take H from C3, which has fewer H: {CH3-CH=CH-CH3}.
> But-2-ene has 2 alkyl groups on C=C, but-1-ene only 1. So but-2-ene is major.
Q 260420E | 2-Bromopentane is heated with alcoholic KOH. The major product is
= pent-2-ene
- pent-1-ene || pentan-2-ol || pentane
c @elim
> β-carbons: C1 (3 H) and C3 (2 H).
> H is removed from C3 by Saytzeff's rule: {CH3-CH=CH-CH2-CH3}, pent-2-ene.
Q 260514M | 1-Chlorobutane is heated with alcoholic KOH. The product is
= but-1-ene
- but-2-ene || butan-1-ol || 2-methylpropene
c @elim
> Cl is on C1, so there is only one β-carbon, C2.
> {CH3CH2CH2CH2Cl -> CH3CH2CH=CH2 + HCl}: but-1-ene.
Q 260513M | {(CH3)3C-Br + CH3ONa ->} major product
= 2-methylpropene
- tert-butyl methyl ether || 2-methylpropan-2-ol || 2-methylpropane
c {CH3O-} is a strong base as well as a nucleophile. With a crowded tertiary halide it removes H instead of attacking carbon.
> SN2 is blocked by three methyl groups.
> {CH3O-} removes a β-hydrogen: {(CH3)3CBr + CH3ONa -> (CH3)2C=CH2 + CH3OH + NaBr}.
! To make the ether use {(CH3)3CONa} and {CH3Br}: the tertiary part must be the alkoxide.
Q 260519E | {2CH3I + 2Na ->[dry ether]} P. The product P is
= ethane
- methane || ethene || propane
c @wurtz
> The two {CH3} groups join: {CH3-CH3}.
> {2CH3I + 2Na -> C2H6 + 2NaI}: ethane.
Q 260419M | Which compound is NOT obtained when a mixture of methyl bromide and ethyl bromide reacts with sodium in dry ether?
= Pentane
- Ethane || Propane || Butane
c @wurtz
> {CH3 + CH3}: ethane. {CH3 + C2H5}: propane. {C2H5 + C2H5}: butane.
> There is no way to get 5 carbons from these groups.
Q 260415M | A mixture of two different alkyl halides is treated with sodium in dry ether. How many alkanes can form?
= 3
- 1 || 2 || 4
c @wurtz
> Let the groups be R and R′. They can join as R–R, R–R′ and R′–R′.
> So 3 alkanes. That is why the Wurtz reaction is good only for symmetrical alkanes.
Q 260417E | 2-Chloro-2-methylbutane is treated with sodium in dry ether. The product is
= 3,3,4,4-tetramethylhexane
- 2,2,3,3-tetramethylbutane || 3,4-dimethylhexane || 2-methylbutane
c @wurtz
> The group is {CH3-CH2-C(CH3)2-}.
> Join two: {CH3-CH2-C(CH3)2-C(CH3)2-CH2-CH3}.
> Longest chain = 6 C, with two methyls on C3 and two on C4: 3,3,4,4-tetramethylhexane.
Q 260418E | A substrate S on treatment with sodium in dry ether gives 3,4-diethyl-3,4-dimethylhexane. S is
= 3-chloro-3-methylpentane
- 2-chloro-2-methylpentane || 3-chloropentane || 1-chloro-3-methylpentane
c @wurtz
> Cut the product at the middle bond (C3–C4). Each half is a carbon with {CH3}, {C2H5} and {C2H5}.
> With Cl on it: {(C2H5)2C(CH3)Cl}, which is 3-chloro-3-methylpentane.
Q 260512M | An alkyl magnesium halide reacts with water to give
= an alkane
- an alcohol || an alkene || an ether
c @grig
> {R-MgX + H2O -> R-H + Mg(OH)X}
> So the flask must be completely dry when a Grignard reagent is made.
Q 260419M | 2n moles of {C6H5Cl} react with 2n moles of sodium in dry ether to give n moles of
= biphenyl
- benzene || toluene || cyclohexane
c @wurtz
> {2C6H5Cl + 2Na -> C6H5-C6H5 + 2NaCl}: Fittig reaction.
> 2 mol give 1 mol, so 2n mol give n mol of biphenyl.

# haloarenes | Haloarenes & Uses of Polyhalogen Compounds
N <ul><li>Reactions on the ring: halogenation (o, p), nitration, sulphonation, Friedel–Crafts. All are electrophilic substitution.</li><li>Nucleophilic substitution needs 623 K and 300 atm, but becomes easy when –{NO2} groups are at ortho or para.</li></ul><table><tr><th>Compound</th><th>Use or effect</th></tr><tr><td>{CH2Cl2}</td><td>Paint remover; harms the cornea on contact with eyes</td></tr><tr><td>{CHCl3}</td><td>Solvent; with air and light forms poisonous phosgene {COCl2}</td></tr><tr><td>{CCl4}</td><td>Solvent, cleaning agent; damages the liver</td></tr><tr><td>{CHI3}</td><td>Antiseptic (frees iodine)</td></tr><tr><td>Freons</td><td>Refrigerants; damage the ozone layer</td></tr><tr><td>DDT</td><td>Insecticide; not biodegradable</td></tr><tr><td>γ-BHC (lindane, gammexane)</td><td>Insecticide</td></tr></table>
F Phosgene :: \ce{2CHCl3 + O2 ->[light] 2COCl2 + 2HCl}
F Directing effect :: \text{–X: ortho, para (deactivating)}
T Halogen on a ring: slows the reaction (−I) but directs to ortho and para (+R). Both statements are true together.
Q 260519E | Chlorobenzene reacts with acetyl chloride in the presence of anhydrous {AlCl3} to give mainly
= 4-chloroacetophenone
- 3-chloroacetophenone || benzyl chloride || 4-chlorotoluene
c @eas
> {AlCl3} makes the electrophile {CH3CO+} from {CH3COCl}: Friedel–Crafts acylation.
> Cl directs to ortho and para. Para is less crowded, so 4-chloroacetophenone is major.
! 4-Chlorotoluene forms with {CH3Cl} (alkylation).
Q 260515M | Chlorobenzene reacts with {Cl2} in the presence of anhydrous {FeCl3}. The major product is
= 1,4-dichlorobenzene
- 1,3-dichlorobenzene || 1,2-dichlorobenzene || 1,3,5-trichlorobenzene
c @eas
> {FeCl3} gives the electrophile {Cl+}.
> The first Cl directs the second to ortho and para. The para isomer is major.
Q 260513E | Halogenation, sulphonation and Friedel–Crafts reactions of haloarenes are
= electrophilic substitution reactions
- nucleophilic substitution reactions || electrophilic addition reactions || elimination reactions
c @eas
> The benzene ring is rich in electrons, so it is attacked by electrophiles ({Cl+}, {SO3}, {R+}).
> An H is replaced, so it is substitution and the stable ring is kept.
Q 260512M | Chlorobenzene shows very low reactivity towards nucleophilic substitution because
= the C–Cl bond has partial double-bond character due to resonance
- the C–Cl bond is longer than in alkyl halides || chlorine is not electronegative || the ring attracts nucleophiles
c @aryl
> A lone pair of Cl spreads into the ring, making the C–Cl bond shorter and stronger.
> The $sp^2$ carbon also holds the bond tightly, and the electron-rich ring repels nucleophiles.
Q 260513M | The γ-isomer of benzene hexachloride (BHC) is known as
= lindane
- DDT || freon || chloral
c @uses
> {C6H6 + 3Cl2 ->[UV] C6H6Cl6} gives several isomers.
> The γ-isomer is the active insecticide, called lindane or gammexane.
Q 260515E | Which compound damages the cornea when it comes in direct contact with the eyes?
= Dichloromethane
- Tetrachloromethane || Triiodomethane || Freon-12
c @uses
> Direct contact of {CH2Cl2} with the eyes can burn the cornea.
> {CCl4} mainly harms the liver, {CHI3} is an antiseptic and freons damage the ozone layer.
Q 260415M | Which halogen derivative forms phosgene in the presence of air and light?
= Chloroform
- Iodoform || Carbon tetrachloride || Dichloromethane
c @uses
> {2CHCl3 + O2 ->[light] 2COCl2 + 2HCl}
> Phosgene is very poisonous, so chloroform is kept in dark bottles filled to the top.
Q 260417M | Which element is NOT present in mustard gas?
= Oxygen
- Sulphur || Chlorine || Hydrogen
c Mustard gas is a war gas with the formula {ClCH2CH2-S-CH2CH2Cl}.
> The elements in the formula are C, H, Cl and S.
> There is no oxygen.
""")
C.bank('Halogen Derivatives', {'SN2 mechanism': ('substitution', '@sn2'), 'Name reactions': ('elimination', '@wurtz'), 'SN1 reactivity': ('substitution', '@sn1'), 'Preparation of haloalkanes': ('prepare', '@exch'), 'Uses of halogen compounds': ('haloarenes', '@uses'), 'Reactions of haloarenes': ('elimination', '@wurtz'),
       'Grignard reagent': ('elimination', '@grig'), 'Halogen exchange (Swarts reaction)': ('prepare', '@exch'), 'Preparation of haloarenes': ('prepare', 'In Sandmeyer’s reaction a diazonium group is replaced using a copper(I) salt.')})
C.write()
