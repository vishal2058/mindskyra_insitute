#!/usr/bin/env python3
"""HSC Class 11 Chemistry Ch 3 – Basic Analytical Techniques (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _chem import topic, write, q
T = []

topic(T, "solids", "Purification of Solids: Filtration, Crystallisation, Sublimation",
r"""<ul><li><b>Filtration</b>: separates an insoluble solid from a liquid.</li>
<li><b>Crystallisation</b>: dissolve the impure solid in a minimum of hot solvent, filter hot, cool slowly — pure crystals separate; soluble impurities stay in the mother liquor. Good solvent: dissolves the substance well when hot and poorly when cold.</li>
<li><b>Sublimation</b>: some solids pass directly into vapour on heating and back to solid on cooling — iodine, camphor, naphthalene, NH<sub>4</sub>Cl, anthracene. Separates them from non-subliming solids (NaCl, Na<sub>2</sub>SO<sub>4</sub>, sand).</li>
<li><b>Fractional crystallisation</b>: separates two solids with different solubilities in the same solvent.</li></ul>""",
[["Choice of method (solid mixtures)", r"\text{one sublimes}\to\text{sublimation};\ \ \text{different solubility}\to\text{(fractional) crystallisation}"]],
[
 q("201020E", r"A mixture of NaCl and NH<sub>4</sub>Cl can be separated by",
   r"sublimation", [r"distillation", r"crystallisation", r"chromatography"],
   [r"On heating, NH₄Cl sublimes (and re-forms on a cool surface) while NaCl stays behind."]),
 q("201016M", r"A mixture of iodine and sodium sulphate is best separated by",
   r"sublimation", [r"filtration", r"fractional distillation", r"steam distillation"],
   [r"Iodine sublimes on gentle heating; Na₂SO₄ does not."]),
 q("P", r"Which of the following does NOT sublime?",
   r"Common salt", [r"Camphor", r"Naphthalene", r"Iodine"],
   [r"NaCl is an ionic solid with a very high melting point; it does not sublime on ordinary heating."]),
 q("P", r"In crystallisation, a good solvent should dissolve the compound",
   r"readily when hot and sparingly when cold", [r"readily when cold and sparingly when hot", r"equally at all temperatures", r"not at all"],
   [r"Then most of the compound comes back out as crystals on cooling, while impurities stay dissolved."]),
 q("P", r"Benzoic acid containing a little sugar is purified by",
   r"crystallisation from hot water", [r"sublimation of sugar", r"steam distillation of sugar", r"fractional distillation"],
   [r"Benzoic acid is soluble in hot water but sparingly in cold, while sugar remains dissolved in the mother liquor."]),
 q("P", r"A mixture of sand and salt is separated by",
   r"dissolving in water, filtering and evaporating the filtrate", [r"sublimation", r"distillation", r"chromatography"],
   [r"Salt dissolves, sand stays on the filter paper; evaporating the filtrate gives back the salt."]),
], tip=r"Subliming solids to remember: I₂, camphor, naphthalene, NH₄Cl, anthracene.")

topic(T, "liquids", "Purification of Liquids: Simple, Fractional & Steam Distillation, Extraction",
r"""<ul><li><b>Simple distillation</b>: liquid with non-volatile impurities, or liquids whose boiling points differ a lot (about 25–40 K or more).</li>
<li><b>Fractional distillation</b>: miscible liquids with close boiling points — acetone (329 K) and benzene (353 K); crude petroleum refining. A fractionating column gives repeated vaporisation–condensation.</li>
<li><b>Distillation under reduced pressure</b>: liquids that decompose at their normal boiling point (glycerol).</li>
<li><b>Steam distillation</b>: steam-volatile, water-immiscible substances (aniline, essential oils, o-nitrophenol). The mixture boils below 373 K because p<sub>water</sub> + p<sub>substance</sub> = atmospheric pressure.</li>
<li><b>Solvent (differential) extraction</b>: an organic compound is shaken with an immiscible solvent (ether, CHCl<sub>3</sub>) in a separating funnel; it moves into the solvent where it is more soluble.</li></ul>""",
[["Steam distillation condition", r"p_{\text{water}}+p_{\text{organic}}=p_{\text{atm}}"]],
[
 q("201012E", r"A mixture of acetone (b.p. 56 °C) and benzene (b.p. 80 °C) is separated by",
   r"fractional distillation", [r"sublimation", r"steam distillation", r"crystallisation"],
   [r"Both are miscible liquids with fairly close boiling points → fractional distillation."]),
 q("P", r"Aniline is purified by",
   r"steam distillation", [r"sublimation", r"simple crystallisation", r"filtration"],
   [r"Aniline is steam-volatile and immiscible with water, so it distils with steam below its own boiling point."]),
 q("P", r"Glycerol, which decomposes at its boiling point, is purified by",
   r"distillation under reduced pressure", [r"simple distillation", r"steam distillation", r"sublimation"],
   [r"Lowering the pressure lowers the boiling point, so glycerol distils without decomposing."]),
 q("P", r"Crude petroleum is separated into its components by",
   r"fractional distillation", [r"sublimation", r"steam distillation", r"crystallisation"],
   [r"Petroleum is a mixture of many miscible hydrocarbons with close boiling points."]),
 q("P", r"In steam distillation the substance distils at a temperature",
   r"below its normal boiling point (and below 373 K)", [r"exactly at its boiling point", r"above 373 K", r"equal to the boiling point of water at all times"],
   [r"The two vapour pressures add up: the mixture boils when p(water) + p(organic) = 1 atm, which happens below 373 K."]),
 q("P", r"Which apparatus is used for solvent extraction?",
   r"Separating funnel", [r"Fractionating column", r"Kipp’s apparatus", r"Burette"],
   [r"The two immiscible layers are shaken and then drained separately through the stopcock."]),
], tip=r"Close b.p. → fractional; decomposes → reduced pressure; water-immiscible & steam-volatile → steam distillation.")

topic(T, "chromatography", "Chromatography & R<sub>f</sub> Value",
r"""<p><b>Chromatography</b> separates components by their different distribution between a <b>stationary phase</b> and a <b>mobile phase</b>.</p>
<ul><li><b>Adsorption chromatography</b>: column chromatography (alumina/silica in a column) and <b>thin-layer chromatography (TLC)</b> on a glass plate coated with silica gel.</li>
<li><b>Partition chromatography</b>: <b>paper chromatography</b> — water held in the paper is the stationary phase.</li>
<li><b>Gas chromatography (GC)</b>: mobile phase is an inert carrier gas (<b>He</b> or N<sub>2</sub>).</li>
<li>Colourless spots are seen with iodine vapour or UV light, or by spraying ninhydrin (amino acids).</li>
<li><b>R<sub>f</sub></b> (retardation factor) = distance moved by the spot ÷ distance moved by the solvent front. Always less than 1; a more strongly adsorbed component has a smaller R<sub>f</sub>.</li></ul>""",
[["Retardation factor", r"R_f=\dfrac{\text{distance travelled by the substance}}{\text{distance travelled by the solvent front}}"]],
[
 q("201015E", r"Which gas is commonly used as the carrier (mobile phase) in gas chromatography?",
   r"Helium", [r"Oxygen", r"Chlorine", r"Hydrogen sulphide"],
   [r"An inert, unreactive gas such as He or N₂ carries the vapour through the column."]),
 q("P", r"In paper chromatography, the stationary phase is",
   r"water held in the pores of the paper", [r"the cellulose fibres themselves", r"the organic solvent", r"air"],
   [r"It is partition chromatography: solutes distribute between the trapped water and the moving solvent."]),
 q("P", r"A spot moves 3.0 cm while the solvent front moves 7.5 cm. The R<sub>f</sub> value is",
   r"0.40", [r"2.5", r"0.25", r"4.5"],
   [r"$R_f=\dfrac{3.0}{7.5}=0.40$"]),
 q("P", r"In TLC, the component that is adsorbed most strongly on silica gel",
   r"moves the least distance (smallest R<sub>f</sub>)", [r"moves fastest", r"has R<sub>f</sub> greater than 1", r"moves with the solvent front"],
   [r"Strong adsorption holds it back on the stationary phase."]),
 q("P", r"Colourless spots of amino acids on a chromatogram are made visible by spraying",
   r"ninhydrin", [r"phenolphthalein", r"methyl orange", r"starch"],
   [r"Ninhydrin gives a purple colour with amino acids. Iodine vapour or UV light are also used for other compounds."]),
 q("P", r"Column chromatography is an example of",
   r"adsorption chromatography", [r"partition chromatography only", r"gas chromatography", r"distillation"],
   [r"Components are adsorbed to different extents on alumina/silica in the column and are eluted one by one."]),
 q("P", r"The R<sub>f</sub> value of a compound is always",
   r"less than 1", [r"greater than 1", r"exactly 1", r"negative"],
   [r"A spot can never move farther than the solvent that carries it."]),
], tip=r"R_f = spot distance ÷ solvent-front distance (< 1). GC carrier gas: He or N₂.")

write(T, "hsc-11-chemistry-ch3-basic-analytical-techniques", "Basic Analytical Techniques")
