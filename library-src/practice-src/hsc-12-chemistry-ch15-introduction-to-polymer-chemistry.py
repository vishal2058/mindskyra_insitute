#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 15 – Introduction to Polymer Chemistry (MHT-CET PYQ practice)."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch15-introduction-to-polymer-chemistry', 'Introduction to Polymer Chemistry')
C.dsl(r"""
K src :: By source: natural (cellulose, rubber, silk), semisynthetic (viscose rayon, cellulose nitrate) and synthetic (nylon, polythene).
K force :: By intermolecular forces: elastomers (weakest) &lt; thermoplastics &lt; fibres (strongest). Thermosetting polymers have cross-links (covalent bonds) and do not soften again.
K str :: By structure: linear chains pack closely (HDPE), branched chains pack poorly (LDPE), cross-linked chains form a hard network (Bakelite).
K add :: Addition polymers form when monomers with C=C join without losing any molecule. The polymer has the same empirical formula as the monomer.
K cond :: Condensation polymers form when monomers with two functional groups join and lose small molecules such as water.
K homo :: Homopolymer: one kind of monomer unit. Copolymer: two or more kinds.
K rub :: Natural rubber is cis-1,4-polyisoprene. Heating with sulphur (vulcanisation) makes cross-links, so it becomes stronger and more elastic.
K bio :: Biodegradable polymers have links such as ester or amide that microorganisms can break.
K mass :: Average molar mass: number-average divides total mass by number of chains. Weight-average gives more importance to heavy chains, so $M_w\ge M_n$.

# classify | Classification of Polymers
N <table><tr><th>Basis</th><th>Types with examples</th></tr><tr><td>Source</td><td>Natural: cellulose, silk. Semisynthetic: viscose rayon. Synthetic: nylon</td></tr><tr><td>Structure</td><td>Linear: PVC, HDPE. Branched: LDPE. Cross-linked: Bakelite, melamine</td></tr><tr><td>Polymerisation</td><td>Addition: polythene, PVC. Condensation: nylon, terylene</td></tr><tr><td>Forces</td><td>Elastomers: rubber, neoprene, Buna-S. Fibres: nylon 6,6, terylene. Thermoplastic: polythene, polystyrene. Thermosetting: Bakelite, urea-formaldehyde</td></tr><tr><td>Monomers</td><td>Homopolymer: polythene. Copolymer: Buna-S, nylon 6,6</td></tr></table>
F Forces :: \text{elastomer}<\text{thermoplastic}<\text{fibre}
F Degree of polymerisation :: n=\dfrac{\text{molar mass of polymer}}{\text{molar mass of repeating unit}}
T Thermo<b>plastic</b> softens on heating again and again. Thermo<b>setting</b> sets once and for ever.
Q P | Which type of polymer has the strongest intermolecular forces?
= Fibres
- Elastomers || Thermoplastic polymers || Rubbers
c @force
> Fibres (nylon, terylene) have hydrogen bonds or dipole forces between straight chains.
> So they have high tensile strength. Elastomers have the weakest forces and can be stretched.
Q P | Which of the following is a cross-linked polymer?
= Bakelite
- HDPE || LDPE || PVC
c @str
> Bakelite chains are joined to each other by covalent {-CH2-} links in a 3-D network.
> HDPE and PVC are linear, LDPE is branched.
Q P | A polymer sample has molar mass 56000 g mol⁻¹. If the monomer is ethene, its degree of polymerisation is
= 2000
- 1000 || 4000 || 560
c The degree of polymerisation is the number of monomer units in one chain.
f $n=\dfrac{M(\text{polymer})}{M(\text{monomer unit})}$
> Ethene {C2H4}: $2(12)+4(1)=28\ \text{g mol}^{-1}$
> $n=\dfrac{56000}{28}=2000$

# addition | Addition Polymers
N <table><tr><th>Polymer</th><th>Monomer</th><th>Use</th></tr><tr><td>LDP</td><td>Ethene (high pressure, trace {O2})</td><td>Films, squeeze bottles</td></tr><tr><td>HDP</td><td>Ethene (Ziegler–Natta catalyst)</td><td>Buckets, pipes</td></tr><tr><td>Teflon (PTFE)</td><td>{CF2=CF2}</td><td>Non-stick pans</td></tr><tr><td>PAN (Orlon)</td><td>{CH2=CH-CN}</td><td>Wool substitute</td></tr><tr><td>PVC</td><td>{CH2=CHCl}</td><td>Pipes, raincoats</td></tr><tr><td>Polystyrene</td><td>{C6H5CH=CH2}</td><td>Packing, toys</td></tr></table>
F General :: n\,\ce{CH2=CHX}\to[-\text{CH}_2-\text{CHX}-]_n
F Free radical steps :: \text{initiation}\to\text{propagation}\to\text{termination}
T To find the monomer of an addition polymer take two chain carbons and put a double bond between them.
Q P | The monomer of Teflon is
= tetrafluoroethene
- vinyl chloride || acrylonitrile || chlorotrifluoroethene
c @add
> Teflon is {[-CF2-CF2-]_n}.
> Two chain carbons with a double bond: {CF2=CF2}, tetrafluoroethene.
Q P | High density polythene is prepared using
= Ziegler–Natta catalyst
- traces of oxygen at high pressure || benzoyl peroxide only || conc. {H2SO4}
c @add
> Ziegler–Natta catalyst is triethylaluminium with {TiCl4}. It gives linear chains at low pressure.
> Linear chains pack closely: high density. Oxygen at high pressure gives branched LDP.
Q P | Polyacrylonitrile (PAN) is used as a substitute for
= wool
- glass || rubber || cotton
c Learn each polymer with its monomer and use.
> PAN, known as Orlon or Acrilan, is made from {CH2=CH-CN}.
> Its fibres are soft and warm, so it replaces wool in blankets and sweaters.

# condensation | Condensation Polymers
N <table><tr><th>Polymer</th><th>Monomers</th><th>Link</th></tr><tr><td>Nylon 6,6</td><td>Hexamethylenediamine + adipic acid</td><td>Amide</td></tr><tr><td>Nylon 6</td><td>ε-Caprolactam</td><td>Amide</td></tr><tr><td>Terylene (Dacron)</td><td>Ethylene glycol + terephthalic acid</td><td>Ester</td></tr><tr><td>Bakelite</td><td>Phenol + formaldehyde</td><td>{-CH2-}, cross-linked</td></tr><tr><td>Melamine</td><td>Melamine + formaldehyde</td><td>Cross-linked</td></tr><tr><td>Polycarbonate</td><td>Bisphenol A + phosgene (or diphenyl carbonate)</td><td>Carbonate</td></tr></table>
F Nylon 6,6 :: \ce{H2N(CH2)6NH2 + HOOC(CH2)4COOH}
F Terylene :: \ce{HOCH2CH2OH + HOOC-C6H4-COOH}
T The numbers in nylon count carbons: 6,6 = 6 C from the diamine and 6 C from the acid. Nylon 6 = one monomer with 6 C.
Q P | Terylene is formed from
= ethylene glycol and terephthalic acid
- phenol and formaldehyde || adipic acid and hexamethylenediamine || ethylene glycol and phthalic acid
c @cond
> Terylene is a polyester: a diol + a dicarboxylic acid, with loss of water.
> The acid is terephthalic acid, benzene-1,4-dicarboxylic acid (para). Phthalic acid is the ortho isomer.
Q P | The monomer of nylon 6 is
= ε-caprolactam
- adipic acid || hexamethylenediamine || caprolactone
c @cond
> Nylon 6 has one kind of unit with 6 carbons: {[-NH-(CH2)5-CO-]_n}.
> It is made by opening the ring of ε-caprolactam with water and heat.
Q P | Which pair of monomers gives Bakelite?
= Phenol and formaldehyde
- Urea and formaldehyde || Melamine and formaldehyde || Phenol and acetaldehyde
c @cond
> Phenol + HCHO first give novolac (linear), used in paints.
> Novolac heated with more HCHO forms cross-links: Bakelite, used for electric switches.

# rubber | Rubber, Biodegradable Polymers & Molar Mass
N <table><tr><th>Rubber</th><th>Monomers</th></tr><tr><td>Natural</td><td>Isoprene (2-methylbuta-1,3-diene), cis</td></tr><tr><td>Neoprene</td><td>Chloroprene (2-chlorobuta-1,3-diene)</td></tr><tr><td>Buna-S (SBR)</td><td>Buta-1,3-diene + styrene</td></tr><tr><td>Buna-N</td><td>Buta-1,3-diene + acrylonitrile</td></tr></table><ul><li><b>Gutta-percha</b> is trans-polyisoprene.</li><li>Sulphur: about 5% for tyres, 20–25% gives ebonite (hard).</li><li><b>Biodegradable:</b> PHBV (3-hydroxybutanoic acid + 3-hydroxypentanoic acid), nylon 2-nylon 6 (glycine + ε-aminocaproic acid).</li></ul>
F Number-average :: M_n=\dfrac{\sum N_iM_i}{\sum N_i}
F Weight-average :: M_w=\dfrac{\sum N_iM_i^2}{\sum N_iM_i}
F Dispersity :: \text{PDI}=\dfrac{M_w}{M_n}\ge1
T Buna-<b>S</b> has styrene, Buna-<b>N</b> has acrylo<b>n</b>itrile. “Bu” = butadiene, “na” = sodium catalyst.
Q P | The monomer of neoprene is
= 2-chlorobuta-1,3-diene
- 2-methylbuta-1,3-diene || buta-1,3-diene || vinyl chloride
c @rub
> Neoprene is a synthetic rubber with chlorine, made from chloroprene.
> Chloroprene = 2-chlorobuta-1,3-diene. Its methyl version (isoprene) is the unit of natural rubber.
Q P | Vulcanisation of natural rubber is carried out by heating it with
= sulphur
- sodium || carbon black only || phosphorus
c @rub
> Sulphur atoms form bridges between the chains at the reactive allylic positions.
> The bridges stop the chains from sliding, so rubber becomes strong and returns to its shape.
Q P | The monomers of the biodegradable polymer nylon 2-nylon 6 are
= glycine and ε-aminocaproic acid
- glycine and alanine || adipic acid and ethylenediamine || 3-hydroxybutanoic acid and glycine
c @bio
> “2” means a monomer with 2 carbons: glycine {H2N-CH2-COOH}.
> “6” means a monomer with 6 carbons: ε-aminocaproic acid {H2N-(CH2)5-COOH}.
Q P | Buna-N is a copolymer of buta-1,3-diene and
= acrylonitrile
- styrene || chloroprene || isobutylene
c @homo
> N in Buna-N stands for nitrile: {CH2=CH-CN}.
> It resists oil and petrol, so it is used for oil seals.
Q P | A polymer sample has 10 chains of molar mass 10000 and 10 chains of molar mass 30000. Its number-average molar mass is
= 20000
- 25000 || 40000 || 15000
c @mass
f $M_n=\dfrac{\sum N_iM_i}{\sum N_i}$
> $\sum N_iM_i=10\times10000+10\times30000=400000$
> $\sum N_i=20$
> $M_n=\dfrac{400000}{20}=20000$. (The weight-average would be 25000.)
""")
C.bank('Introduction to Polymer Chemistry', {'Condensation polymers': ('condensation', '@cond'), 'Natural rubber': ('rubber', '@rub'), 'Biodegradable polymers': ('rubber', '@bio'), 'Synthetic rubber': ('rubber', '@homo'), 'Classification of polymers': ('classify', '@force'), 'Uses of polymers': ('condensation', 'Learn each polymer with its monomer and use.')})
C.write()
