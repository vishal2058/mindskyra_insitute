#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 11 – Alcohols, Phenols and Ethers (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch11-alcohols-phenols-and-ethers', 'Alcohols, Phenols and Ethers')
C.dsl(r"""
K cls :: In alcohols –OH is on an $sp^3$ carbon. In phenols –OH is directly on the benzene ring. Count –OH groups: mono, di, trihydric. Aromatic alcohols have –OH on the side chain, not on the ring.
K name :: Carbinol system: {CH3OH} is carbinol. Every other alcohol is named as carbinol with groups replacing its H atoms.
K bp :: Alcohols form hydrogen bonds, so they boil much higher than ethers and alkanes of similar mass. For isomers, more branching means less surface contact and lower boiling point.
K sol :: Lower alcohols dissolve in water by forming hydrogen bonds. A larger hydrocarbon part lowers solubility.
K prep :: Acid hydration of an alkene follows Markovnikov's rule. Hydroboration–oxidation gives the anti-Markovnikov alcohol, with –OH on the carbon that has more H.
K acid :: A stronger acid has a more stable anion. Phenoxide ion is stabilised by resonance, alkoxide is not. Groups that pull electrons (–{NO2}) increase acidity; groups that push electrons (alkyl) decrease it.
K lucas :: Lucas reagent (conc. HCl + anhydrous {ZnCl2}) turns alcohols into alkyl chlorides through a carbocation: 3° at once, 2° in about 5 minutes, 1° only on heating.
K dehyd :: Conc. {H2SO4} removes water. The reaction goes through a carbocation, so ease is 3° &gt; 2° &gt; 1°. The more substituted alkene is major (Saytzeff).
K oxid :: Oxidation: 1° alcohol → aldehyde → acid; 2° alcohol → ketone; 3° alcohol resists. PCC is mild and stops at the aldehyde. {K2Cr2O7} goes on to the acid.
K cu :: Hot copper at 573 K: 1° → aldehyde, 2° → ketone (both lose {H2}); 3° → alkene (loses {H2O}).
K phen :: –OH pushes electrons into the ring, so phenol reacts very fast with electrophiles at ortho and para positions.
K will :: Williamson synthesis: sodium alkoxide or phenoxide + <b>primary</b> alkyl halide (SN2). Tertiary halides give alkenes and aryl halides do not react.
K hi :: HI breaks ethers. Cold HI: one alcohol + one iodide. Excess hot HI: both parts become iodides. With an aryl ether, the –OH always stays on the ring (phenol).

# class | Classification & Nomenclature
N <table><tr><th>Common name</th><th>IUPAC name</th></tr><tr><td>Glycerol</td><td>Propane-1,2,3-triol</td></tr><tr><td>Ethylene glycol</td><td>Ethane-1,2-diol</td></tr><tr><td>Catechol</td><td>Benzene-1,2-diol</td></tr><tr><td>Resorcinol</td><td>Benzene-1,3-diol</td></tr><tr><td>Hydroquinone (quinol)</td><td>Benzene-1,4-diol</td></tr><tr><td>Pyrogallol</td><td>Benzene-1,2,3-triol</td></tr><tr><td>Phloroglucinol</td><td>Benzene-1,3,5-triol</td></tr><tr><td>o-Cresol</td><td>2-Methylphenol</td></tr></table><p><b>Simple ether:</b> both groups same ({C2H5-O-C2H5}). <b>Mixed ether:</b> different ({CH3-O-C2H5}, anisole {C6H5-O-CH3}).</p>
F Alcohols and ethers :: \ce{C_{n}H_{2n+2}O}
F Benzyl alcohol :: \ce{C6H5-CH2OH}\ \text{(1° aromatic alcohol)}
T Ring –OH = phenol. Side chain –OH = aromatic alcohol. Benzyl alcohol is an alcohol, not a phenol.
Q 260513E | tert-Butyl alcohol in the carbinol system is named
= trimethylcarbinol
- dimethylcarbinol || ethylmethylcarbinol || triethylcarbinol
c @name
> tert-Butyl alcohol is {(CH3)3C-OH}.
> The carbon holding –OH has three {CH3} groups in place of the three H atoms of carbinol: trimethylcarbinol.
Q 260513M | Which of the following is NOT a dihydric phenol?
= Pyrogallol
- Catechol || Resorcinol || Hydroquinone
c @cls
> Catechol (1,2), resorcinol (1,3) and hydroquinone (1,4) each have 2 –OH groups.
> Pyrogallol is benzene-1,2,3-triol: 3 –OH groups, trihydric.
Q 260513M 260417M | Which of the following is a trihydric phenol?
= Phloroglucinol
- Resorcinol || Glycerol || Quinol
c @cls
> Phloroglucinol is benzene-1,3,5-triol: three –OH groups on the ring.
> Resorcinol and quinol have two. Glycerol has three –OH groups but no ring, so it is an alcohol.
Q 260420E | In which alcohol is the –OH group present on the side chain of an aromatic ring?
= Benzyl alcohol
- Phenol || o-Cresol || Cyclohexanol
c @cls
> Benzyl alcohol is {C6H5-CH2-OH}: –OH is on the {CH2} of the side chain.
> Phenol and cresol have –OH on the ring itself. Cyclohexanol has no aromatic ring.
Q 260420M | Which of the following is a tertiary benzylic alcohol?
= 2-Phenylpropan-2-ol
- Phenylmethanol || 1-Phenylethanol || 2-Phenylethanol
c Benzylic: the –OH carbon is joined to the ring. Tertiary: that carbon is joined to three carbons.
> 2-Phenylpropan-2-ol is {C6H5-C(CH3)2-OH}: joined to the ring and two {CH3} = 3 carbons, tertiary.
> Phenylmethanol is 1° and 1-phenylethanol is 2°. In 2-phenylethanol –OH is one carbon further away, not benzylic.
Q 260419M | Which of the following is a primary benzylic alcohol?
= Phenylmethanol
- 1-Phenylethanol || 2-Phenylpropan-2-ol || 4-Methylphenol
c Benzylic: the –OH carbon is joined to the ring. Primary: that carbon is joined to only one carbon.
> Phenylmethanol {C6H5-CH2OH}: the {CH2} is joined only to the ring carbon. Primary benzylic.
Q 260419E | The IUPAC name of glycerol is
= propane-1,2,3-triol
- propane-1,2-diol || propan-1-ol || propane-1,3-diol
c In IUPAC names the –OH groups are shown by -ol, -diol, -triol with their positions.
> Glycerol is {CH2OH-CHOH-CH2OH}.
> 3 carbons and 3 –OH groups on C1, C2 and C3: propane-1,2,3-triol.
Q 260419E | Which of the following is NOT a phenol?
= Benzyl alcohol
- Catechol || p-Cresol || Resorcinol
c @cls
> Benzyl alcohol has –OH on the side chain: an aromatic alcohol.
> The others have –OH directly on the ring.
Q 260416M | Which of the following is an aromatic alcohol?
= {C6H5-CH2-CH2-OH}
- {C6H5-OH} || {CH3-C6H4-OH} || {C6H11-OH}
c @cls
> {C6H5CH2CH2OH} (2-phenylethanol) has a ring and –OH on an $sp^3$ side-chain carbon.
> {C6H5OH} and cresol are phenols. {C6H11OH} is cyclohexanol, not aromatic.
Q 260419M | Which hydroxy compound contains only one –OH group?
= Cresol
- Glycerol || Resorcinol || Ethylene glycol
c @cls
> Cresol is methylphenol: one –OH.
> Glycerol 3, resorcinol 2, ethylene glycol 2.
Q 260415M | Which of the following is a dihydric alcohol?
= Ethylene glycol
- Glycerol || Catechol || Propan-2-ol
c @cls
> Ethylene glycol {HOCH2-CH2OH} has 2 –OH groups on $sp^3$ carbons.
> Catechol also has 2, but on a ring: dihydric phenol. Glycerol is trihydric.

# physical | Physical Properties & Acidity
N <ul><li>Boiling point: alcohol &gt; ether ≈ alkane (similar mass), because only alcohols have O–H for hydrogen bonds with each other.</li><li>Isomeric alcohols: 1° &gt; 2° &gt; 3°.</li><li>Gaseous ethers at room temperature: methoxymethane and methoxyethane.</li></ul>
N <h4>Acid strength</h4><p>p-nitrophenol &gt; phenol &gt; p-cresol &gt; water &gt; methanol &gt; 1° &gt; 2° &gt; 3° alcohol</p><p>Alcohols are neutral to litmus. Phenol turns blue litmus red but is weaker than carbonic acid, so it does not give {CO2} with {NaHCO3}.</p>
F Acidity of alcohols :: \text{CH}_3\text{OH}>1^\circ>2^\circ>3^\circ
F Alcohol + sodium :: \ce{2ROH + 2Na -> 2RONa + H2}
M Put acids in groups first: nitrophenol, phenol, alcohol.
M Inside a group: electron-pulling groups raise acidity, electron-pushing groups lower it.
T More –{NO2} groups at ortho/para = stronger acid. Picric acid (three –{NO2}) is the strongest phenol you will meet.
Q 260418E | Which compound has the lowest boiling point among the isomers of {C4H9OH}?
= 2-Methylpropan-2-ol
- Butan-1-ol || Butan-2-ol || 2-Methylpropan-1-ol
c @bp
> All have the same formula and one –OH, so branching decides.
> 2-Methylpropan-2-ol (tert-butyl alcohol) is the most compact, with the weakest van der Waals forces. It boils lowest (356 K; butan-1-ol 391 K).
Q 260418M | Which of the following has the lowest boiling point?
= Methoxymethane
- Ethanol || Propan-1-ol || Methanol
c @bp
> Methanol, ethanol and propan-1-ol form hydrogen bonds between their molecules.
> Methoxymethane {CH3-O-CH3} has no O–H bond, so it cannot. It is a gas (248 K).
Q 260512M | The increasing order of boiling points is
= isopropyl &lt; n-propyl &lt; isobutyl &lt; n-butyl alcohol
- n-propyl &lt; isopropyl &lt; n-butyl &lt; isobutyl alcohol || n-butyl &lt; isobutyl &lt; n-propyl &lt; isopropyl alcohol || isopropyl &lt; isobutyl &lt; n-propyl &lt; n-butyl alcohol
c @bp
> First compare size: {C3} alcohols boil lower than {C4} alcohols.
> Inside each pair the branched one is lower: isopropyl (355 K) &lt; n-propyl (370 K), isobutyl (381 K) &lt; n-butyl (391 K).
Q 260420M | Which of the following has the highest solubility in water?
= Propane-1,2,3-triol
- Butan-1-ol || Phenol || Pentan-1-ol
c @sol
> Glycerol has three –OH groups for only three carbons, so it forms many hydrogen bonds with water and mixes in all proportions.
> Butan-1-ol, pentan-1-ol and phenol have one –OH and a larger water-hating part.
Q 260515E 260418E | Which ether is a gas at room temperature?
= Methoxymethane
- Ethoxyethane || Anisole || 1-Methoxypropane
c @bp
> Ethers have only weak forces between molecules, so the smallest ether is a gas.
> {CH3-O-CH3} boils at 248 K. Ethoxyethane boils at 308 K and is a volatile liquid.
Q 260514M | Phenol is acidic because
= the phenoxide ion is stabilised by resonance
- the –OH group pushes electrons to the ring || phenol forms hydrogen bonds || the benzene ring is electron-rich
c @acid
> {C6H5OH <=> C6H5O- + H+}
> The negative charge of the phenoxide ion spreads over O and the ortho and para carbons. This makes the ion stable, so {H+} leaves more easily.
Q 260513E | The correct decreasing order of acidic strength of {CH3OH}, {(CH3)3C-OH}, {C6H5OH} and p-{NO2-C6H4-OH} is
= p-{NO2C6H4OH} &gt; {C6H5OH} &gt; {CH3OH} &gt; {(CH3)3COH}
- {C6H5OH} &gt; p-{NO2C6H4OH} &gt; {CH3OH} &gt; {(CH3)3COH} || {(CH3)3COH} &gt; {CH3OH} &gt; {C6H5OH} &gt; p-{NO2C6H4OH} || p-{NO2C6H4OH} &gt; {CH3OH} &gt; {C6H5OH} &gt; {(CH3)3COH}
c @acid
> Phenols are stronger than alcohols because phenoxide is stabilised by resonance.
> –{NO2} pulls electrons and spreads the charge further, so p-nitrophenol &gt; phenol.
> Three {CH3} groups push electrons to O, so tert-butyl alcohol is weaker than methanol.
Q 260418E | The decreasing order of acid strength of ethanol, 2-methylpropan-2-ol, phenol and p-nitrophenol is
= p-nitrophenol &gt; phenol &gt; ethanol &gt; 2-methylpropan-2-ol
- phenol &gt; p-nitrophenol &gt; ethanol &gt; 2-methylpropan-2-ol || 2-methylpropan-2-ol &gt; ethanol &gt; phenol &gt; p-nitrophenol || p-nitrophenol &gt; phenol &gt; 2-methylpropan-2-ol &gt; ethanol
c @acid
> Phenols first: p-nitrophenol &gt; phenol (effect of –{NO2}).
> Then alcohols: 1° (ethanol) &gt; 3° (2-methylpropan-2-ol).
Q 260416M | The nature of alcohols in aqueous medium is
= neutral
- acidic || basic || amphoteric with strong acidity
c Alcohols are even weaker acids than water, so they do not give extra {H3O+} in water.
> $\text{p}K_a$ of ethanol is about 15.9 and of water 15.7.
> So the {H+} concentration of water does not change and litmus shows no colour change.
Q 260413E | How many moles of {H2} are released when 6 moles of ethanol react completely with sodium?
= 3
- 6 || 12 || 1.5
c Sodium replaces the H of the –OH group. Each –OH gives one H atom, that is half a molecule of {H2}.
f {2C2H5OH + 2Na -> 2C2H5ONa + H2}
> 2 moles of ethanol give 1 mole of {H2}.
> 6 moles give $\dfrac62=3$ moles.

# alcohols | Preparation & Reactions of Alcohols
N <h4>Preparation</h4><ul><li>Alkene + {H2O}/{H2SO4}: Markovnikov alcohol.</li><li>Alkene + {B2H6}, then {H2O2}/{OH-}: anti-Markovnikov alcohol.</li><li>Grignard: HCHO → 1°, other aldehydes → 2°, ketones → 3°.</li></ul>
N <h4>Reactions</h4><table><tr><th>Reagent</th><th>1°</th><th>2°</th><th>3°</th></tr><tr><td>Lucas reagent (cold)</td><td>No cloudiness</td><td>Cloudy in 5 min</td><td>Cloudy at once</td></tr><tr><td>Cu, 573 K</td><td>Aldehyde</td><td>Ketone</td><td>Alkene</td></tr><tr><td>PCC</td><td>Aldehyde</td><td>Ketone</td><td>–</td></tr><tr><td>{K2Cr2O7/H+}</td><td>Carboxylic acid</td><td>Ketone</td><td>–</td></tr></table><p>Ethanol + conc. {H2SO4}: at 413 K gives ethoxyethane, at 443 K gives ethene.</p>
F Hydroboration :: \ce{R-CH=CH2 ->[1. B2H6][2. H2O2/OH-] R-CH2-CH2OH}
F Oxidation of 1° alcohol :: \ce{RCH2OH ->[O] RCHO ->[O] RCOOH}
F Dehydration of 3° alcohol :: 20\%\ \ce{H2SO4},\ 363\ \text{K}
M Mark the –OH carbon as 1°, 2° or 3°.
M Match the reagent with the table.
M For dehydration take H from the neighbouring carbon with fewer H.
T PCC = “Primary Carbinol to Carbonyl”: it stops at the aldehyde.
Q 260520M | The vapour of a primary alcohol is passed over heated copper at 573 K. The product is
= an aldehyde
- a ketone || an alkene || a carboxylic acid
c @cu
> {R-CH2-OH ->[Cu, 573 K] R-CHO + H2}
> Hydrogen is removed (dehydrogenation), so the product is an aldehyde.
Q 260519E | {CH3-CH=CH2 ->[1. B2H6][2. H2O2/OH-] A ->[PCl5] B}. The compound B is
= 1-chloropropane
- 2-chloropropane || propan-1-ol || 1,2-dichloropropane
c @prep
> Hydroboration–oxidation is anti-Markovnikov: A is propan-1-ol, {CH3CH2CH2OH}.
> {PCl5} replaces –OH by –Cl: {CH3CH2CH2Cl + POCl3 + HCl}.
> B is 1-chloropropane.
Q 260418M | Hydroboration–oxidation of propene gives
= propan-1-ol
- propan-2-ol || propanone || propane-1,2-diol
c @prep
> Boron joins the terminal carbon ({CH2}), and {H2O2/OH-} replaces it by –OH.
> So –OH is on C1: propan-1-ol. (Acid hydration would give propan-2-ol.)
Q 260515E | A compound gives {H2} with sodium and forms an aldehyde {C2H4O} on oxidation with PCC. The compound is
= ethanol
- ethanal || methoxymethane || propan-2-ol
c @oxid
> {H2} with Na shows an –OH group.
> PCC changes a 1° alcohol to an aldehyde with the same number of carbons: {C2H5OH -> CH3CHO}.
> So it is ethanol.
Q 260513E | The final product when a primary alcohol is oxidised by acidified {K2Cr2O7} is
= a carboxylic acid
- an aldehyde || a ketone || an alkene
c @oxid
> Strong oxidising agent: {RCH2OH -> RCHO -> RCOOH}.
> The aldehyde is oxidised further, so the final product is the acid.
Q 260416E | Which reagent oxidises {R-CH2OH} only to {R-CHO}?
= PCC
- Acidified {KMnO4} || Acidified {K2Cr2O7} || Conc. {HNO3}
c @oxid
> The other three are strong and go on to {RCOOH}.
> Pyridinium chlorochromate (PCC) is a mild oxidising agent used without water, so it stops at the aldehyde.
Q 260415E | Which compound gives propanone on oxidation?
= Propan-2-ol
- Propan-1-ol || 2-Methylpropan-2-ol || Propanal
c @oxid
> A ketone comes from a secondary alcohol with the same number of carbons.
> {CH3-CH(OH)-CH3 ->[O] CH3-CO-CH3}
Q 260417E | Which alcohol reacts fastest with Lucas reagent?
= 2-Methylpropan-2-ol
- Butan-1-ol || Butan-2-ol || 2-Methylpropan-1-ol
c @lucas
> 2-Methylpropan-2-ol is tertiary: it gives the most stable carbocation.
> So cloudiness ({(CH3)3CCl}) appears immediately.
Q 260515E | Which compound gives 2-methylbut-2-ene most readily on heating with conc. {H2SO4}?
= 2-Methylbutan-2-ol
- 3-Methylbutan-2-ol || 2-Methylbutan-1-ol || 3-Methylbutan-1-ol
c @dehyd
> 2-Methylbutan-2-ol, {(CH3)2C(OH)-CH2-CH3}, is tertiary, so it dehydrates most easily.
> H is lost from the {CH2} (Saytzeff): {(CH3)2C=CH-CH3}, 2-methylbut-2-ene.
Q 260420M | 2-Methylpropan-2-ol is heated with 20% {H2SO4} at 363 K to give A. A on treatment with conc. {H2SO4} followed by water and heat gives B. B is
= 2-methylpropan-2-ol
- 2-methylpropan-1-ol || 2-methylpropene || butan-2-ol
c @prep
> Step 1, dehydration: A = 2-methylpropene, {(CH3)2C=CH2}.
> Step 2, acid hydration follows Markovnikov's rule: {H+} adds to {CH2}, –OH goes to the tertiary carbon.
> B = {(CH3)3C-OH}, the starting alcohol.
Q 260515M | Methanol reacts with a Grignard reagent R–MgX to give
= an alkane
- an ether || an aldehyde || a tertiary alcohol
c A Grignard reagent is destroyed by any compound that has an acidic hydrogen.
> {R-MgX + CH3O-H -> R-H + Mg(OCH3)X}
> The product R–H is an alkane.

# phenols | Reactions of Phenols
N <table><tr><th>Reagent</th><th>Product</th></tr><tr><td>Zn dust, heat</td><td>Benzene</td></tr><tr><td>{Br2} water</td><td>2,4,6-Tribromophenol (white ppt)</td></tr><tr><td>{Br2} in {CS2}</td><td>p-Bromophenol (major) + o-</td></tr><tr><td>Dil. {HNO3}</td><td>o- and p-Nitrophenol</td></tr><tr><td>Conc. {HNO3} + {H2SO4}</td><td>Picric acid (2,4,6-trinitrophenol)</td></tr><tr><td>{CHCl3} + NaOH</td><td>Salicylaldehyde (Reimer–Tiemann)</td></tr><tr><td>{CO2} + NaOH, pressure</td><td>Salicylic acid (Kolbe)</td></tr><tr><td>{Na2Cr2O7}/{H2SO4}</td><td>p-Benzoquinone</td></tr><tr><td>Neutral {FeCl3}</td><td>Violet, purple or green colour (test)</td></tr></table>
F Zinc dust :: \ce{C6H5OH + Zn ->[\Delta] C6H6 + ZnO}
F Kolbe :: \ce{C6H5ONa ->[CO2][H3O+]}\ \text{salicylic acid}
F Reimer–Tiemann :: \ce{C6H5OH ->[CHCl3/NaOH][H3O+]}\ \text{salicylaldehyde}
T Water as solvent → three Br. {CS2} as solvent → one Br. Reimer uses {CHCl3} and gives –CHO; Kolbe uses {CO2} and gives –COOH.
Q 260515M | Phenol is heated with zinc dust. The product is
= benzene
- cyclohexane || cyclohexanol || p-benzoquinone
c Zinc dust is a reducing agent that removes the oxygen of phenol.
> {C6H5OH + Zn -> C6H6 + ZnO}
Q 260515M | Which reagent is used to prepare p-benzoquinone from phenol?
= {Na2Cr2O7} + {H2SO4}
- Zn dust || {CHCl3} + NaOH || {Br2} in {CS2}
c Oxidation of phenol with chromic acid removes the H of –OH and puts a second oxygen at the para position.
> {C6H5OH ->[Na2Cr2O7/H2SO4]} p-benzoquinone
> Zn dust reduces phenol; {CHCl3}/NaOH gives salicylaldehyde.
Q 260514M | Which substance gives a deep purple, violet or green colour with phenol?
= Neutral ferric chloride
- Bromine water || Sodium bicarbonate || Lucas reagent
c Phenols form coloured complexes with {Fe^3+} ions. This is a test for phenols.
> {6C6H5OH + FeCl3 -> H3[Fe(OC6H5)6] + 3HCl}
> Bromine water gives a <b>white</b> precipitate and {NaHCO3} gives no reaction.
Q 260512E | Phenol on reaction with conc. {HNO3} and conc. {H2SO4} gives
= 2,4,6-trinitrophenol
- o-nitrophenol only || m-nitrophenol || p-nitrophenol only
c @phen
> The mixture gives {NO2+}, a strong electrophile.
> –OH activates both ortho positions and the para position, so three –{NO2} groups enter: picric acid.
Q 260415M | Phenol reacts with bromine water to give
= 2,4,6-tribromophenol
- p-bromophenol || o-bromophenol || 3,5-dibromophenol
c @phen
> In water phenol forms some phenoxide ion, which is even more reactive.
> Br enters both ortho positions and the para position: a white precipitate of 2,4,6-tribromophenol.
Q 260415E | The reaction of phenol with chloroform in aqueous NaOH is called
= Reimer–Tiemann reaction
- Kolbe reaction || Williamson synthesis || Friedel–Crafts reaction
c Reimer–Tiemann puts a –CHO group at the ortho position of phenol.
> {CHCl3 + NaOH} forms {CCl2} (dichlorocarbene), which attacks the ortho position.
> After acidification salicylaldehyde is obtained.

# ethers | Ethers: Preparation & Reactions
N <ul><li><b>Williamson:</b> {R-ONa + R'-X -> R-O-R' + NaX} (R′X should be methyl or 1°).</li><li>Cold HI: smaller alkyl group forms the iodide (SN2). If one group is tertiary, the <b>tertiary</b> group forms the iodide (SN1).</li><li>Anisole: –{OCH3} is ortho–para directing. Bromine in acetic acid gives p-bromoanisole (major).</li></ul>
F Williamson :: \ce{R-ONa + R'-X -> R-O-R' + NaX}
F Hot excess HI :: \ce{R-O-R' + 2HI -> RI + R'I + H2O}
F Aryl alkyl ether :: \ce{C6H5-O-R + HI -> C6H5OH + RI}
M For HI questions check: is one side a ring? Then phenol + alkyl iodide.
M Is one side tertiary? Then tertiary iodide + the other alcohol.
M Otherwise the smaller group takes I when HI is cold.
T To make a tertiary ether, keep the tertiary part in the <b>alkoxide</b>, never in the halide.
Q 260519E | Which reaction is used to prepare diethyl ether from ethyl chloride?
= Williamson synthesis
- Wurtz reaction || Kolbe reaction || Finkelstein reaction
c @will
> {C2H5ONa + C2H5Cl -> C2H5-O-C2H5 + NaCl}
> Alkoxide + alkyl halide = Williamson synthesis.
Q 260519M | Bromination of anisole in acetic acid gives mainly
= p-bromoanisole
- m-bromoanisole || o-bromoanisole || 2,4,6-tribromoanisole
c –{OCH3} pushes electrons into the ring by resonance, so it is ortho–para directing.
> Ortho and para products form.
> The bulky –{OCH3} hinders the ortho position, so the para product is about 90%.
Q 260515E | Ethanol gives ethoxyethane with conc. {H2SO4} at
= 413 K
- 443 K || 573 K || 298 K
c The temperature decides the product of ethanol and conc. {H2SO4}.
> 413 K: two ethanol molecules lose one water: {2C2H5OH -> C2H5OC2H5 + H2O}.
> 443 K: one ethanol molecule loses water to form ethene.
Q 260515M 260417E | Which compound CANNOT be prepared by Williamson synthesis?
= Diphenyl ether
- Methoxyethane || Anisole || Ethoxyethane
c @will
> To make {C6H5-O-C6H5} we would need sodium phenoxide and chlorobenzene.
> Chlorobenzene does not undergo nucleophilic substitution easily, because its C–Cl bond has partial double-bond character. So the method fails.
Q 260415E | Which compound can be obtained by Williamson synthesis?
= Methoxyethane
- Diphenyl ether || Di-tert-butyl ether || Ethanol
c @will
> {CH3ONa + C2H5Br -> CH3-O-C2H5 + NaBr}: a primary halide is used, so it works well.
> Diphenyl ether needs an unreactive aryl halide. Di-tert-butyl ether needs a tertiary halide, which would give an alkene.
Q 260416E | {CH3ONa + CH3CH2Br ->} gives
= methoxyethane
- ethoxyethane || ethene || methoxymethane
c @will
> {CH3O-} attacks the {CH2} carbon and {Br-} leaves.
> Product: {CH3-O-CH2CH3}, methoxyethane.
Q 260514E | {C3H7-O-C3H7} reacts with excess hot HI. The products are
= propyl iodide and water
- propyl iodide and propanol || propene and water || propanol and water
c @hi
> First: {C3H7OC3H7 + HI -> C3H7I + C3H7OH}
> Excess hot HI also converts the alcohol: {C3H7OH + HI -> C3H7I + H2O}
> Final products: {C3H7I} and {H2O}.
Q 260512E | An aryl alkyl ether reacts with cold HI to give
= phenol and alkyl iodide
- aryl iodide and alcohol || aryl iodide and alkyl iodide || phenol and alcohol
c @hi
> The aryl C–O bond has partial double-bond character, so it does not break.
> The alkyl–O bond breaks: {C6H5-O-R + HI -> C6H5OH + RI}.
Q 260512E | tert-Butyl methyl ether reacts with HI (one mole) to give
= tert-butyl iodide and methanol
- methyl iodide and tert-butyl alcohol || tert-butyl iodide and methyl iodide || methanol and 2-methylpropene
c @hi
> After {H+} adds to O, the bond to the tertiary carbon breaks, because {(CH3)3C+} is very stable (SN1).
> {I-} joins this carbocation: {(CH3)3C-I}. The other part leaves as {CH3OH}.
Q 260514E | Which statement about aromatic ethers such as anisole is correct?
= The –{OCH3} group is ortho–para directing
- The –{OCH3} group is meta directing || Anisole gives iodobenzene with HI || The –{OCH3} group deactivates the ring
c A lone pair of oxygen moves into the ring and increases electron density at ortho and para positions.
> So electrophiles enter at ortho and para, and the ring is activated.
> With HI it gives phenol and {CH3I}, not iodobenzene.
Q 260514M | Which statement about ethers is NOT true?
= Ethers have higher boiling points than isomeric alcohols
- Ethers are polar molecules || Lower ethers are slightly soluble in water || Ethers are used as solvents for Grignard reagents
c @bp
> Alcohols have O–H bonds and form hydrogen bonds with each other; ethers cannot.
> So ethers boil much <b>lower</b> (ethanol 351 K, methoxymethane 248 K). The first statement is not true.
""")
# ── more dated PYQs and practice sets ──
AC = {'primary': {'Butan-1-ol': '–OH carbon joined to 1 carbon: 1°', '2-Methylpropan-1-ol': '–OH carbon joined to 1 carbon: 1°', 'Ethanol': '–OH carbon joined to 1 carbon: 1°'}, 'secondary': {'Butan-2-ol': '–OH carbon joined to 2 carbons: 2°', 'Cyclohexanol': '–OH carbon joined to 2 carbons: 2°', 'Pentan-3-ol': '–OH carbon joined to 2 carbons: 2°'}, 'tertiary': {'2-Methylpropan-2-ol': '–OH carbon joined to 3 carbons: 3°', '2-Methylbutan-2-ol': '–OH carbon joined to 3 carbons: 3°', '1-Methylcyclohexanol': '–OH carbon joined to 3 carbons: 3°'}}
for t, cd in [('primary', '220806E'), ('secondary', '220807E'), ('tertiary', '')]: C.pick('class', f'Which of the following is a {t} alcohol?', AC, t, '@cls', codes=cd, extra=3)
AL = {'primary allylic': {'{CH3-CH=CH-CH2OH}': '–OH carbon is next to C=C and joined to 1 carbon: 1° allylic', '{CH2=CH-CH2OH}': '–OH carbon is next to C=C and joined to 1 carbon: 1° allylic'}, 'secondary allylic': {'{CH2=CH-CH(OH)-CH3}': '–OH carbon is next to C=C and joined to 2 carbons: 2° allylic', '{CH3-CH=CH-CH(OH)-CH3}': '–OH carbon is next to C=C and joined to 2 carbons: 2° allylic'}, 'tertiary allylic': {'{CH2=CH-C(OH)(CH3)2}': '–OH carbon is next to C=C and joined to 3 carbons: 3° allylic'}, 'vinylic': {'{CH2=CH-OH}': '–OH is on the C=C carbon: vinylic'}, 'ordinary': {'{CH3-CH2-CH2OH}': 'no C=C: ordinary 1° alcohol', '{CH2=CH-CH2-CH2OH}': '–OH carbon is one step away from the allylic position'}}
for t, cd in [('primary allylic', '240502M 230511M'), ('secondary allylic', '240504M 230514E'), ('tertiary allylic', '230510E'), ('vinylic', '230513E')]: C.pick('class', f'Which of the following is a {t} alcohol?', AL, t, 'Allylic: –OH on the $sp^3$ carbon next to C=C. Vinylic: –OH on the C=C carbon. The class (1°, 2°, 3°) is the number of carbons joined to the –OH carbon.', codes=cd, extra=0)
for cd in ('240504E', '230512E', '210924M'): C.add('class', cd, 'Crotonyl alcohol, {CH3-CH=CH-CH2OH}, is an example of', 'a primary allylic alcohol', ['a secondary allylic alcohol', 'a vinylic alcohol', 'a benzylic alcohol'], 'Allylic: –OH on the $sp^3$ carbon next to C=C.', None, ['The –OH carbon ({CH2}) is next to C=C: allylic.', 'It is joined to only one carbon: primary.'])
BZ = {'secondary benzylic': {'1-Phenylethanol': '–OH carbon joined to the ring and one {CH3}: 2° benzylic', '1-Phenylpropan-1-ol': '–OH carbon joined to the ring and one {C2H5}: 2° benzylic'}, 'tertiary benzylic': {'2-Phenylpropan-2-ol': '–OH carbon joined to the ring and two {CH3}: 3° benzylic'}, 'x': {'Phenylmethanol': '1° benzylic', '2-Phenylethanol': '–OH is not on the carbon next to the ring', 'Phenol': '–OH is on the ring itself'}}
C.pick('class', 'Which is a secondary benzylic alcohol?', BZ, 'secondary benzylic', 'Benzylic: the –OH carbon is joined directly to the ring.', codes='240503M 230509M'); C.pick('class', 'Which is a tertiary benzylic alcohol?', BZ, 'tertiary benzylic', 'Benzylic: the –OH carbon is joined directly to the ring.', codes='230513M')
IU = {'catechol': ('benzene-1,2-diol', 'Two –OH groups in the ortho position.'), 'resorcinol': ('benzene-1,3-diol', 'Two –OH groups in the meta position.'), 'hydroquinone': ('benzene-1,4-diol', 'Two –OH groups in the para position.'), 'pyrogallol': ('benzene-1,2,3-triol', 'Three –OH groups side by side.'), 'phloroglucinol': ('benzene-1,3,5-triol', 'Three –OH groups at alternate positions.'), 'ethylene glycol': ('ethane-1,2-diol', 'Two –OH groups on two carbons.'), 'glycerol': ('propane-1,2,3-triol', 'Three –OH groups on three carbons.'), 'o-cresol': ('2-methylphenol', '{CH3} next to –OH on the ring.'), 'isopropyl alcohol': ('propan-2-ol', '–OH on the middle carbon.')}
C.ask('class', 'The IUPAC name of @ is', IU, 'Common names of hydroxy compounds must be linked with their structures.')
C.add('class', '230511E', 'The common name of benzene-1,3-diol is', 'resorcinol', ['catechol', 'hydroquinone', 'pyrogallol'], 'Common names of hydroxy compounds must be linked with their structures.', None, ['1,2 = catechol, 1,3 = resorcinol, 1,4 = hydroquinone.'])
for cd in ('240502E', '230514M'): C.add('class', cd, 'Which pair contains only dihydric phenols?', 'Catechol and resorcinol', ['Pyrogallol and catechol', 'o-Cresol and quinol', 'Phloroglucinol and resorcinol'], '@cls', None, ['Dihydric phenols: catechol, resorcinol, hydroquinone.', 'Pyrogallol and phloroglucinol are trihydric, cresol is monohydric.'])
CB = {'ethanol': ('methylcarbinol', 'One {CH3} group on the {CH2OH} carbon.'), 'propan-2-ol': ('dimethylcarbinol', 'Two {CH3} groups on the –OH carbon.'), '2-methylpropan-2-ol': ('trimethylcarbinol', 'Three {CH3} groups on the –OH carbon.'), 'butan-2-ol': ('ethylmethylcarbinol', 'One {C2H5} and one {CH3} on the –OH carbon.'), 'pentan-3-ol': ('diethylcarbinol', 'Two {C2H5} groups on the –OH carbon.')}
C.ask('class', 'In the carbinol system, @ is named', CB, '@name', codes={'2-methylpropan-2-ol': '240502M', 'propan-2-ol': '230514M'})
ET = {'simple (symmetrical)': {'{CH3-O-CH3}': 'both groups are {CH3}', '{C2H5-O-C2H5}': 'both groups are {C2H5}', '{C6H5-O-C6H5}': 'both groups are {C6H5}'}, 'mixed (unsymmetrical)': {'{CH3-O-C2H5}': '{CH3} and {C2H5} differ', '{C6H5-O-CH3}': '{C6H5} and {CH3} differ', '{CH3-O-C3H7}': '{CH3} and {C3H7} differ', '{C2H5-O-C6H5}': '{C2H5} and {C6H5} differ'}}
C.pick('class', 'Identify the simple (symmetrical) ether.', ET, 'simple (symmetrical)', 'Simple ether: both groups on O are the same. Mixed ether: they are different.', codes='220806E', extra=2)
IE = {'ether': {'{CH3-O-C2H5}': 'has C–O–C: ether', '{C6H5-O-CH3}': 'has C–O–C: ether', '{C2H5-O-C2H5}': 'has C–O–C: ether'}, 'x': {'{C2H5-OH}': 'has –OH: alcohol', '{CH3-CO-CH3}': 'has C–CO–C: ketone', '{CH3-COOH}': 'has –COOH: acid', '{C6H5-OH}': 'has –OH on the ring: phenol'}}
C.pick('class', 'Which of the following is an ether?', IE, 'ether', 'An ether has the group C–O–C.', codes='220811E 220810E')
OXD = {'butan-1-ol': ('butanoic acid', '1° alcohol: goes through butanal to the acid, same 4 carbons.'), 'propan-2-ol': ('propanone', '2° alcohol gives a ketone.'), 'butan-2-ol': ('butanone', '2° alcohol gives a ketone, 4 carbons.'), 'ethanol': ('ethanoic acid', '1° alcohol: goes through ethanal to the acid.'), 'cyclohexanol': ('cyclohexanone', '2° alcohol gives a ketone.'), 'phenylmethanol': ('benzoic acid', '1° alcohol: goes through benzaldehyde to the acid.')}
C.ask('alcohols', 'The final product when @ is oxidised with acidified {K2Cr2O7} is', OXD, '@oxid')
PC = {'propan-1-ol': ('propanal', 'PCC stops at the aldehyde.'), 'ethanol': ('ethanal', 'PCC stops at the aldehyde.'), 'propan-2-ol': ('propanone', '2° alcohol gives a ketone.'), 'phenylmethanol': ('benzaldehyde', 'PCC stops at the aldehyde.'), 'butan-1-ol': ('butanal', 'PCC stops at the aldehyde.')}
C.ask('alcohols', 'The product when @ is oxidised with PCC is', PC, '@oxid')
CU = {'ethanol': ('ethanal', '1°: loses {H2} to give an aldehyde.'), 'propan-2-ol': ('propanone', '2°: loses {H2} to give a ketone.'), '2-methylpropan-2-ol': ('2-methylpropene', '3°: loses {H2O} to give an alkene.'), 'butan-1-ol': ('butanal', '1°: loses {H2} to give an aldehyde.')}
C.ask('alcohols', 'Vapours of @ are passed over copper at 573 K. The product is', CU, '@cu', codes={'2-methylpropan-2-ol': '230509E'})
HB = {'propene': ('propan-1-ol', 'propan-2-ol'), 'but-1-ene': ('butan-1-ol', 'butan-2-ol'), '2-methylpropene': ('2-methylpropan-1-ol', '2-methylpropan-2-ol'), 'pent-1-ene': ('pentan-1-ol', 'pentan-2-ol')}
C.ask('alcohols', 'Hydroboration–oxidation of @ gives', {k: (a, f'–OH goes to the carbon with more H (anti-Markovnikov). > The product is {a}.') for k, (a, b) in HB.items() if k != 'propene'} | {'propene (first step {B2H6})': ('propan-1-ol', '–OH goes to the terminal carbon. > The product is propan-1-ol.')}, '@prep'); C.ask('alcohols', 'Acid-catalysed hydration of @ gives', {k: (b, f'–OH goes to the carbon with fewer H (Markovnikov). > The product is {b}.') for k, (a, b) in HB.items()}, '@prep')
GA = {'methanal': ('ethanol', 'HCHO gives a 1° alcohol: {CH3-CH2OH}.'), 'ethanal': ('propan-2-ol', 'An aldehyde gives a 2° alcohol: {CH3-CH(OH)-CH3}.'), 'propanone': ('2-methylpropan-2-ol', 'A ketone gives a 3° alcohol: {(CH3)3C-OH}.'), 'butanone': ('2-methylbutan-2-ol', 'A ketone gives a 3° alcohol.'), 'propanal': ('butan-2-ol', 'An aldehyde gives a 2° alcohol: {CH3CH2-CH(OH)-CH3}.')}
C.ask('alcohols', '@ reacts with {CH3MgBr} followed by hydrolysis to give', {k[0].upper() + k[1:]: v for k, v in GA.items()}, 'Grignard reagent + HCHO → 1°, other aldehydes → 2°, ketones → 3° alcohol.')
LU = [('Butan-1-ol', '1°'), ('2-Methylpropan-1-ol', '1° branched'), ('Butan-2-ol', '2°'), ('2-Methylpropan-2-ol', '3°')]
C.add('alcohols', '230510M', 'Which alcohol reacts fastest with HBr?', '2-Methylpropan-2-ol', ['Butan-1-ol', 'Butan-2-ol', '2-Methylpropan-1-ol'], '@lucas', None, ['Reaction goes through a carbocation: 3° > 2° > 1°.', '2-Methylpropan-2-ol is tertiary, so it is the fastest.'])
C.add('alcohols', '230509E', 'Which reaction breaks the C–O bond of an alcohol?', 'Reaction with HCl and {ZnCl2}', ['Reaction with sodium', 'Reaction with acetic anhydride', 'Reaction with a Grignard reagent'], 'Alcohols react either by breaking O–H (as an acid or nucleophile) or by breaking C–O (when –OH is replaced).', None, ['{ROH + HCl -> RCl + H2O}: –OH leaves, so C–O breaks.', 'In the other three only the H of –OH is replaced.'])
C.add('alcohols', '220807M', 'Lucas reagent is a mixture of', 'conc. HCl and anhydrous {ZnCl2}', ['dil. HCl and {FeCl3}', 'conc. {H2SO4} and {ZnCl2}', 'conc. HCl and Zn–Hg'], '@lucas', None, ['{ZnCl2} is a Lewis acid that helps the C–O bond break.', 'Zn–Hg with HCl is the Clemmensen reagent.'])
C.add('alcohols', '220811M', 'Which compound is used as an antifreeze in car radiators?', 'Ethane-1,2-diol', ['Methanol', 'Phenol', 'Propan-2-ol'], 'A solute lowers the freezing point of water. A good antifreeze has a high boiling point and mixes with water.', None, ['Ethylene glycol (ethane-1,2-diol) mixes with water in all proportions and boils at 470 K.'])
C.add('alcohols', '240504E', 'Ethanol ->({SOCl2}) X ->(Mg, dry ether) Y ->({NH3}) Z. Z is'.replace('->', '→'), 'ethane', ['ethanamine', 'ethene', 'chloroethane'], 'Follow the functional group step by step. A Grignard reagent takes H from any compound with acidic hydrogen.', None, ['X = {C2H5Cl}, Y = {C2H5MgCl}', '{C2H5MgCl + NH3 -> C2H6 + Mg(NH2)Cl}', 'Z = ethane.'])
PR = {'zinc dust, heat': ('benzene', 'Zinc removes oxygen: {C6H5OH + Zn -> C6H6 + ZnO}'), 'bromine water': ('2,4,6-tribromophenol', 'All ortho and para positions are attacked: white precipitate.'), 'bromine in {CS2}': ('p-bromophenol', 'In a non-polar solvent only one Br enters; para is major.'), 'conc. {HNO3} + conc. {H2SO4}': ('2,4,6-trinitrophenol', 'Three –{NO2} groups enter: picric acid.'), '{CHCl3} + aq. NaOH, then acid': ('salicylaldehyde', 'Reimer–Tiemann reaction puts –CHO at ortho.'), 'NaOH, then {CO2} under pressure, then acid': ('salicylic acid', 'Kolbe reaction puts –COOH at ortho.'), '{Na2Cr2O7} + {H2SO4}': ('p-benzoquinone', 'Oxidation of phenol.'), '{H2}, Ni at 433 K': ('cyclohexanol', 'The ring takes 3 {H2}.')}
C.ask('phenols', 'Phenol is treated with @. The product is', PR, '@phen', codes={'zinc dust, heat': '240503E 230509M 220806M', 'conc. {HNO3} + conc. {H2SO4}': '230509M 210924M', 'NaOH, then {CO2} under pressure, then acid': '220806E', '{H2}, Ni at 433 K': '210924M', '{CHCl3} + aq. NaOH, then acid': '220805E'})
C.add('phenols', '230511M', 'Phenol reacts with dilute {HNO3} at low temperature to give', 'a mixture of o- and p-nitrophenol', ['only m-nitrophenol', 'picric acid', 'nitrobenzene'], '@phen', None, ['Dilute acid puts in only one –{NO2} group.', '–OH directs it to ortho and para.'])
C.add('phenols', '220806M', 'Phenol is heated with conc. {H2SO4} at 373 K. The main product is', 'p-phenolsulphonic acid', ['o-phenolsulphonic acid', 'm-phenolsulphonic acid', 'benzenesulphonic acid'], '@phen', None, ['At 298 K the ortho product is major. At 373 K the more stable para product is major.'])
for cd in ('220811E', '220810E'): C.add('phenols', cd, 'Cumene is oxidised by air in the presence of cobalt naphthenate and then treated with dilute acid. The products are', 'phenol and acetone', ['phenol and acetaldehyde', 'benzaldehyde and acetone', 'benzoic acid and methanol'], 'Industrial phenol is made by the cumene process.', None, ['Air oxidation gives cumene hydroperoxide.', 'Dilute acid breaks it into {C6H5OH} and {CH3COCH3}.'])
C.add('phenols', '220811M', 'Air oxidation of cumene in the presence of cobalt naphthenate gives', 'cumene hydroperoxide', ['phenol', 'acetophenone', 'benzoic acid'], 'Industrial phenol is made by the cumene process.', None, ['{O2} enters the C–H bond of the side chain: {C6H5-C(CH3)2-O-OH}.', 'Phenol forms only after acid treatment.'])
for cd, q, r_, w, s in [('230510M', 'Which has the highest acidic strength?', 'p-Nitrophenol', ['Phenol', 'p-Cresol', 'Ethanol'], '–{NO2} pulls electrons and stabilises the phenoxide ion.'), ('P', 'Which is the weakest acid?', '2-Methylpropan-2-ol', ['Ethanol', 'Phenol', 'p-Nitrophenol'], 'Three alkyl groups push electrons to O, so {H+} leaves with most difficulty.'), ('P', 'Which phenol is less acidic than phenol itself?', 'p-Cresol', ['p-Nitrophenol', 'p-Chlorophenol', '2,4-Dinitrophenol'], '–{CH3} pushes electrons, –Cl and –{NO2} pull electrons.'), ('P', 'Which is the strongest acid?', '2,4,6-Trinitrophenol', ['2,4-Dinitrophenol', 'p-Nitrophenol', 'Phenol'], 'More –{NO2} groups give more stabilisation of the anion.')]: C.add('physical', cd, q, r_, w, '@acid', None, [s, f'So the answer is {r_}.'])
for cd in ('230510E',): C.add('physical', cd, 'The decreasing order of water solubility of compounds of similar molar mass is', 'alcohols > amines > alkanes', ['alkanes > amines > alcohols', 'amines > alcohols > alkanes', 'alcohols > alkanes > amines'], '@sol', None, ['O–H forms stronger hydrogen bonds with water than N–H.', 'Alkanes form none.'])
WM = {'methoxyethane': ('{CH3Br + C2H5ONa}', 'Primary/methyl halide with an alkoxide.'), 'anisole': ('{C6H5ONa + CH3I}', 'The ring must be in the phenoxide, because aryl halides do not react.'), 'tert-butyl methyl ether': ('{(CH3)3CONa + CH3Br}', 'The tertiary group must be in the alkoxide, otherwise elimination occurs.'), 'phenetole (ethoxybenzene)': ('{C6H5ONa + C2H5Br}', 'The ring must be in the phenoxide.'), 'ethoxyethane': ('{C2H5ONa + C2H5Br}', 'Both groups are ethyl.')}
C.ask('ethers', 'The best pair of reagents to prepare @ by Williamson synthesis is', WM, '@will')
HI = {'{CH3-O-C2H5}, cold HI (1 mol)': ('{CH3I + C2H5OH}', '{I-} attacks the smaller group: {CH3I}.'), '{C2H5-O-C2H5}, excess hot HI': ('{2C2H5I + H2O}', 'Both groups become iodides.'), '{C6H5-O-CH3}, hot HI': ('{C6H5OH + CH3I}', 'The aryl–O bond does not break.'), '{(CH3)3C-O-CH3}, HI (1 mol)': ('{(CH3)3CI + CH3OH}', 'The stable tertiary carbocation takes {I-}.'), '{C6H5-O-C2H5}, hot HI': ('{C6H5OH + C2H5I}', 'The aryl–O bond does not break.')}
C.ask('ethers', 'The products of @ are', HI, '@hi', codes={'{C6H5-O-C2H5}, hot HI': '230512M'})
C.add('ethers', '240504M', 'Ethers dissolve in cold concentrated {H2SO4} because they form', 'oxonium salts', ['alkyl hydrogen sulphates only', 'peroxides', 'alkenes'], 'The oxygen of an ether has lone pairs, so it can accept {H+} from a strong acid.', None, ['{R2O + H2SO4 -> R2OH+ + HSO4-}', 'The ionic oxonium salt is soluble in the acid.'])
C.add('ethers', '240502E', 'When anisole is brominated with {Br2} in acetic acid, the percentage of p-bromoanisole is about', '90%', ['10%', '50%', '60%'], '–{OCH3} is ortho–para directing, and the ortho position is crowded.', None, ['The para isomer forms about 90% and the ortho isomer about 10%.'])
C.add('ethers', '230512M', 'Which ether can NOT be prepared by Williamson synthesis?', 'Diphenyl ether', ['Ethoxyethane', 'Anisole', 'Methoxypropane'], '@will', None, ['It would need chlorobenzene as the halide.', 'Aryl halides do not undergo this substitution.'])
C.add('ethers', '220810M', 'Alcohols form ethers with conc. {H2SO4} at', '413 K', ['443 K', '298 K', '573 K'], 'The temperature decides whether an ether or an alkene forms.', None, ['413 K: ether. 443 K: alkene.'])
# ── end of sets ──
C.bank('Alcohols, Phenols and Ethers', {'Tests for alcohols': ('alcohols', '@lucas'), 'Reactions of phenol': ('phenols', '@phen'), 'Acidity of phenols': ('physical', '@acid'), 'Williamson synthesis': ('ethers', '@will'), 'Nomenclature of phenols': ('class', '@cls'), 'Carbinol system of naming': ('class', '@name')})
C.write()
