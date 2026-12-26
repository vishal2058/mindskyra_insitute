#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 12 – Aldehydes, Ketones and Carboxylic Acids (MHT-CET PYQ practice)."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch12-aldehydes-ketones-and-carboxylic-acids', 'Aldehydes, Ketones and Carboxylic Acids')
C.dsl(r"""
K cls :: Aldehyde: –CHO at the end of a chain or on a ring. Ketone: C=O between two carbons. Simple (symmetrical) ketone: both groups same. Mixed: groups different.
K red :: Partial reduction must stop at the aldehyde. Rosenmund uses {H2} with Pd on {BaSO4} (poisoned catalyst); Stephen uses {SnCl2}/HCl; DIBAL-H reduces nitriles and esters without touching C=C.
K tol :: Toluene is oxidised to benzaldehyde by chromyl chloride (Etard reaction): the {CH3} group first forms a chromium complex, which stops further oxidation. Water then gives the aldehyde.
K gk :: Gattermann–Koch: CO + HCl act like formyl chloride and put –CHO on a benzene ring in the presence of anhydrous {AlCl3}/CuCl.
K gcn :: A Grignard reagent adds to R–C≡N to form an imine salt. Acid hydrolysis changes it to a ketone.
K cd :: Dialkyl cadmium changes an acyl chloride to a ketone. It is not reactive enough to attack the ketone further.
K nuc :: The carbonyl carbon is partly positive, so nucleophiles attack it. Less crowding and less electron push = more reactive: HCHO &gt; {CH3CHO} &gt; other aldehydes &gt; ketones &gt; aromatic ketones.
K grig :: Grignard reagent + carbonyl compound, then water: HCHO → 1° alcohol, other aldehydes → 2° alcohol, ketones → 3° alcohol.
K nh2 :: Ammonia derivatives {H2N-Z} add to C=O and lose water to form C=N–Z. {NH2OH} gives oxime, {NH2NH2} hydrazone, semicarbazide gives semicarbazone.
K rco :: Reduction of C=O to {CH2}: Clemmensen (Zn–Hg, conc. HCl) or Wolff–Kishner ({NH2NH2}, then KOH in ethylene glycol).
K ald :: Aldol condensation needs at least one α-hydrogen. Dilute NaOH joins two molecules to a β-hydroxy compound, which loses water on heating to give an α,β-unsaturated carbonyl compound.
K can :: Aldehydes with <b>no</b> α-hydrogen (HCHO, {C6H5CHO}) with conc. NaOH undergo Cannizzaro reaction: one molecule is oxidised to the acid salt, another is reduced to the alcohol.
K halo :: Haloform reaction is given by compounds with {CH3-CO-} or {CH3-CH(OH)-}. With {I2}/NaOH they give yellow iodoform {CHI3}.
K test :: Aldehydes are easily oxidised, ketones are not. So aldehydes reduce Tollens' reagent (silver mirror), Fehling's solution (red {Cu2O}) and turn Schiff's reagent pink.
K acet :: Alcohols add to aldehydes in dry HCl. One molecule gives a hemiacetal, two give an acetal. Diols give cyclic products.
K bp :: Boiling points (similar mass): carboxylic acid &gt; alcohol &gt; ketone &gt; aldehyde &gt; ether &gt; hydrocarbon. Acids form dimers through two hydrogen bonds.
K acid :: Carboxylic acids are acidic because the carboxylate ion is stabilised by resonance over two oxygen atoms. Electron-pulling groups (Cl, {NO2}) near –COOH increase acidity; alkyl groups decrease it.
K acr :: –COOH reactions: –OH is replaced (by Cl, OR, {NH2}), or the group is reduced to {CH2OH}, or it is lost as {CO2}.

# names | Classification, Names & Physical Properties
N <ul><li>General formula of aldehydes and ketones: C<sub>n</sub>H<sub>2n</sub>O. Carboxylic acids: C<sub>n</sub>H<sub>2n</sub>O<sub>2</sub>.</li><li>Acetone, benzophenone, pentan-3-one: simple ketones. Butan-2-one, acetophenone: mixed ketones.</li><li>Aromatic aldehyde: –CHO directly on the ring (benzaldehyde, salicylaldehyde).</li></ul><table><tr><th>Common name</th><th>Structure</th></tr><tr><td>Oxalic acid</td><td>HOOC–COOH</td></tr><tr><td>Malonic acid</td><td>{HOOC-CH2-COOH}</td></tr><tr><td>Succinic acid</td><td>HOOC–({CH2})<sub>2</sub>–COOH</td></tr><tr><td>Glutaric acid</td><td>HOOC–({CH2})<sub>3</sub>–COOH</td></tr><tr><td>Adipic acid</td><td>HOOC–({CH2})<sub>4</sub>–COOH</td></tr></table>
F Aldehyde, ketone :: \ce{C_{n}H_{2n}O}
F Boiling point :: \text{acid}>\text{alcohol}>\text{ketone}>\text{aldehyde}>\text{ether}
T Dicarboxylic acids in order: Oxalic, Malonic, Succinic, Glutaric, Adipic = “Oh My Such Good Apples” for 0, 1, 2, 3, 4 {CH2} groups.
Q 260519E | In which pair are both compounds mixed ketones?
= Butan-2-one and acetophenone
- Propanone and butan-2-one || Benzophenone and acetophenone || Propanone and pentan-3-one
c @cls
> Butan-2-one: {CH3} and {C2H5}, different. Acetophenone: {CH3} and {C6H5}, different. Both mixed.
> Propanone ({CH3}, {CH3}), benzophenone ({C6H5}, {C6H5}) and pentan-3-one ({C2H5}, {C2H5}) are simple.
Q 240515E 220811M | Which of the following is a simple (symmetrical) ketone?
= Pentan-3-one
- Butan-2-one || Pentan-2-one || Acetophenone
c @cls
> Pentan-3-one is {C2H5-CO-C2H5}: same group on both sides.
> The others have different groups on the two sides.
Q 260514M | Benzaldehyde is
= an aromatic aldehyde
- an aliphatic aldehyde || an aromatic ketone || a mixed ketone
c @cls
> {C6H5-CHO} has –CHO directly on the benzene ring, so it is an aromatic aldehyde.
Q 260419E | Which of the following is an aromatic aldehyde?
= Salicylaldehyde
- Crotonaldehyde || Phenylethanal || Valeraldehyde
c In an aromatic aldehyde the –CHO group is joined directly to the ring.
> Salicylaldehyde is 2-hydroxybenzaldehyde: –CHO on the ring.
> Phenylethanal {C6H5CH2CHO} has –CHO on the side chain, so it is treated as aliphatic. The other two have no ring.
Q 260419M | In which aldehyde is the –CHO group NOT attached to an $sp^3$ carbon?
= Benzaldehyde
- Ethanal || Propanal || Phenylethanal
c Find the carbon next to –CHO and count its bonds: 4 single bonds means $sp^3$, a double or aromatic bond means $sp^2$.
> Benzaldehyde: –CHO is on a ring carbon, $sp^2$.
> Ethanal ({CH3}), propanal ({CH2}) and phenylethanal ({CH2}): $sp^3$.
Q 260419M | Which aldehyde contains two –CHO groups?
= Glyoxal
- Acrolein || Crotonaldehyde || Formaldehyde
c Common names of aldehydes must be linked with their structures.
> Glyoxal is ethanedial, OHC–CHO: two –CHO groups.
> Acrolein {CH2=CH-CHO} and crotonaldehyde {CH3-CH=CH-CHO} have one each.
Q 240504E | The general molecular formula of saturated aliphatic aldehydes is
= C<sub>n</sub>H<sub>2n</sub>O
- C<sub>n</sub>H<sub>2n+2</sub>O || C<sub>n</sub>H<sub>2n−2</sub>O || C<sub>n</sub>H<sub>2n</sub>O<sub>2</sub>
c A saturated alcohol is C<sub>n</sub>H<sub>2n+2</sub>O. An aldehyde has 2 H less because of the C=O bond.
> Check with ethanal {CH3CHO}: {C2H4O}, n = 2 and H = 4 = 2n.
Q 250427E | Which compound has the higher boiling point than the others?
= Propan-1-ol
- Propanal || Propanone || Methoxyethane
c @bp
> All have nearly the same molar mass (58–60).
> Only propan-1-ol has an O–H group, so it forms hydrogen bonds between molecules: 370 K. Propanone 329 K, propanal 322 K.
Q 250423M | Which of the following has the highest boiling point?
= Ethanoic acid
- Propan-1-ol || Propanal || Butane
c @bp
> All have molar mass near 60.
> Ethanoic acid forms dimers with two hydrogen bonds: 391 K. Propan-1-ol 370 K, propanal 322 K, butane 273 K.
Q 250423E | Which of the following has the lowest boiling point?
= Butane
- Propanal || Propanone || Propan-1-ol
c @bp
> Butane is non-polar: only weak van der Waals forces.
> Propanal and propanone are polar, propan-1-ol has hydrogen bonds. So butane is lowest.
Q 240510E | Which aldehyde gives a buttery odour to margarine?
= Butanal
- Methanal || Benzaldehyde || Ethanal
c Many aldehydes have a smell and are used in food and perfumes.
> Butyraldehyde (butanal) is used in margarine for its buttery odour.
> Benzaldehyde smells of bitter almonds, methanal is used in formalin.
Q 260413E | Formalin (40% aqueous formaldehyde) is used
= to preserve biological specimens
- as an artificial sweetener || as a fuel || as an anaesthetic
c Formaldehyde hardens proteins and kills microorganisms.
> So its aqueous solution, formalin, is used as a preservative and disinfectant. It is also used to make Bakelite.

# preparation | Preparation of Aldehydes & Ketones
N <table><tr><th>Name</th><th>Change</th><th>Reagent</th></tr><tr><td>Rosenmund</td><td>RCOCl → RCHO</td><td>{H2}, Pd–{BaSO4}</td></tr><tr><td>Stephen</td><td>RCN → RCHO</td><td>{SnCl2}/HCl, then {H3O+}</td></tr><tr><td>DIBAL-H</td><td>RCN → RCHO (C=C safe)</td><td>DIBAL-H, then {H3O+}</td></tr><tr><td>Etard</td><td>{C6H5CH3} → {C6H5CHO}</td><td>{CrO2Cl2} in {CS2}, then {H3O+}</td></tr><tr><td>Gattermann–Koch</td><td>{C6H6} → {C6H5CHO}</td><td>CO + HCl, {AlCl3}/CuCl</td></tr><tr><td>Friedel–Crafts</td><td>{C6H6} → ketone</td><td>RCOCl, {AlCl3}</td></tr><tr><td>Grignard + nitrile</td><td>RCN → RCOR′</td><td>R′MgX, then {H3O+}</td></tr><tr><td>Dialkyl cadmium</td><td>RCOCl → RCOR′</td><td>{R'2Cd}</td></tr></table>
F Rosenmund :: \ce{RCOCl + H2 ->[Pd-BaSO4] RCHO + HCl}
F Stephen :: \ce{R-C#N ->[SnCl2/HCl][H3O+] R-CHO}
F Ketone from nitrile :: \ce{R-C#N ->[R'MgX][H3O+] R-CO-R'}
M Count carbons: nitrile carbon becomes the C=O carbon.
M Nitrile + reducing agent → aldehyde. Nitrile + Grignard → ketone.
M Acyl chloride + {H2} → aldehyde. Acyl chloride + {R2Cd} → ketone.
T Same start, different reagent: from R–C≡N, {SnCl2}/HCl gives an aldehyde, R′MgX gives a ketone, Na/{C2H5OH} gives an amine.
Q 260520M | The conversion of toluene to benzaldehyde with chromyl chloride is called
= Etard reaction
- Rosenmund reduction || Stephen reaction || Gattermann–Koch reaction
c @tol
> {C6H5CH3 ->[CrO2Cl2/CS2][H3O+] C6H5CHO}
> Chromyl chloride is the mark of the Etard reaction.
Q 260519M | The reagent used in the Etard reaction is
= {CrO2Cl2} in {CS2}
- {CrO3} in acetic anhydride || {SnCl2}/HCl || CO/HCl with {AlCl3}
c @tol
> Etard: chromyl chloride, {CrO2Cl2}, dissolved in {CS2} (or {CCl4}).
> {SnCl2}/HCl is Stephen, CO/HCl is Gattermann–Koch.
Q 260417E 250419M | Toluene is treated with {CrO2Cl2} in {CS2} and the complex formed is hydrolysed. The product is
= benzaldehyde
- benzoic acid || benzyl alcohol || benzyl chloride
c @tol
> Step 1: {CH3} group forms a brown chromium complex.
> Step 2: acid hydrolysis breaks it to {C6H5CHO}.
Q 260515M | Which compound is used to prepare aliphatic aldehydes by Rosenmund reduction?
= Acyl chloride
- Alkyl chloride || Carboxylic acid || Alkyl cyanide
c @red
> {R-CO-Cl + H2 ->[Pd-BaSO4] R-CHO + HCl}
> So the starting compound is an acyl chloride.
Q 260418M 250505E | Benzoyl chloride is converted to benzaldehyde using
= {H2} with Pd–{BaSO4}
- {LiAlH4} || {SnCl2}/HCl || {CrO2Cl2}
c @red
> {C6H5COCl + H2 ->[Pd-BaSO4] C6H5CHO + HCl}
> {BaSO4} partly poisons the palladium, so the aldehyde is not reduced further to alcohol. {LiAlH4} would give benzyl alcohol.
Q 250426E | Hex-3-enenitrile is treated with DIBAL-H and then with {H3O+}. The product is
= hex-3-enal
- hexanal || hex-3-en-1-ol || hex-3-en-1-amine
c @red
> DIBAL-H reduces –C≡N to –CH=N–, and acid changes it to –CHO.
> The C=C bond is not affected and the number of carbons stays the same: hex-3-enal.
Q 260418E | Pent-3-enenitrile is treated with DIBAL-H followed by {H3O+}. The product is
= pent-3-enal
- pentanal || pent-3-en-1-ol || but-2-enal
c @red
> {CH3-CH=CH-CH2-C#N ->[DIBAL-H][H3O+] CH3-CH=CH-CH2-CHO}
> Only the –C≡N group changes. The C=C bond and the 5 carbons remain.
Q 250422E | A substrate A gives pent-3-enal with DIBAL-H followed by hydrolysis. A is
= pent-3-enenitrile
- pent-3-en-1-ol || pentanenitrile || but-2-enenitrile
c @red
> –CHO comes from –C≡N with the same number of carbons, and C=C stays at C3.
> So A = {CH3-CH=CH-CH2-C#N}, pent-3-enenitrile.
Q 260418M | Isopropyl cyanide is treated with {SnCl2}/HCl and then hydrolysed. The product is
= 2-methylpropanal
- butanal || 2-methylpropan-1-amine || propanone
c @red
> Isopropyl cyanide: {(CH3)2CH-C#N}.
> Stephen reaction changes –C≡N to –CHO: {(CH3)2CH-CHO}, 2-methylpropanal.
Q 250423E | Ethanenitrile is treated with {SnCl2}/HCl followed by hydrolysis. The product is
= ethanal
- ethanamine || ethanoic acid || propanone
c @red
> {CH3-C#N ->[SnCl2/HCl] CH3-CH=NH.HCl ->[H3O+] CH3-CHO}
> The nitrile has 2 carbons, so ethanal is formed.
Q 250419E | Benzonitrile is treated with {SnCl2}/HCl and then hydrolysed to give
= benzaldehyde
- benzylamine || benzoic acid || benzophenone
c @red
> Stephen reaction: {C6H5CN ->[SnCl2/HCl][H3O+] C6H5CHO}
Q 260418M 260417E | Benzonitrile gives benzophenone when treated (followed by hydrolysis) with
= {C6H5MgBr}
- {CH3MgBr} || {SnCl2}/HCl || DIBAL-H
c @gcn
> Benzophenone is {C6H5-CO-C6H5}. The nitrile supplies {C6H5-C}, so the second {C6H5} must come from the Grignard reagent.
> {C6H5CN ->[C6H5MgBr][H3O+] C6H5-CO-C6H5}
Q 260512E | Acetonitrile is treated with {CH3MgCl} in ether and then hydrolysed with acid. The product is
= propanone
- ethanal || propan-2-ol || 2-methylpropan-2-ol
c @gcn
> {CH3-C#N + CH3MgCl -> (CH3)2C=N-MgCl}
> {(CH3)2C=N-MgCl ->[H3O+] CH3-CO-CH3 + NH3}: propanone.
Q 260411M | A Grignard reagent reacts with an alkyl cyanide followed by acid hydrolysis to give
= a ketone
- an aldehyde || a tertiary alcohol || a carboxylic acid
c @gcn
> The nitrile carbon becomes C=O, with one alkyl group on each side: a ketone.
Q 250419E | {CH3MgBr ->[CdCl2] A ->[CH3COCl] B}. The product B is
= propanone
- ethanal || 2-methylpropan-2-ol || butanone
c @cd
> {2CH3MgBr + CdCl2 -> (CH3)2Cd + 2MgBrCl}: A = dimethylcadmium.
> {2CH3COCl + (CH3)2Cd -> 2CH3COCH3 + CdCl2}: B = propanone.
Q 240511M | Excess benzoyl chloride reacts with dimethylcadmium to give
= acetophenone
- benzophenone || benzaldehyde || propanone
c @cd
> {2C6H5COCl + (CH3)2Cd -> 2C6H5-CO-CH3 + CdCl2}
> {C6H5COCH3} is acetophenone.
Q 230514E | A substrate A reacts with dimethylcadmium to give propanone. A is
= ethanoyl chloride
- propanoyl chloride || methanoyl chloride || chloroethane
c @cd
> Propanone = {CH3CO-} + {-CH3}. Dimethylcadmium supplies one {CH3}.
> So A supplies {CH3CO-}: {CH3COCl}, ethanoyl chloride.
Q 250420M 240510M | Benzene is converted to benzaldehyde by CO and HCl in the presence of anhydrous {AlCl3}. This is
= Gattermann–Koch formylation
- Etard reaction || Rosenmund reduction || Friedel–Crafts alkylation
c @gk
> {C6H6 + CO ->[HCl, AlCl3/CuCl] C6H5CHO}
> A formyl (–CHO) group is introduced, so it is called formylation.

# addition | Nucleophilic Addition & Reactions with Ammonia Derivatives
N <h4>Reactivity order</h4><p>HCHO &gt; {CH3CHO} &gt; {C2H5CHO} &gt; {CH3COCH3} &gt; {C6H5COCH3} &gt; {C6H5COC6H5}</p>
N <table><tr><th>Reagent</th><th>Product</th></tr><tr><td>HCN</td><td>Cyanohydrin</td></tr><tr><td>{NaHSO3}</td><td>Bisulphite adduct (crystals)</td></tr><tr><td>{NH2OH}</td><td>Oxime</td></tr><tr><td>{NH2NH2}</td><td>Hydrazone</td></tr><tr><td>{C6H5NHNH2}</td><td>Phenylhydrazone</td></tr><tr><td>{NH2NHCONH2}</td><td>Semicarbazone</td></tr><tr><td>ROH, dry HCl</td><td>Hemiacetal, acetal</td></tr><tr><td>RMgX, then {H3O+}</td><td>Alcohol</td></tr></table>
F General addition :: \ce{R2C=O + H2N-Z -> R2C=N-Z + H2O}
F Grignard :: \text{HCHO}\to1^\circ,\ \text{RCHO}\to2^\circ,\ \text{R}_2\text{CO}\to3^\circ
M Compare two things: how many alkyl groups, and how big.
M Fewer and smaller groups = more reactive.
M An aromatic ring reduces reactivity by resonance.
T With Grignard, just count: groups on C=O carbon + 1 new group gives the class of alcohol.
Q 260519E 260513M | Which compound is the most reactive towards nucleophilic addition?
= Methanal
- Ethanal || Propanone || Benzophenone
c @nuc
> HCHO has two small H atoms and no alkyl group to push electrons.
> Its carbonyl carbon is the most positive and the least crowded, so it reacts fastest.
Q 260415M | Aldehydes are more reactive than ketones towards nucleophilic attack because
= ketones have two alkyl groups that cause crowding and push electrons
- aldehydes have a larger molar mass || ketones have no carbonyl group || aldehydes form hydrogen bonds
c @nuc
> Steric reason: two alkyl groups block the approach of the nucleophile.
> Electronic reason: two alkyl groups push electrons and reduce the positive charge on carbon.
Q 260514E | Which reagent forms an oxime with a ketone?
= {NH2OH}
- {NH2NH2} || {NH2CONHNH2} || HCN
c @nh2
> {R2C=O + H2N-OH -> R2C=N-OH + H2O}
> {R2C=NOH} is an oxime. {NH2NH2} gives a hydrazone.
Q 260512M 260413M | Which reagent converts a ketone into a semicarbazone?
= {H2N-NH-CO-NH2}
- {NH2OH} || {NH2NH2} || {C6H5NHNH2}
c @nh2
> {H2N-NH-CO-NH2} is semicarbazide.
> {R2C=O + H2N-NH-CO-NH2 -> R2C=N-NH-CO-NH2 + H2O}
Q 260413M 260519M 240509E | The product of the reaction of a ketone with {NH2NH2} (first step of Wolff–Kishner reduction) is
= a hydrazone
- an oxime || a semicarbazone || an amine
c @nh2
> {R2C=O + H2N-NH2 -> R2C=N-NH2 + H2O}
> {R2C=N-NH2} is a hydrazone. On heating with KOH in glycol it loses {N2} and gives {R2CH2}.
Q 260514M | Alkanones react with ethane-1,2-diol in dry HCl to form
= cyclic ketals
- hemiacetals || carboxylic acids || esters
c @acet
> One diol molecule has two –OH groups. Both join the same carbonyl carbon.
> This closes a five-membered ring: a cyclic ketal (ethylene ketal). It protects the C=O group.
Q 230510M | Which of the following is a hemiacetal?
= {CH3-CH(OH)-OC2H5}
- {CH3-CH(OC2H5)2} || {CH3-CO-OC2H5} || {C2H5-O-C2H5}
c @acet
> A hemiacetal has –OH and –OR on the same carbon.
> Second option has two –OR: an acetal. Third is an ester, fourth an ether.
Q 240509M | Which reagent converts acetaldehyde to acetaldehyde cyanohydrin?
= HCN
- {CH3CN} || {NH2OH} || {SnCl2}/HCl
c Cyanohydrin has –OH and –CN on the same carbon.
> {CH3CHO + HCN -> CH3-CH(OH)-CN}
Q 260512E 260413M | A Grignard reagent reacts with an aldehyde other than formaldehyde, followed by hydrolysis, to give
= a secondary alcohol
- a primary alcohol || a tertiary alcohol || a ketone
c @grig
> {R-CHO + R'MgX -> R-CH(R')-OMgX ->[H3O+] R-CH(R')-OH}
> The –OH carbon has two alkyl groups: secondary.
Q 260420M | Which compound gives a tertiary alcohol with a Grignard reagent followed by hydrolysis?
= Butanone
- Ethanal || Methanal || Propanal
c @grig
> A ketone already has two alkyl groups on C=O. The Grignard reagent adds the third: tertiary.
> Butanone is the only ketone here.
Q 260419M | Ethyl methyl ketone reacts with {CH3MgBr} followed by hydrolysis to give
= 2-methylbutan-2-ol
- pentan-2-ol || 2-methylpropan-2-ol || 3-methylbutan-2-ol
c @grig
> {CH3-CO-C2H5 + CH3MgBr ->[H3O+] (CH3)2C(OH)-C2H5}
> Longest chain: 4 C, –OH and {CH3} on C2: 2-methylbutan-2-ol.
Q 240503E | Formaldehyde reacts with {CH3MgBr} in dry ether followed by hydrolysis to give
= a primary alcohol
- a secondary alcohol || a tertiary alcohol || a carboxylic acid
c @grig
> {HCHO + CH3MgBr ->[H3O+] CH3-CH2OH}: ethanol, a primary alcohol.
Q 230514E | Compound A reacts with {C2H5MgBr} and then water to give 3-methylpentan-3-ol. A is
= butan-2-one
- propanone || pentan-3-one || butanal
c @grig
> 3-Methylpentan-3-ol: the –OH carbon has {CH3}, {C2H5} and {C2H5}.
> One {C2H5} came from the Grignard reagent. Left: {CH3-CO-C2H5}, butan-2-one.
> Pentan-3-one would give 3-ethylpentan-3-ol, so it is not A.
Q 230513E | Which alcohol can NOT be prepared by the action of a Grignard reagent on methanal?
= Propan-2-ol
- Ethanol || Propan-1-ol || Phenylmethanol
c @grig
> Methanal always gives a primary alcohol, {R-CH2OH}.
> Propan-2-ol is secondary, so it cannot be made this way.

# reactions | Aldol, Cannizzaro, Haloform & Reduction
N <ul><li><b>Aldol</b> (dilute NaOH, α-H needed): {2CH3CHO -> CH3CH(OH)CH2CHO ->[\Delta] CH3CH=CHCHO + H2O}</li><li><b>Cross aldol</b> of two aldehydes with α-H gives 4 products.</li><li><b>Cannizzaro</b> (conc. NaOH, no α-H): {2HCHO + NaOH -> HCOONa + CH3OH}</li><li><b>Crossed Cannizzaro:</b> HCHO + {C6H5CHO}: HCHO is oxidised to HCOONa and {C6H5CHO} is reduced to {C6H5CH2OH}.</li><li><b>Haloform:</b> {CH3COR + 3I2 + 4NaOH -> CHI3 + RCOONa + 3NaI + 3H2O}</li></ul>
F Clemmensen :: \ce{R2C=O ->[Zn-Hg][conc. HCl] R2CH2}
F Wolff–Kishner :: \ce{R2C=O ->[NH2NH2][KOH, glycol, \Delta] R2CH2}
F Aldol product on heating :: \text{β-hydroxy}\to\text{α,β-unsaturated}
M Is there an α-hydrogen? Yes + dilute alkali → aldol.
M No α-hydrogen + concentrated alkali → Cannizzaro.
M {CH3CO-} group + halogen in alkali → haloform.
T {H2}/Ni reduces both C=C and C=O. {LiAlH4} and {NaBH4} reduce only C=O.
Q 260520M | In the haloform reaction, which group is converted to haloform?
= {CH3-CO-} group
- –CHO group || –{CH2}– group || –COOH group
c @halo
> All three H atoms of {CH3} next to C=O are replaced by halogen: {CX3-CO-R}.
> Alkali then breaks the C–C bond: {CHX3 + R-COONa}.
Q 260411M | Acetaldehyde with iodine and NaOH forms
= iodoform and sodium formate
- iodoform and sodium acetate || iodoethane and sodium formate || acetic acid only
c @halo
> {CH3CHO + 3I2 + 4NaOH -> CHI3 + HCOONa + 3NaI + 3H2O}
> The {CH3} carbon becomes {CHI3} and the –CHO part becomes HCOONa.
Q 260413E 250426M | Which compound does NOT give a positive iodoform test?
= Pentan-3-one
- Ethanal || Propanone || Butan-2-one
c @halo
> Look for {CH3-CO-}. Ethanal, propanone and butan-2-one have it.
> Pentan-3-one is {C2H5-CO-C2H5}: no {CH3-CO-} group.
Q 260515E | Which compound gives 4-methylpent-3-en-2-one by aldol condensation followed by dehydration?
= Propanone
- Ethanal || Butanone || Propanal
c @ald
> 4-Methylpent-3-en-2-one has 6 carbons, so it is made from two 3-carbon molecules.
> {2CH3COCH3 ->[Ba(OH)2] (CH3)2C(OH)CH2COCH3 ->[\Delta] (CH3)2C=CH-CO-CH3 + H2O}
> So the starting compound is propanone. Propanal would give an aldehyde.
Q 250423E 240503M | Propanone is treated with {Ba(OH)2} and the product is heated to remove water. The final product (mesityl oxide) is
= {(CH3)2C=CH-CO-CH3}
- {(CH3)2C(OH)-CH2-CO-CH3} || {CH3-CH=CH-CHO} || {CH3-CH=CH-CO-CH3}
c @ald
> First product: {(CH3)2C(OH)-CH2-CO-CH3}, a β-hydroxy ketone (diacetone alcohol).
> Loss of water gives {(CH3)2C=CH-CO-CH3}: 4-methylpent-3-en-2-one, mesityl oxide.
Q 250420E | Ethanal is treated with dilute NaOH and the product is heated with loss of water. The final product B is
= but-2-enal
- 3-hydroxybutanal || butanal || but-3-enal
c @ald
> A: {CH3-CH(OH)-CH2-CHO}, 3-hydroxybutanal (aldol).
> B: {CH3-CH=CH-CHO}, but-2-enal (crotonaldehyde).
Q 260512M | Which statement about aldol condensation is true?
= It needs a carbonyl compound with at least one α-hydrogen
- It is given by benzaldehyde alone || It needs concentrated NaOH and no α-hydrogen || It is a reaction of carboxylic acids
c @ald
> Dilute alkali removes an α-hydrogen to form a carbanion, which attacks another C=O. Without α-H this cannot start.
> Benzaldehyde alone has no α-H.
Q 260411E | A mixture of ethanal and propanal is treated with dilute NaOH. The number of aldol products formed is
= 4
- 1 || 2 || 3
c @ald
> Both aldehydes have α-hydrogen, so each can act as the attacking part or as the part attacked.
> Self aldols: ethanal + ethanal, propanal + propanal (2).
> Cross aldols: ethanal attacks propanal, propanal attacks ethanal (2). Total 4.
Q 260514E 260512M | Which aldehyde undergoes the Cannizzaro reaction?
= {C6H5CHO}
- {CH3CHO} || {C2H5CHO} || {C6H5CH2CHO}
c @can
> α-Carbon is the carbon next to –CHO.
> In {C6H5CHO} the α-carbon is a ring carbon with no H: Cannizzaro is possible.
> The others have α-H and give aldol with alkali.
Q 260415M | Which statement about the Cannizzaro reaction is true?
= One molecule of aldehyde is oxidised and another is reduced
- It is given by aldehydes with α-hydrogen || It needs dilute alkali || Only an acid salt is formed
c @can
> {2C6H5CHO + NaOH -> C6H5COONa + C6H5CH2OH}
> One molecule goes to the acid salt (oxidation), the other to the alcohol (reduction): disproportionation.
Q 250426M | Formaldehyde and benzaldehyde are heated with conc. NaOH. The products are
= sodium formate and benzyl alcohol
- sodium benzoate and methanol || sodium formate and methanol only || benzoic acid and formic acid
c @can
> Both have no α-H: crossed Cannizzaro.
> HCHO is oxidised more easily, so it becomes HCOONa. Benzaldehyde is reduced to {C6H5CH2OH}.
Q 260411M | Which of the following is a disproportionation reaction?
= Cannizzaro reaction
- Aldol condensation || Clemmensen reduction || Etard reaction
c @can
> In disproportionation the same substance is both oxidised and reduced.
> This happens to the aldehyde in the Cannizzaro reaction.
Q 260512M | Reduction of a carbonyl group to {CH2} with Zn–Hg and conc. HCl is
= Clemmensen reduction
- Wolff–Kishner reduction || Rosenmund reduction || Stephen reduction
c @rco
> Zinc amalgam with conc. HCl (acidic medium) = Clemmensen.
> Hydrazine with KOH (basic medium) = Wolff–Kishner.
Q 250425M 250427E | Reduction of a ketone to an alkane using hydrazine, then KOH in ethylene glycol with heat, is
= Wolff–Kishner reduction
- Clemmensen reduction || Etard reaction || Rosenmund reduction
c @rco
> {R2C=O ->[NH2NH2] R2C=N-NH2 ->[KOH, glycol] R2CH2 + N2}
> Hydrazine identifies the Wolff–Kishner reaction.
Q 240502E | Ethyl phenyl ketone is treated with {NH2NH2} and then heated with KOH in ethylene glycol. The product is
= n-propylbenzene
- isopropylbenzene || ethylbenzene || 1-phenylpropan-1-ol
c @rco
> {C6H5-CO-C2H5}: the C=O becomes {CH2}.
> {C6H5-CH2-CH2-CH3}: n-propylbenzene, a straight-chain alkylbenzene.
Q 260416M | {CH3-CH=CH-CH2-CHO} gives P with {H2}/Ni and Q with {LiAlH4} followed by hydrolysis. P and Q are
= pentan-1-ol and pent-3-en-1-ol
- pent-3-en-1-ol and pentan-1-ol || pentanal and pent-3-en-1-ol || pentan-1-ol and pentanal
c {H2}/Ni reduces both C=C and C=O. {LiAlH4} reduces C=O but leaves an isolated C=C.
> P: both groups are reduced: {CH3CH2CH2CH2CH2OH}, pentan-1-ol.
> Q: only –CHO is reduced: {CH3-CH=CH-CH2-CH2OH}, pent-3-en-1-ol.
Q 260416E | Acetone is heated with {CrO3} (strong oxidation). The main organic product is
= ethanoic acid
- propanoic acid || propan-2-ol || ethanal
c Ketones resist mild oxidation. Strong oxidising agents break the C–C bond next to C=O and give acids with fewer carbons.
> {CH3-CO-CH3 ->[O] CH3COOH + CO2 + H2O}
> The main organic product has 2 carbons: ethanoic acid.

# tests | Tests for Aldehydes & Ketones
N <table><tr><th>Test</th><th>Observation</th><th>Given by</th></tr><tr><td>Tollens' (ammoniacal {AgNO3})</td><td>Silver mirror</td><td>All aldehydes</td></tr><tr><td>Fehling's</td><td>Red {Cu2O}</td><td>Aliphatic aldehydes</td></tr><tr><td>Schiff's</td><td>Pink / magenta</td><td>Aldehydes</td></tr><tr><td>Sodium nitroprusside</td><td>Red colour</td><td>Ketones with {CH3CO-} or α-H</td></tr><tr><td>2,4-DNP</td><td>Orange-yellow ppt</td><td>Both</td></tr></table>
F Tollens' test :: \ce{RCHO + 2[Ag(NH3)2]+ + 3OH- -> RCOO- + 2Ag + 4NH3 + 2H2O}
F Fehling's test :: \ce{RCHO + 2Cu^2+ + 5OH- -> RCOO- + Cu2O + 3H2O}
T Benzaldehyde gives Tollens' test but <b>not</b> Fehling's test. This difference is a favourite question.
Q 260520M 230509E | Which compound gives a silver mirror with ammoniacal silver nitrate?
= Propanal
- Propanone || Propan-1-ol || Acetophenone
c @test
> The reagent is Tollens' reagent. It oxidises aldehydes and is reduced to metallic silver.
> Propanal is the only aldehyde.
Q 260416M | In Tollens' test, an aldehyde gives
= a shining silver mirror on the test tube
- a red precipitate || a pink colour || a yellow precipitate
c @test
> {[Ag(NH3)2]+} is reduced to Ag, which sticks to the glass.
> Red precipitate = Fehling, pink = Schiff, yellow = iodoform.
Q 260515E 260420E | Which compound gives a pink colour with Schiff's reagent?
= Ethanal
- Propanone || Ethanoic acid || Benzophenone
c @test
> Schiff's reagent is given by aldehydes, not by ketones or acids.
> Ethanal is the only aldehyde here.
Q 260513M | Benzaldehyde on oxidation with {KMnO4} gives
= benzoic acid
- benzyl alcohol || benzene || acetophenone
c @test
> {C6H5CHO ->[KMnO4] C6H5COOH}. An aldehyde is oxidised to an acid with the same number of carbons.

# acids | Carboxylic Acids
N <h4>Acid strength</h4><p>{CF3COOH} &gt; {CCl3COOH} &gt; {CHCl2COOH} &gt; {ClCH2COOH} &gt; HCOOH &gt; {C6H5COOH} &gt; {CH3COOH}</p>
N <table><tr><th>Reagent</th><th>Product from RCOOH</th></tr><tr><td>{SOCl2}, {PCl5}</td><td>RCOCl</td></tr><tr><td>R′OH, conc. {H2SO4}</td><td>Ester (Fischer)</td></tr><tr><td>{NH3}, heat</td><td>Amide</td></tr><tr><td>{P2O5}, heat</td><td>Anhydride</td></tr><tr><td>{LiAlH4}</td><td>{RCH2OH}</td></tr><tr><td>NaOH + CaO, heat (sodium salt)</td><td>RH (decarboxylation)</td></tr><tr><td>{Cl2}, red P</td><td>α-chloro acid (HVZ)</td></tr><tr><td>{NaHCO3}</td><td>{CO2} gas (test)</td></tr></table>
F Esterification :: \ce{RCOOH + R'OH <=>[H+] RCOOR' + H2O}
F Decarboxylation :: \ce{RCOONa + NaOH ->[CaO, \Delta] RH + Na2CO3}
F Lower pKa :: \Rightarrow\text{stronger acid}
T Acid strength: more Cl, closer Cl, and more electronegative halogen all make the acid stronger.
Q P | Which reagent reduces ethanoic acid to ethanol?
= {LiAlH4}
- {NaBH4} || {H2}, Pd–{BaSO4} || {SnCl2}/HCl
c @acr
> –COOH is hard to reduce and needs the strong reagent {LiAlH4}.
> {NaBH4} reduces aldehydes and ketones but not acids.
Q P | The correct increasing order of acid strength is
= {CH3COOH} &lt; {ClCH2COOH} &lt; {Cl2CHCOOH} &lt; {Cl3CCOOH}
- {Cl3CCOOH} &lt; {Cl2CHCOOH} &lt; {ClCH2COOH} &lt; {CH3COOH} || {ClCH2COOH} &lt; {CH3COOH} &lt; {Cl2CHCOOH} &lt; {Cl3CCOOH} || {CH3COOH} &lt; {Cl3CCOOH} &lt; {Cl2CHCOOH} &lt; {ClCH2COOH}
c @acid
> Cl pulls electrons (−I effect) and stabilises the carboxylate ion.
> Each extra Cl makes the acid stronger, so strength rises from 0 to 3 Cl atoms.
Q P | Sodium ethanoate heated with soda lime gives
= methane
- ethane || ethene || ethanal
c Decarboxylation removes –COONa as sodium carbonate, so the alkane has one carbon less than the acid.
> {CH3COONa + NaOH ->[CaO, \Delta] CH4 + Na2CO3}
Q P | Which test distinguishes ethanoic acid from phenol?
= {NaHCO3} test
- Litmus test || Reaction with NaOH || Reaction with sodium
c Carboxylic acids are stronger than carbonic acid; phenol is weaker.
> Ethanoic acid with {NaHCO3} gives brisk effervescence of {CO2}. Phenol does not.
> Both turn blue litmus red, dissolve in NaOH and give {H2} with Na.
""")
# ── more dated PYQs and practice sets ──
AC_ = 'Name the acid from its structure. Learn the common names: formic (1 C), acetic (2 C), propionic (3 C), butyric (4 C), valeric (5 C).'
DC = {'monocarboxylic': {'Acetic acid': 'one –COOH', 'Benzoic acid': 'one –COOH', 'Propionic acid': 'one –COOH', 'Valeric acid': 'one –COOH', 'Lactic acid': 'one –COOH (and one –OH)', 'Salicylic acid': 'one –COOH (and one –OH)', 'Butyric acid': 'one –COOH'}, 'dicarboxylic': {'Oxalic acid': 'two –COOH, {HOOC-COOH}', 'Malonic acid': 'two –COOH, 3 carbons', 'Succinic acid': 'two –COOH, 4 carbons', 'Glutaric acid': 'two –COOH, 5 carbons', 'Adipic acid': 'two –COOH, 6 carbons', 'Phthalic acid': 'two –COOH on a benzene ring'}, 'tricarboxylic': {'Citric acid': 'three –COOH', 'Tricarballylic acid': 'three –COOH'}}
K_ = 'The number of –COOH groups decides the type: 1 = mono, 2 = di, 3 = tri.'
for q, t, cd, ex in [('Which is a dicarboxylic acid?', 'dicarboxylic', '250505E 230512E 220808M', 2), ('Which is NOT a monocarboxylic acid?', 'dicarboxylic', '260419M 240503E', 0), ('Which is NOT a dicarboxylic acid?', 'monocarboxylic', '250425M 250420M 240516M 240503E 230514E', 1), ('Which is a tricarboxylic acid?', 'tricarboxylic', '240502E 230510E', 0)]: C.pick('acids', q, {k: v for k, v in DC.items() if 'NOT' not in q or k != 'tricarboxylic'}, t, K_, codes=cd, extra=ex)
for cd in ('240504E', '230513M'): C.add('acids', cd, 'Which pair contains only monocarboxylic acids?', 'Acetic acid and valeric acid', ['Oxalic acid and acetic acid', 'Succinic acid and adipic acid', 'Benzoic acid and phthalic acid'], K_, None, ['Acetic and valeric acids have one –COOH each.', 'Oxalic, succinic, adipic and phthalic acids have two.'])
NMA = {'{HCOOH}': 'formic acid', '{CH3COOH}': 'acetic acid', '{CH3CH2COOH}': 'propionic acid', '{HOOC-COOH}': 'oxalic acid', '{HOOC-CH2-COOH}': 'malonic acid', '{HOOC-(CH2)2-COOH}': 'succinic acid', '{HOOC-(CH2)4-COOH}': 'adipic acid', '{CH3(CH2)3COOH}': 'valeric acid'}
C.ask('names', 'The common name of @ is', {k: (v, f'Count the carbons and the –COOH groups. > {k} is {v}.') for k, v in NMA.items()}, AC_, codes={'{HCOOH}': '260416M'})
C.add('names', '260415E', 'The IUPAC name of {CH3-CH=CH-CH=CH-COOH} is', 'hexa-2,4-dienoic acid', ['hexa-1,3-dienoic acid', 'hexa-2,4-dienal', 'hex-2-enoic acid'], 'The –COOH carbon is always C1.', None, ['Number from –COOH: 6 carbons.', 'C=C bonds start at C2 and C4.'])
C.add('names', '260418M', 'The second higher homologue of formic acid is', 'propionic acid', ['acetic acid', 'butyric acid', 'valeric acid'], 'Each next member of a homologous series has one more {CH2} group.', None, ['Formic (1 C) → acetic (2 C) is the first higher homologue.', 'Acetic → propionic (3 C) is the second.'])
AR = {'{NaHCO3}': ('Brisk effervescence of {CO2}', '{CH3COOH + NaHCO3 -> CH3COONa + H2O + CO2}'), '{PCl5}': ('{CH3COCl + POCl3 + HCl}', '{CH3COOH + PCl5 -> CH3COCl + POCl3 + HCl} > Acetyl chloride is the acid chloride.'), '{SOCl2}': ('{CH3COCl + SO2 + HCl}', '{CH3COOH + SOCl2 -> CH3COCl + SO2 + HCl} > The by-products are gases.'), '{PCl3}': ('{CH3COCl + H3PO3}', '{3CH3COOH + PCl3 -> 3CH3COCl + H3PO3}'), '{LiAlH4}, then {H3O+}': ('{CH3CH2OH}', '–COOH is reduced to {-CH2OH}.'), '{P2O5}, heat': ('{(CH3CO)2O}', 'Two molecules lose one {H2O} to give an anhydride.'), '{C2H5OH} and conc. {H2SO4}': ('{CH3COOC2H5}', 'Esterification: the acid and the alcohol lose {H2O}.'), '{NH3}, then strong heating': ('{CH3CONH2}', 'The ammonium salt loses {H2O} to give an amide.')}
C.ask('acids', 'Acetic acid reacts with @ to give', AR, '@acr', codes={'{PCl5}': '260514M', '{LiAlH4}, then {H3O+}': '260513E'})
for cd in ('260419E', '250422E', '230514M'): C.add('acids', cd, 'Benzoic acid is changed to benzoyl chloride with {POCl3} and HCl as by-products. The reagent is', '{PCl5}', ['{SOCl2}', '{PCl3}', 'conc. HCl'], '@acr', None, ['{C6H5COOH + PCl5 -> C6H5COCl + POCl3 + HCl}', '{SOCl2} gives {SO2} and HCl; {PCl3} gives {H3PO3}.'])
C.add('acids', '260515E', 'Which reagent is used to test for the –COOH group?', 'Sodium bicarbonate solution', ['Tollens’ reagent', 'Schiff’s reagent', '2,4-DNP'], '@acid', None, ['{RCOOH + NaHCO3 -> RCOONa + H2O + CO2}', 'Brisk effervescence confirms –COOH. The other three test aldehydes or ketones.'])
C.add('acids', '260416E', 'An organic compound gives brisk effervescence with {NaHCO3}. The functional group present is', '–COOH', ['–CHO', '–OH (alcohol)', '–{NH2}'], '@acid', None, ['Only an acid stronger than carbonic acid sets {CO2} free.', 'Carboxylic acids do; alcohols and simple phenols do not.'])
GR = {'{CH3MgBr}': ('{CH3COOH}', '{CO2} adds one carbon to {CH3}.'), '{C2H5MgBr}': ('{CH3CH2COOH}', '{CO2} adds one carbon to {C2H5}.'), '{(CH3)2CHMgCl}': ('{(CH3)2CHCOOH}', '{CO2} adds one carbon: 2-methylpropanoic acid.'), '{C6H5MgBr}': ('{C6H5COOH}', '{CO2} adds one carbon: benzoic acid.'), '{(CH3)3CMgBr}': ('{(CH3)3CCOOH}', '{CO2} adds one carbon: 2,2-dimethylpropanoic acid.')}
C.ask('acids', '@ reacts with dry ice in dry ether and is then hydrolysed with acid. The product is', GR, 'A Grignard reagent adds to {CO2} to give an acid with ONE more carbon.', codes={'{(CH3)2CHMgCl}': '260418E'})
PKA = [('Trichloroacetic acid', 'three –Cl groups pull electrons'), ('Dichloroacetic acid', 'two –Cl groups'), ('Chloroacetic acid', 'one –Cl group'), ('Acetic acid', '–{CH3} pushes electrons')]; FA = [('Fluoroacetic acid', 'F pulls the most'), ('Chloroacetic acid', 'Cl pulls less than F'), ('Bromoacetic acid', 'Br pulls less than Cl'), ('Iodoacetic acid', 'I pulls the least')]; SA = [('Formic acid', 'no alkyl group'), ('Acetic acid', '{CH3} pushes electrons'), ('Propionic acid', '{C2H5} pushes a little more'), ('2,2-Dimethylpropanoic acid', 'three {CH3} groups push the most')]
for cd, S_, hi, q in [('260415E', PKA, 1, 'Which is the strongest acid?'), ('260513E', PKA, 1, 'Which acid has the least p$K_a$ value?'), ('260413E', PKA, 0, 'Which is the weakest acid?'), ('P', FA, 1, 'Which is the strongest acid?'), ('P', FA, 0, 'Which acid has the highest p$K_a$ value?'), ('P', SA, 1, 'Which is the strongest acid?'), ('P', SA, 0, 'Which is the weakest acid?')]:
    a = S_[0][0] if hi else S_[-1][0]
    C.add('acids', cd, q, a, [x for x, _ in S_ if x != a], '@acid', None, ['Electron-pulling groups make an acid stronger. Electron-pushing groups make it weaker. A stronger acid has a smaller p$K_a$.', '; '.join(f'{x}: {y}' for x, y in S_) + '.', 'Order of strength: ' + ' > '.join(x for x, _ in S_) + '.', f'Answer: {a}.'])
C.add('acids', '260513M', 'Which acid is more acidic than benzoic acid?', '4-Nitrobenzoic acid', ['4-Methylbenzoic acid', '4-Methoxybenzoic acid', 'Acetic acid'], '@acid', None, ['–{NO2} pulls electrons and stabilises the anion: stronger acid.', '–{CH3} and –{OCH3} push electrons: weaker. Acetic acid (p$K_a$ 4.76) is weaker than benzoic acid (4.2).'])
C.add('acids', '260420E', 'Carboxylic acids boil higher than alcohols of similar molar mass because', 'they form dimers through two hydrogen bonds', ['they are ionic', 'they have a higher molar mass', 'they have only van der Waals forces'], '@bp', None, ['Two –COOH groups face each other and form two O–H···O bonds.', 'This dimer is harder to separate than singly hydrogen-bonded alcohols.'])
BPS = [('Propan-1-ol', 'alcohol, H-bonds'), ('Acetic acid', 'acid, H-bonded dimers'), ('Propanal', 'aldehyde, dipole forces only'), ('Butane', 'alkane, weak forces only')]
for cd in ('250426M', '240510M', '230513M'): C.add('acids', cd, 'Which compound (all of similar molar mass) has the highest boiling point?', 'Acetic acid', ['Propan-1-ol', 'Propanal', 'Butane'], '@bp', None, ['Acid > alcohol > aldehyde > alkane.', 'Acetic acid molecules form dimers through two hydrogen bonds.'])
C.add('acids', '230509E', 'Which compound (all of similar molar mass) has the lowest boiling point?', 'Butane', ['Propan-1-ol', 'Propanal', 'Acetic acid'], '@bp', None, ['Acid > alcohol > aldehyde > alkane.', 'Butane has only weak van der Waals forces.'])
for cd in ('240510E', '230512E'): C.add('acids', cd, 'The increasing order of boiling points of compounds of similar molar mass is', 'amines < alcohols < carboxylic acids', ['alcohols < amines < carboxylic acids', 'carboxylic acids < alcohols < amines', 'amines < carboxylic acids < alcohols'], '@bp', None, ['N–H···N bonds are weaker than O–H···O bonds.', 'Acids form dimers with two hydrogen bonds.'])
for cd in ('260417M', '250421M'): C.add('acids', cd, 'The decreasing order of boiling points of compounds of similar molar mass is', 'acid > alcohol > ketone > alkane', ['alcohol > acid > ketone > alkane', 'ketone > acid > alcohol > alkane', 'acid > ketone > alcohol > alkane'], '@bp', None, ['Dimers (acid) > H-bonds (alcohol) > dipoles (ketone) > weak forces (alkane).'])
for cd in ('250427E', '240502M'): C.add('acids', cd, 'Hydrolysis of an acyl chloride, RCOCl, with water gives', 'RCOOH and HCl', ['RCHO and HCl', 'ROH and {CO2}', '{RCONH2} and {Cl2}'], '@acr', None, ['{RCOCl + H2O -> RCOOH + HCl}', 'The –Cl is replaced by –OH.'])
C.add('acids', '250426E', '{CH3COOH} is treated with {SOCl2} to give A. A is treated with {NH3} to give B. B is', 'ethanamide', ['ethanamine', 'ethanenitrile', 'ethanoyl chloride'], '@acr', None, ['A = {CH3COCl}', '{CH3COCl + 2NH3 -> CH3CONH2 + NH4Cl}', 'B = ethanamide.'])
for cd in ('250423E', '230514M'): C.add('acids', cd, 'Compound A reacts with acetic anhydride in acid to give aspirin. A is', 'salicylic acid', ['benzoic acid', 'phthalic acid', 'phenol'], 'Acetylation changes –OH into {-OCOCH3}.', None, ['Aspirin is acetylsalicylic acid.', 'The phenolic –OH of salicylic acid (2-hydroxybenzoic acid) is acetylated.'])
for cd in ('250421E', '250420M', '230511E'): C.add('acids', cd, 'Methyl propanoate is heated with NaOH and then acidified with HCl. The products are', 'propanoic acid and methanol', ['ethanoic acid and ethanol', 'propanol and methanoic acid', 'propanal and methanol'], 'An ester breaks at the CO–O bond. Alkaline hydrolysis is called saponification.', None, ['{CH3CH2COOCH3 + NaOH -> CH3CH2COONa + CH3OH}', '{CH3CH2COONa + HCl -> CH3CH2COOH + NaCl}'])
C.add('acids', '260514E', 'The products of saponification of an ester, RCOOR′, with NaOH are', 'RCOONa and R′OH', ['RCOOH and R′Cl', 'RONa and R′COOH', 'RCHO and R′ONa'], 'An ester breaks at the CO–O bond. Alkaline hydrolysis is called saponification.', None, ['{OH-} attacks the C=O carbon and –OR′ leaves as the alcohol.', 'The acid part is left as its sodium salt.'])
ES = {'ethyl acetate': ('acetic acid and ethanol', '{CH3COO-C2H5}'), 'methyl benzoate': ('benzoic acid and methanol', '{C6H5COO-CH3}'), 'phenyl acetate': ('acetic acid and phenol', '{CH3COO-C6H5}'), 'ethyl propanoate': ('propanoic acid and ethanol', '{C2H5COO-C2H5}'), 'propyl methanoate': ('methanoic acid and propan-1-ol', '{HCOO-C3H7}')}
C.ask('acids', 'Acid hydrolysis of @ gives', {k: (a, f'The ester is {b}. > The part with C=O gives the acid. The part joined to O gives the alcohol or phenol. > Products: {a}.') for k, (a, b) in ES.items()}, 'An ester breaks at the CO–O bond.')
C.add('acids', '250420E', 'Which group is reduced quickly by diborane?', '–COOH', ['–{NO2}', '–Cl', '–COOR'], 'Diborane reduces –COOH to {-CH2OH} but leaves esters, nitro groups and halides unchanged.', None, ['{RCOOH ->[(i) B2H6 (ii) H3O+] RCH2OH}'])
C.add('acids', '260419M', 'Which reagent changes a carboxylic acid into a primary alcohol?', '{LiAlH4}, then {H3O+}', ['{NaBH4}', '{H2}, Pd–{BaSO4}', 'Zn–Hg, conc. HCl'], '@acr', None, ['{LiAlH4} is strong enough to reduce –COOH.', '{NaBH4} reduces only aldehydes and ketones.'])
for cd in ('250419E', '240502M'): C.add('acids', cd, 'Cyclohexene is oxidised with hot acidic {KMnO4}. The acid formed is', 'adipic acid', ['succinic acid', 'cyclohexanecarboxylic acid', 'hexanoic acid'], 'Strong oxidation breaks C=C. In a ring both ends stay in the same molecule.', None, ['The C=C breaks and each carbon becomes –COOH.', '6 carbons: {HOOC-(CH2)4-COOH}, adipic acid.'])
C.add('acids', '260515M', 'Acetic anhydride is prepared from acetyl chloride and', 'sodium acetate', ['sodium ethoxide', 'ethanol', 'sodium hydroxide'], '@acr', None, ['{CH3COCl + CH3COONa -> (CH3CO)2O + NaCl}'])
# carbonyl drills
NG = {'HCN': ('a cyanohydrin', '{CN-} adds to C=O carbon.'), '{NaHSO3}': ('a bisulphite adduct (crystals)', 'The salt adds to C=O and crystallises.'), '{NH2OH}': ('an oxime', '{>C=O} changes to {>C=N-OH}.'.replace('{>C=O}', 'C=O').replace('{>C=N-OH}', 'C=N–OH')), '{NH2NH2}': ('a hydrazone', 'C=O changes to C=N–{NH2}.'), '{C6H5NHNH2}': ('a phenylhydrazone', 'C=O changes to C=N–{NHC6H5}.'), '{NH2CONHNH2}': ('a semicarbazone', 'C=O changes to C=N–{NHCONH2}.')}
C.ask('addition', 'Acetaldehyde reacts with @ to give', NG, '@nuc')
RD = {'Zn–Hg and conc. HCl': ('ethylbenzene', 'Clemmensen reduction: C=O becomes {CH2}.'), '{NaBH4}': ('1-phenylethanol', 'C=O becomes CH–OH.'), '{I2} and NaOH': ('iodoform and sodium benzoate', 'It has the {CH3CO-} group: haloform reaction.'), '{CH3MgBr}, then {H3O+}': ('2-phenylpropan-2-ol', 'A ketone gives a tertiary alcohol.'), '{NH2OH}': ('acetophenone oxime', 'C=O becomes C=N–OH.')}
C.ask('reactions', 'Acetophenone reacts with @ to give', RD, 'Look at the reagent first: it tells you what happens to C=O.')
AH = {'yes': {'Acetaldehyde': 'has 3 α-H', 'Acetone': 'has 6 α-H', 'Propanal': 'has 2 α-H', 'Acetophenone': 'has 3 α-H'}, 'no': {'Formaldehyde': 'no α-carbon', 'Benzaldehyde': 'no H on the carbon next to CHO', '2,2-Dimethylpropanal': 'α-carbon has no H'}}
C.pick('reactions', 'Which compound undergoes aldol condensation?', AH, 'yes', '@ald', extra=3); C.pick('reactions', 'Which compound undergoes the Cannizzaro reaction?', AH, 'no', '@can', extra=3)
IOD = {'yes': {'Ethanal': '{CH3-CHO} has {CH3CO-}', 'Propanone': '{CH3-CO-CH3} has {CH3CO-}', 'Ethanol': '{CH3-CH2OH} is oxidised to {CH3CHO}', 'Propan-2-ol': '{CH3-CH(OH)-} is oxidised to {CH3CO-}', 'Butanone': '{CH3-CO-C2H5} has {CH3CO-}', 'Pentan-2-one': 'has {CH3CO-}'}, 'no': {'Methanol': 'no {CH3-C} group with O', 'Pentan-3-one': 'both sides are {C2H5}', 'Propan-1-ol': 'no {CH3-CH(OH)-} group', 'Propanal': '{C2H5CHO} has no {CH3CO-}', 'Benzaldehyde': 'no {CH3CO-}', 'Benzophenone': 'no {CH3CO-}'}}
C.pick('tests', 'Which compound gives the iodoform test?', IOD, 'yes', '@halo', extra=5); C.pick('tests', 'Which compound does NOT give the iodoform test?', IOD, 'no', '@halo', extra=5)
TL = {'yes': {'Acetaldehyde': 'aldehyde', 'Benzaldehyde': 'aldehyde', 'Propanal': 'aldehyde', 'Formaldehyde': 'aldehyde', 'Formic acid': 'has H–C=O, so it also reduces Tollens’ reagent'}, 'no': {'Acetone': 'ketone', 'Acetophenone': 'ketone', 'Butanone': 'ketone', 'Acetic acid': 'acid without H–C=O', 'Cyclohexanone': 'ketone'}}
C.pick('tests', 'Which compound gives a silver mirror with Tollens’ reagent?', TL, 'yes', '@test', extra=4); C.pick('tests', 'Which compound does NOT reduce Tollens’ reagent?', TL, 'no', '@test', extra=3)
RE = {'acyl chloride to an aldehyde with {H2}, Pd–{BaSO4}': ('Rosenmund reduction', '{RCOCl + H2 -> RCHO + HCl}'), 'nitrile to an aldehyde with {SnCl2}/HCl': ('Stephen reaction', '{RCN -> RCH=NH -> RCHO}'), 'toluene to benzaldehyde with {CrO2Cl2}': ('Etard reaction', 'Chromyl chloride forms a complex, water breaks it.'), 'benzene to benzaldehyde with CO, HCl and {AlCl3}': ('Gatterman–Koch reaction', '–CHO enters the ring.'), 'benzene to acetophenone with {CH3COCl} and {AlCl3}': ('Friedel–Crafts acylation', '{CH3CO-} enters the ring.')}
C.ask('preparation', 'The change of @ is called', RE, 'Name reactions are recognised by the reagent.')
# ── end of sets ──
C.bank('Aldehydes, Ketones and Carboxylic Acids', {'Cannizzaro reaction': ('reactions', '@can'), 'Aldol condensation': ('reactions', '@ald'), 'Aldol reaction': ('reactions', '@ald'), 'Tests for carbonyl compounds': ('tests', '@test'), 'Reduction of carbonyl group': ('reactions', '@rco'), 'Reduction of carbonyl compounds': ('reactions', '@rco'), 'Acidity of carboxylic acids': ('acids', '@acid'),
       'Hell–Volhard–Zelinsky reaction': ('acids', '@acr'), 'Classification of carbonyl compounds': ('names', '@cls'), 'Nucleophilic addition': ('addition', '@acet'), 'Preparation of carboxylic acids': ('acids', 'A Grignard reagent adds to {CO2} (dry ice). Hydrolysis then gives an acid with one carbon more.'), 'Carboxylic acids: nomenclature': ('acids', 'Count the –COOH groups: mono, di and tricarboxylic acids.'), 'Carboxylic acids: occurrence': ('acids', 'Many carboxylic acids are named after their natural source: formic (ants), acetic (vinegar), lactic (milk), citric (lemon).')})
C.write()
