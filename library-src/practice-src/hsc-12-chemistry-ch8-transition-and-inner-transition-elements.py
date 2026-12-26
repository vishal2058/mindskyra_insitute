#!/usr/bin/env python3
"""HSC Class 12 Chemistry Ch 8 – Transition and Inner Transition Elements (MHT-CET PYQ practice)."""
from _chem12 import Chapter
C = Chapter('hsc-12-chemistry-ch8-transition-and-inner-transition-elements', 'Transition and Inner Transition Elements')
C.dsl(r"""
K conf :: General configuration of d-block: $(n-1)d^{1-10}\,ns^{0-2}$. Half-filled ($d^5$) and completely filled ($d^{10}$) sets are extra stable, so Cr is $3d^54s^1$ and Cu is $3d^{10}4s^1$.
K ion :: When a d-block atom forms an ion, the <b>4s electrons leave first</b>, then 3d.
K tm :: A transition element has a partly filled d subshell in the atom or in at least one common oxidation state. Zn, Cd and Hg are $d^{10}$ in both, so they are not true transition elements.
K mu :: Spin-only magnetic moment depends only on the number of unpaired electrons n: $\mu=\sqrt{n(n+2)}$ BM.
K col :: Colour is due to d–d transition: an electron jumps between split d orbitals by absorbing visible light. This needs a partly filled d subshell. $d^0$ and $d^{10}$ ions are colourless.
K ox :: Variable oxidation states arise because (n−1)d and ns electrons have nearly equal energy, so both can take part in bonding.
K inter :: Interstitial compounds form when small atoms (H, C, N, B) sit in the empty spaces of a metal lattice.
K lc :: Lanthanoid contraction: atomic and ionic radii decrease steadily from La to Lu, because 4f electrons shield the outer electrons poorly while nuclear charge rises.
K ln :: Lanthanoids (Ce to Lu, Z = 58–71) fill 4f; +3 is the common state. +2 or +4 is seen when it gives $f^0$, $f^7$ or $f^{14}$.
K an :: Actinoids (Th to Lr, Z = 90–103) fill 5f. The 5f, 6d and 7s levels have nearly equal energy, so they show many oxidation states. All are radioactive.
K red :: To find the number of electrons gained by Cr or Mn, compare its oxidation state before and after the reaction.

# config | Position, Electronic Configuration & Oxidation States
N <p>Four series: 3d (Sc–Zn), 4d (Y–Cd), 5d (La, Hf–Hg), 6d (Ac, Rf–Cn).</p><table><tr><th>Element</th><th>Z</th><th>Configuration</th><th>Oxidation states (stable in bold)</th></tr><tr><td>Sc</td><td>21</td><td>$3d^14s^2$</td><td><b>+3</b></td></tr><tr><td>Ti</td><td>22</td><td>$3d^24s^2$</td><td>+2, +3, <b>+4</b></td></tr><tr><td>V</td><td>23</td><td>$3d^34s^2$</td><td>+2 to <b>+5</b></td></tr><tr><td>Cr</td><td>24</td><td>$3d^54s^1$</td><td>+2, <b>+3</b>, +6</td></tr><tr><td>Mn</td><td>25</td><td>$3d^54s^2$</td><td><b>+2</b>, +4, +7</td></tr><tr><td>Fe</td><td>26</td><td>$3d^64s^2$</td><td>+2, <b>+3</b></td></tr><tr><td>Co</td><td>27</td><td>$3d^74s^2$</td><td><b>+2</b>, +3</td></tr><tr><td>Ni</td><td>28</td><td>$3d^84s^2$</td><td><b>+2</b></td></tr><tr><td>Cu</td><td>29</td><td>$3d^{10}4s^1$</td><td>+1, <b>+2</b></td></tr><tr><td>Zn</td><td>30</td><td>$3d^{10}4s^2$</td><td><b>+2</b></td></tr></table>
F General configuration :: (n-1)d^{1-10}\,ns^{0-2}
F Exceptions :: \text{Cr}: 3d^5\,4s^1,\quad\text{Cu}: 3d^{10}\,4s^1
F Highest state (Sc to Mn) :: =\text{number of 3d + 4s electrons}
M Write [Ar] and fill 4s before 3d.
M For an ion remove 4s electrons first, then 3d.
M Look for $d^0$, $d^5$ or $d^{10}$: they explain extra stability.
T Never write {Fe^2+} as $3d^44s^2$. It is $3d^6$: 4s goes first.
Q 260520M | The most stable oxidation state of iron is
= +3
- +2 || +4 || +6
c @conf
> Fe: $3d^64s^2$. {Fe^2+}: $3d^6$. {Fe^3+}: $3d^5$.
> $3d^5$ is half-filled and extra stable, so +3 is the most stable state.
Q 260519E | Which element shows only one oxidation state in its compounds?
= Sc
- Ti || Cr || Mn
c @ox
> Sc ($3d^14s^2$) loses all 3 electrons to get the noble gas configuration of argon. Only +3 is seen.
> Ti, Cr and Mn show several states.
Q 260419E | In which species is the metal in the +6 oxidation state?
= {CrO2Cl2}
- {MnO4-} || {Cr2O3} || {VO2+}
c Oxidation states add up to the charge on the species. Take O = −2 and Cl = −1.
> {CrO2Cl2}: $x+2(-2)+2(-1)=0$, so $x=+6$.
> {MnO4-}: $x-8=-1$, +7. {Cr2O3}: +3. {VO2+}: $x-4=+1$, +5.
Q 260419E | Which of the following is not regarded as a transition element?
= Zn
- Fe || Cu || Ti
c @tm
> Zn is $3d^{10}4s^2$ and {Zn^2+} is $3d^{10}$: the d subshell is full in both.
> Cu is $3d^{10}$ as an atom, but {Cu^2+} is $3d^9$ (partly filled), so Cu is a transition element.
Q 260420E | Which pair contains no transition element?
= Zn and Cd
- Fe and Zn || Cu and Hg || Cr and Cd
c @tm
> Zn, Cd and Hg have $d^{10}$ in the atom and in the ion.
> The other pairs contain Fe, Cu or Cr, which are transition elements.
Q 260411M | Zinc does not show variable oxidation states because
= its 3d subshell is completely filled
- it has a large atomic size || it has no 4s electrons || it is a soft metal
c @ox
> Zn: $3d^{10}4s^2$. It loses the two 4s electrons to form {Zn^2+}.
> The $3d^{10}$ set is very stable, so no more electrons are removed. Only +2 is seen.
Q 260419M | The general electronic configuration of the second transition series is
= $[\text{Kr}]\,4d^{1-10}\,5s^{0-2}$
- $[\text{Ar}]\,3d^{1-10}\,4s^{1-2}$ || $[\text{Xe}]\,5d^{1-10}\,6s^2$ || $[\text{Kr}]\,4d^{10}\,5s^{0-2}$
c @conf
> The second series is the 4d series (Y to Cd), after krypton (Z = 36).
> 4d is filled from 1 to 10. 5s may have 2, 1 or 0 electrons (Pd is $4d^{10}5s^0$).
Q 260411E | Cobalt and molybdenum belong respectively to
= 3d and 4d series
- 4d and 3d series || 3d and 5d series || 4d and 5d series
c @conf
> Co, Z = 27, lies between Sc (21) and Zn (30): 3d.
> Mo, Z = 42, lies between Y (39) and Cd (48): 4d.
Q 260418M | How many series of transition elements are present in the d-block?
= 4
- 3 || 2 || 5
c @conf
> The series are named by the d subshell that is filled: 3d, 4d, 5d and 6d.
> That gives 4 series, in periods 4, 5, 6 and 7.
Q 260419M | The highest oxidation state shown by manganese is
= +7
- +6 || +5 || +4
c @ox
> Mn: $3d^54s^2$ has $5+2=7$ outer electrons.
> All 7 can be used, as in {KMnO4}: $1+x-8=0$, $x=+7$.
Q 260416M | The observed ground state electronic configuration of copper (Z = 29) is
= $[\text{Ar}]\,3d^{10}\,4s^1$
- $[\text{Ar}]\,3d^9\,4s^2$ || $[\text{Ar}]\,3d^8\,4s^2\,4p^1$ || $[\text{Ar}]\,3d^{10}\,4s^2$
c @conf
> Expected: $3d^94s^2$.
> One 4s electron moves to 3d to complete it: $3d^{10}4s^1$. A full d subshell gives extra stability.
Q 260413M | The atomic number of an element of the 3d series with $4s^1$ configuration is
= 24
- 22 || 26 || 28
c @conf
> Only Cr (Z = 24, $3d^54s^1$) and Cu (Z = 29, $3d^{10}4s^1$) have $4s^1$.
> Of the options, 24 is chromium.
Q 260415E | Which element is expected to have a completely filled 4f subshell in its ground state?
= Yb
- Gd || Eu || Ce
c @ln
> 4f can hold 14 electrons. Yb (Z = 70) is $4f^{14}6s^2$: full.
> Eu is $4f^76s^2$, Gd is $4f^75d^16s^2$ and Ce is $4f^15d^16s^2$.

# magnetic | Magnetic Moment & Colour
N <table><tr><th>n (unpaired)</th><th>μ (BM)</th><th>3d ions</th></tr><tr><td>0</td><td>0</td><td>{Sc^3+}, {Ti^4+}, {Cu+}, {Zn^2+}</td></tr><tr><td>1</td><td>1.73</td><td>{Ti^3+}, {Cu^2+}</td></tr><tr><td>2</td><td>2.83</td><td>{V^3+}, {Ni^2+}</td></tr><tr><td>3</td><td>3.87</td><td>{Cr^3+}, {V^2+}, {Co^2+}</td></tr><tr><td>4</td><td>4.90</td><td>{Cr^2+}, {Fe^2+}, {Mn^3+}</td></tr><tr><td>5</td><td>5.92</td><td>{Mn^2+}, {Fe^3+}</td></tr></table><p>n = 0 → diamagnetic and colourless. n ≥ 1 → paramagnetic and usually coloured.</p>
F Spin-only formula :: \mu=\sqrt{n(n+2)}\ \text{BM}
M Write the configuration of the ion (4s first).
M Fill the five d boxes one each, then pair. Count unpaired electrons n.
M Use $\sqrt{n(n+2)}$.
T The value of μ is just a little more than n: 1.7, 2.8, 3.9, 4.9, 5.9. So from μ you can read n at once.
Q 260514E | The spin-only magnetic moment of a divalent cation of an element with Z = 25 is
= 5.92 BM
- 4.90 BM || 3.87 BM || 2.83 BM
c @mu
f $\mu=\sqrt{n(n+2)}$
> Z = 25 is Mn: $[\text{Ar}]3d^54s^2$.
> {Mn^2+}: two 4s electrons leave, $3d^5$, so $n=5$.
> $\mu=\sqrt{5\times7}=\sqrt{35}=5.92$ BM.
! Removing electrons from 3d first gives n = 3 and 3.87 BM.
Q 260514E | The magnetic moment of {Fe^3+} (Z = 26) is due to how many unpaired electrons, and what is its value?
= 5, 5.92 BM
- 4, 4.90 BM || 3, 3.87 BM || 1, 1.73 BM
c @mu
f $\mu=\sqrt{n(n+2)}$
> Fe: $3d^64s^2$. {Fe^3+}: remove two 4s and one 3d electron, $3d^5$.
> $n=5$, $\mu=\sqrt{35}=5.92$ BM.
Q 260514M | The number of unpaired electrons in the divalent cation of an element with Z = 25 is
= 5
- 3 || 4 || 2
c @ion
> Z = 25: $[\text{Ar}]3d^54s^2$. Divalent cation: $3d^5$.
> Five d orbitals each hold one electron: 5 unpaired.
Q 260514M | Which cation has the maximum number of unpaired electrons?
= {Mn^2+}
- {Cr^3+} || {Ni^2+} || {Cu^2+}
c @ion
> {Mn^2+} $3d^5$: 5. {Cr^3+} $3d^3$: 3. {Ni^2+} $3d^8$: 2. {Cu^2+} $3d^9$: 1.
> Maximum is 5, in {Mn^2+}.
Q 260513E | The magnetic moment of {Cr^3+} is 3.87 BM. The number of unpaired electrons in it is
= 3
- 2 || 4 || 5
c @mu
f $\mu=\sqrt{n(n+2)}$
> $3.87^2=15$, so $n(n+2)=15$.
> $3\times5=15$, so $n=3$. Check: {Cr^3+} is $3d^3$.
Q 260415M | The calculated spin-only magnetic moment of {Cu^2+} (Z = 29) is
= 1.73 BM
- 2.83 BM || 3.87 BM || 0
c @mu
f $\mu=\sqrt{n(n+2)}$
> Cu: $3d^{10}4s^1$. {Cu^2+}: $3d^9$.
> 9 electrons in 5 orbitals: 4 pairs + 1 single, so $n=1$.
> $\mu=\sqrt{1\times3}=1.73$ BM.
Q 260413E | Which two ions have the same spin-only magnetic moment?
= {Mn^2+} and {Fe^3+}
- {Ti^3+} and {Cr^3+} || {Sc^3+} and {Ti^3+} || {Cr^3+} and {Mn^2+}
c @mu
> Same moment means the same number of unpaired electrons.
> {Ti^3+} $d^1$: 1. {Cr^3+} $d^3$: 3. {Mn^2+} $d^5$: 5. {Fe^3+} $d^5$: 5. {Sc^3+} $d^0$: 0.
> So {Mn^2+} and {Fe^3+}.
Q 260417E | Which pair has the same calculated spin-only magnetic moment?
= {Cu^2+} and {Ti^3+}
- {Fe^2+} and {Fe^3+} || {Ni^2+} and {Co^2+} || {Cr^3+} and {Zn^2+}
c @mu
> {Cu^2+} $d^9$: 1 unpaired. {Ti^3+} $d^1$: 1 unpaired. Same moment, 1.73 BM.
> {Fe^2+} 4, {Fe^3+} 5. {Ni^2+} 2, {Co^2+} 3. {Cr^3+} 3, {Zn^2+} 0.
Q 260411M | Which set contains only paramagnetic ions?
= {Cr^3+}, {Fe^2+}, {Cu^2+}
- {Sc^3+}, {Ti^3+}, {V^3+} || {Zn^2+}, {Ni^2+}, {Co^2+} || {Cu+}, {Fe^3+}, {Mn^2+}
c @mu
> One ion with no unpaired electrons spoils the set.
> {Sc^3+} is $d^0$, {Zn^2+} is $d^{10}$, {Cu+} is $d^{10}$: diamagnetic.
> {Cr^3+} (3), {Fe^2+} (4) and {Cu^2+} (1) all have unpaired electrons.
Q 260513M | Which 3d ion forms colourless compounds?
= {Sc^3+}
- {Ti^3+} || {V^3+} || {Cr^3+}
c @col
> {Sc^3+} is $3d^0$. There is no d electron, so no d–d transition is possible: colourless.
> {Ti^3+}, {V^3+} and {Cr^3+} have $d^1$, $d^2$ and $d^3$: coloured.
Q 260512M | Which ion can show d–d transition and is paramagnetic?
= {Ni^2+}
- {Zn^2+} || {Sc^3+} || {Cu+}
c @col
> A partly filled d subshell with unpaired electrons is needed.
> {Ni^2+} is $3d^8$ with 2 unpaired electrons: both conditions are satisfied.
> {Zn^2+} and {Cu+} are $d^{10}$, {Sc^3+} is $d^0$.
Q 260420E | If a transition metal ion is colourless, its d subshell must be
= empty or completely filled
- half-filled only || filled with one electron || partly filled
c @col
> No colour means no d–d transition.
> With $d^0$ there is no electron to jump. With $d^{10}$ there is no empty place to jump into.
Q 260416M | The colour of compounds of transition metals is mainly due to
= the presence of unpaired d electrons and d–d transitions
- high density of the metal || large atomic size || the presence of 4s electrons
c @col
> In a compound the d orbitals split into two energy levels.
> An electron absorbs visible light and jumps from the lower to the higher level. The colour we see is the complementary colour of the light absorbed.
Q 260415E | Which element forms colourless compounds in its +3 state?
= La
- Ti || V || Fe
c @col
> {La^3+} has the xenon configuration: no d or f electrons, so it is colourless.
> {Ti^3+} $d^1$, {V^3+} $d^2$ and {Fe^3+} $d^5$ have unpaired d electrons.
Q 260413E | Which cation forms coloured compounds?
= {V^3+}
- {Sc^3+} || {Ti^4+} || {Zn^2+}
c @col
> {V^3+} is $3d^2$: d–d transition is possible, coloured.
> {Sc^3+} and {Ti^4+} are $d^0$, {Zn^2+} is $d^{10}$: colourless.
Q 250427E | Which pair of ions forms colourless compounds?
= {Ti^4+} and {Zn^2+}
- {Ti^3+} and {Zn^2+} || {Cu^2+} and {Cu+} || {Ni^2+} and {Sc^3+}
c @col
> {Ti^4+} is $3d^0$ and {Zn^2+} is $3d^{10}$: both colourless.
> Each of the other pairs has one coloured ion: {Ti^3+} (purple), {Cu^2+} (blue), {Ni^2+} (green).
Q 250426M | Which cation has zero magnetic moment?
= {Zn^2+}
- {Cu^2+} || {Fe^2+} || {Co^2+}
c @mu
> {Zn^2+} is $3d^{10}$: every electron is paired, $n=0$, $\mu=0$.
> {Cu^2+} has 1, {Fe^2+} 4 and {Co^2+} 3 unpaired electrons.
Q 250425E | Which ion has the highest spin-only magnetic moment?
= {Mn^2+}
- {Co^2+} || {Cr^3+} || {Fe^2+}
c @mu
> Unpaired electrons: {Mn^2+} 5, {Co^2+} 3, {Cr^3+} 3, {Fe^2+} 4.
> {Mn^2+} has the maximum, so $\mu=\sqrt{35}=5.92$ BM.

# properties | Properties, Alloys & Important Compounds
N <ul><li><b>Interstitial compounds:</b> hard, high melting, chemically inert, keep metallic conductivity (steel, TiC, {Fe3H}).</li><li><b>Catalysts:</b> Fe–Mo (Haber), {V2O5} (contact), Ni (hydrogenation), Co–Th (Fischer–Tropsch, synthetic gasoline).</li><li><b>Alloys:</b> brass = Cu + Zn; bronze = Cu + Sn; stainless steel = Fe + Cr + Ni; nichrome = Ni + Cr; cupronickel = Cu + Ni.</li></ul>
N <h4>{KMnO4} and {K2Cr2O7} as oxidising agents in acid</h4><p>{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O} (purple to colourless)<br>{Cr2O7^2- + 14H+ + 6e- -> 2Cr^3+ + 7H2O} (orange to green)</p>
N <h4>Iron in the blast furnace</h4><p>Haematite {Fe2O3} is reduced by CO. Limestone gives CaO, which removes silica as slag: {CaO + SiO2 -> CaSiO3}.</p>
F Permanganate (acid) :: \ce{MnO4-}\to\ce{Mn^2+},\quad5e^-
F Dichromate (acid) :: \ce{Cr2O7^2-}\to2\,\ce{Cr^3+},\quad6e^-
F Chromate–dichromate :: \ce{2CrO4^2- + 2H+ <=> Cr2O7^2- + H2O}
T Acid turns yellow chromate to orange dichromate; alkali turns it back. Cr stays +6 in both.
Q 260515E | The formation of interstitial compounds by transition metals is due to
= the presence of vacant spaces in the metal lattice that trap small atoms
- variable oxidation states || high ionisation enthalpy || unpaired d electrons
c @inter
> Metal atoms are packed as spheres, so small gaps (voids) remain.
> Small atoms such as H, C and N fit in these gaps and give interstitial compounds.
Q 260420M | Which catalyst is used in the Fischer–Tropsch process for making synthetic gasoline?
= Co–Th alloy
- {V2O5} || Finely divided Ni || Fe–Mo
c Transition metals are good catalysts because of variable oxidation states and large surface area.
> Fischer–Tropsch: Co–Th alloy.
> {V2O5}: contact process. Ni: hydrogenation of oils. Fe–Mo: Haber process.
Q 260416E | When KI reacts with acidified {K2Cr2O7}, the oxidation state of chromium in the final product is
= +3
- +6 || +2 || +4
c @red
> {K2Cr2O7 + 7H2SO4 + 6KI -> 4K2SO4 + Cr2(SO4)3 + 3I2 + 7H2O}
> In {Cr2(SO4)3}: $2x+3(-2)=0$, so $x=+3$.
Q P | The number of electrons gained by one {MnO4-} ion in acidic medium is
= 5
- 3 || 1 || 6
c @red
> Mn in {MnO4-} is +7. In acid it becomes {Mn^2+}, +2.
> Change $=7-2=5$ electrons. (In neutral medium it becomes {MnO2}, a gain of 3.)
Q P | On adding acid to a yellow solution of {K2CrO4}, the colour changes to orange because of the formation of
= {K2Cr2O7}
- {Cr2(SO4)3} || {CrO3} || {KCrO2}
c Chromate and dichromate ions change into each other with pH. Chromium stays +6 in both.
> {2CrO4^2- + 2H+ -> Cr2O7^2- + H2O}
> {CrO4^2-} is yellow, {Cr2O7^2-} is orange.

# lanthanoids | Lanthanoids
N <p>Ce (58) to Lu (71). Configuration $[\text{Xe}]4f^{1-14}5d^{0-1}6s^2$.</p><ul><li>+3 is common to all. <b>+4:</b> Ce, Pr, Nd, Tb, Dy. <b>+2:</b> Eu, Yb and some others.</li><li>{Ce^4+} is $f^0$, {Eu^2+} is $f^7$, {Yb^2+} and {Lu^3+} are $f^{14}$.</li><li>Pm (61) is the only radioactive lanthanoid (made artificially).</li></ul>
N <h4>Effects of lanthanoid contraction</h4><ul><li>Basic strength falls from {La(OH)3} (strongest) to {Lu(OH)3} (weakest).</li><li>4d and 5d elements of the same group have nearly equal size: Zr/Hf, Nb/Ta.</li></ul>
F Configuration :: [\text{Xe}]\,4f^{1-14}\,5d^{0-1}\,6s^2
F Size of Ln³⁺ :: \text{La}^{3+}>\cdots>\text{Lu}^{3+}
T La → Lu: size decreases, basic strength decreases, covalent character increases.
Q 260520M | Among Ce, Pr, Nd, Pm, Sm, Eu, Gd, Tb and Dy, how many show the +4 oxidation state?
= 5
- 3 || 4 || 7
c @ln
> +4 is shown by Ce, Pr, Nd, Tb and Dy.
> Pm, Sm, Eu and Gd do not show it. So the number is 5.
Q 260512M | The electronic configuration of lanthanum (Z = 57) is
= $[\text{Xe}]\,5d^1\,6s^2$
- $[\text{Xe}]\,4f^1\,6s^2$ || $[\text{Xe}]\,4f^1\,5d^1\,6s^1$ || $[\text{Xe}]\,5d^2\,6s^1$
c Xenon has Z = 54, so lanthanum has 3 electrons after the xenon core.
> Two electrons go to 6s.
> The third enters 5d, not 4f, because 5d is slightly lower in energy at this point: $[\text{Xe}]5d^16s^2$.
Q 260418E | Which lanthanoid has the $4f^{14}$ configuration in its +3 state?
= Lu
- Yb || Gd || Eu
c @ln
> Lu (Z = 71): $4f^{14}5d^16s^2$. {Lu^3+}: $4f^{14}$.
> {Yb^3+} is $4f^{13}$, {Gd^3+} is $4f^7$ and {Eu^3+} is $4f^6$.
! Yb has $4f^{14}$ in its <b>+2</b> state.
Q 260415M | The main cause of lanthanoid contraction is
= poor shielding of the outer electrons by 4f electrons
- strong shielding by 4f electrons || decrease in nuclear charge || filling of the 5d subshell
c @lc
> From element to element one proton and one 4f electron are added.
> 4f orbitals are spread out and shield poorly, so the outer electrons feel a stronger pull and come closer. The size decreases.
Q 260413M | Which element is doped in the fibre amplifiers used in optical communication?
= Erbium
- Cerium || Lutetium || Promethium
c Lanthanoid ions have sharp f–f transitions, which makes them useful in lasers and amplifiers.
> Erbium ions emit light at the wavelength used in optical fibres.
> So erbium-doped fibre amplifiers are used to strengthen the signal.
Q 260411E | Which lanthanoid is radioactive?
= Promethium
- Neodymium || Samarium || Europium
c @ln
> Promethium (Z = 61) has no stable isotope and does not occur naturally in usable amount.
Q 250427E | Which hydroxide is the strongest base?
= {La(OH)3}
- {Lu(OH)3} || {Gd(OH)3} || {Ce(OH)3}
c @lc
> The size of {Ln^3+} decreases from La to Lu.
> The largest ion, {La^3+}, holds {OH-} least tightly, so {La(OH)3} gives {OH-} most easily.
Q 250426E | The number of unpaired electrons in the f orbitals of {Lu^3+} is
= 0
- 1 || 7 || 14
c @ln
> {Lu^3+} is $4f^{14}$.
> 7 orbitals hold 14 electrons as 7 pairs, so there is no unpaired electron.
! 14 is the number of electrons, not of <b>unpaired</b> electrons.
Q 250426M | Which lanthanoid shows a +4 state with $f^0$ configuration?
= Ce
- Tb || Eu || Yb
c @ln
> Ce: $4f^15d^16s^2$. Losing 4 electrons gives {Ce^4+} with $4f^0$ (xenon core).
> {Tb^4+} is $4f^7$. Eu and Yb show +2.
Q 250425E | Which lanthanoid has the smallest ionic size in the +3 state?
= Lu
- La || Gd || Ce
c @lc
> Size decreases steadily from La to Lu.
> Lu is the last lanthanoid, so {Lu^3+} is the smallest.

# actinoids | Actinoids
N <p>Th (90) to Lr (103). Configuration $[\text{Rn}]5f^{0-14}6d^{0-2}7s^2$. All are radioactive. Elements after U (92) are man-made (transuranic). Elements after Lr (Z = 104 onward) are post-actinoids.</p><table><tr><th></th><th>Lanthanoids</th><th>Actinoids</th></tr><tr><td>Filling</td><td>4f</td><td>5f</td></tr><tr><td>States</td><td>Mostly +3 (some +2, +4)</td><td>+3 to +7</td></tr><tr><td>Radioactive</td><td>Only Pm</td><td>All</td></tr><tr><td>Contraction per element</td><td>Smaller</td><td>Larger (5f shields less)</td></tr></table>
F Configuration :: [\text{Rn}]\,5f^{0-14}\,6d^{0-2}\,7s^2
F Shielding order :: s>p>d>f\ \text{and}\ 4f>5f
T Actinoid question? The answer is usually about 5f: poorer shielding, or energy close to 6d and 7s.
Q 260419E | Which of the following is NOT an inner transition element?
= Hf
- Ce || U || Lu
c Inner transition elements are the 4f (Z = 58–71) and 5f (Z = 90–103) series.
> Ce is 58 and Lu is 71: lanthanoids. U is 92: actinoid.
> Hf is Z = 72: a 5d transition element.
Q 260418M | Which actinoid has the smallest ionic size in the +3 state?
= Lr
- Th || U || Am
c In the actinoids the size decreases with increasing atomic number because of poor shielding by 5f electrons (actinoid contraction).
> The last element of the series has the highest nuclear charge.
> Lr (Z = 103) is the last, so {Lr^3+} is the smallest.
Q 260417E | The atomic number of the first post-actinoid element is
= 104
- 103 || 90 || 92
c @an
> The actinoid series ends at lawrencium, Z = 103.
> The next element is rutherfordium, Z = 104.
Q 260415M | Actinoids show a larger number of oxidation states than lanthanoids because
= 5f, 6d and 7s subshells have comparable energies
- 5f electrons shield very strongly || actinoids are radioactive || actinoids have larger atomic mass
c @an
> When energies are close, electrons from all three subshells can take part in bonding.
> In lanthanoids 4f lies much deeper, so mostly 3 electrons are lost.
Q 250505E | Which of the following is an inner transition element?
= Th
- Hf || Zr || Ta
c Inner transition elements are the 4f (Z = 58–71) and 5f (Z = 90–103) series.
> Th has Z = 90: the first actinoid.
> Zr (40), Hf (72) and Ta (73) are d-block elements.
""")
# ── more dated PYQs and practice sets ──
from math import sqrt
IO = {'{Ti^3+}': (22, 1), '{V^3+}': (23, 2), '{V^2+}': (23, 3), '{Cr^2+}': (24, 4), '{Cr^3+}': (24, 3), '{Mn^2+}': (25, 5), '{Mn^3+}': (25, 4), '{Fe^2+}': (26, 6), '{Fe^3+}': (26, 5), '{Co^2+}': (27, 7), '{Co^3+}': (27, 6), '{Ni^2+}': (28, 8), '{Cu^2+}': (29, 9), '{Zn^2+}': (30, 10), '{Sc^3+}': (21, 0), '{Cu+}': (29, 10)}
un = lambda d: d if d <= 5 else 10 - d
C.ask('config', 'The outer electronic configuration of @ is', {f'{k} (Z = {z})': (f'$3d^{{{d}}}$' if d else '$3d^0$', f'Write the atom first: Z = {z}, [Ar] core 18. > Remove the 4s electrons first, then 3d. > Left: $3d^{{{d}}}$.') for k, (z, d) in IO.items()}, '@ion')
C.ask('magnetic', 'The number of unpaired electrons in @ is', {f'{k} (Z = {z})': (str(un(d)), f'{k} is $3d^{{{d}}}$. > Put one electron in each of the five boxes, then pair. > Unpaired electrons = {un(d)}.') for k, (z, d) in IO.items()}, '@ion', codes={'{Cr^3+} (Z = 24)': ''.strip() or 'P'})
MU = lambda x: '0 BM' if x == 0 else f'{sqrt(x * (x + 2)):.2f} BM'
C.ask('magnetic', 'The spin-only magnetic moment of @ is', {f'{k} (Z = {z})': (MU(un(d)), f'{k} is $3d^{{{d}}}$, so unpaired electrons $n={un(d)}$. > $\\mu=\\sqrt{{{un(d)}\\times{un(d) + 2}}}=\\sqrt{{{un(d) * (un(d) + 2)}}}$ > $\\mu={MU(un(d))[:-3]}$ BM') for k, (z, d) in IO.items()}, '@mu', f=r'$\mu=\sqrt{n(n+2)}\ \text{BM}$', codes={'{Ni^2+} (Z = 28)': '210923E', '{Cr^3+} (Z = 24)': '201015E'})
for m, x in [(1.73, 1), (2.83, 2), (3.87, 3), (4.90, 4), (5.92, 5)]: C.add('magnetic', '210921M' if x == 1 and False else 'P', f'A transition metal ion has a magnetic moment of {m:.2f} BM. The number of unpaired electrons is', str(x), [str(y) for y in range(1, 6) if y != x][:3], '@mu', r'$\mu=\sqrt{n(n+2)}$', [f'${m:.2f}^2\\approx{x * (x + 2)}$', f'$n(n+2)={x * (x + 2)}={x}\\times{x + 2}$, so $n={x}$.'])
C.add('magnetic', '210921M', 'The spin-only magnetic moment of a species with one unpaired electron is', '1.73 BM', ['2.83 BM', '1.00 BM', '3.87 BM'], '@mu', r'$\mu=\sqrt{n(n+2)}$', ['$n=1$', r'$\mu=\sqrt{1\times3}=1.73$ BM'])
CO = {'coloured': {f'{k}': f'$3d^{{{d}}}$, d–d transition possible, coloured' for k, (z, d) in IO.items() if 0 < d < 10}, 'colourless': {'{Sc^3+}': '$3d^0$, no d electron, colourless', '{Zn^2+}': '$3d^{10}$, d subshell full, colourless', '{Cu+}': '$3d^{10}$, d subshell full, colourless', '{Ti^4+}': '$3d^0$, no d electron, colourless'}}
C.pick('magnetic', 'Which ion will NOT form coloured compounds?', CO, 'colourless', '@col', codes='210924E', extra=3); C.pick('magnetic', 'Which ion forms coloured aqueous solutions?', CO, 'coloured', '@col', extra=5)
FE = {'ferromagnetic': {'Fe': 'strongly attracted by a magnet', 'Co': 'strongly attracted by a magnet', 'Ni': 'strongly attracted by a magnet'}, 'no': {'Cu': 'no unpaired d electron, not ferromagnetic', 'Zn': 'no unpaired electron, not ferromagnetic', 'Cr': 'not ferromagnetic', 'Mn': 'not ferromagnetic'}}
C.pick('properties', 'Which element is ferromagnetic?', FE, 'ferromagnetic', 'Among the 3d elements only Fe, Co and Ni are ferromagnetic.', codes='210923M 210921E', extra=1)
AL = {'Brass': ('Cu + Zn', 'Brass is an alloy of copper and zinc.'), 'Bronze': ('Cu + Sn', 'Bronze is an alloy of copper and tin.'), 'Nichrome': ('Ni + Cr', 'Nichrome is used in heating coils.'), 'Stainless steel': ('Fe + Cr + Ni', 'Chromium and nickel stop rusting.'), 'Cupronickel': ('Cu + Ni', 'It resists sea water, so it is used in ships.'), 'German silver': ('Cu + Zn + Ni', 'It has no silver in spite of its name.')}
C.ask('properties', 'The metals present in @ are', AL, 'An alloy is a homogeneous mixture of a metal with other elements.')
RC = {'Haber process ({NH3})': ('Fe with Mo', 'Iron is the catalyst, molybdenum helps it.'), 'Contact process ({H2SO4})': ('{V2O5}', '{2SO2 + O2 ->[V2O5] 2SO3}'), 'Hydrogenation of vegetable oils': ('Finely divided Ni', 'Nickel holds {H2} on its surface.'), 'Fischer–Tropsch process (gasoline)': ('Co–Th alloy', 'It changes water gas into petrol.'), 'Decomposition of {KClO3}': ('{MnO2}', '{2KClO3 ->[MnO2] 2KCl + 3O2}')}
C.ask('properties', 'The catalyst used in the @ is', {k[0].lower() + k[1:] if not k.startswith(('Haber', 'Fischer')) else k: v for k, v in RC.items()}, 'Transition metals and their compounds are good catalysts because of variable oxidation states.')
OS = {'{KMnO4}': ('+7', '$1+x+4(-2)=0$'), '{K2MnO4}': ('+6', '$2+x+4(-2)=0$'), '{MnO2}': ('+4', '$x+2(-2)=0$'), '{K2Cr2O7}': ('+6', '$2+2x+7(-2)=0$'), '{Cr2O3}': ('+3', '$2x+3(-2)=0$'), '{V2O5}': ('+5', '$2x+5(-2)=0$'), '{TiCl4}': ('+4', '$x+4(-1)=0$'), '{MnSO4}': ('+2', '{SO4} is −2, so $x-2=0$'), '{OsO4}': ('+8', '$x+4(-2)=0$')}
C.ask('config', 'The oxidation state of the metal (Mn, Cr, V, Ti or Os) in @ is', {k: (a, f'{b} > $x={a}$') for k, (a, b) in OS.items()}, 'Oxidation states add up to zero in a compound. Take O = −2, Cl = −1, K = +1.')
BL = {'transition element (d-block)': {'Mo': '4d series', 'Ta': '5d series', 'Hf': '5d series', 'Ti': '3d series', 'W': '5d series'}, 'lanthanoid': {'Ce': 'Z = 58, 4f', 'Nd': 'Z = 60, 4f', 'Gd': 'Z = 64, 4f', 'Er': 'Z = 68, 4f', 'Yb': 'Z = 70, 4f'}, 'actinoid': {'Th': 'Z = 90, 5f', 'U': 'Z = 92, 5f', 'Pu': 'Z = 94, 5f', 'Cm': 'Z = 96, 5f', 'Am': 'Z = 95, 5f'}}
C.pick('lanthanoids', 'Which element belongs to the lanthanoids (first inner transition series)?', BL, 'lanthanoid', '@ln', codes='201016E', extra=3); C.pick('actinoids', 'Which of the following is an actinoid?', BL, 'actinoid', '@an', codes='220805M', extra=3); C.pick('config', 'Which of the following is a d-block transition element?', BL, 'transition element (d-block)', '@tm', extra=3)
for t, cd, q, r_, w, c, st in [
 ('config', '220806M', 'The number of unpaired d electrons in Cr (Z = 24) that gives it extra stability is', '5', ['4', '6', '3'], '@conf', ['Cr is $3d^54s^1$.', 'The half-filled 3d subshell has 5 unpaired electrons.']),
 ('config', '220806M', 'The outer electronic configuration of the first element of the first transition series is', '$3d^14s^2$', ['$3d^24s^2$', '$3d^{10}4s^2$', '$3d^14s^1$'], '@conf', ['The first element is scandium, Z = 21.', '$21-18=3$ outer electrons: $3d^14s^2$.']),
 ('config', '220807E', 'Which element shows only the +2 common oxidation state?', 'Zn', ['Fe', 'Mn', 'Cu'], '@ox', ['Zn is $3d^{10}4s^2$ and loses only its two 4s electrons.', 'Fe, Mn and Cu show variable states.']),
 ('config', '210922M', 'Which element shows oxidation states from +2 to +7?', 'Mn', ['Cr', 'Fe', 'V'], '@ox', ['Mn is $3d^54s^2$ with 7 outer electrons.', 'It shows +2, +3, +4, +5, +6 and +7.']),
 ('config', '201019M', 'The highest oxidation state shown by any transition element is', '+8', ['+7', '+6', '+5'], '@ox', ['Osmium and ruthenium show +8.', 'Example: {OsO4}, $x-8=0$.']),
 ('config', '210920M', 'Which element has a completely filled 4d subshell?', 'Pd', ['Mo', 'Nb', 'Zr'], '@conf', ['Pd (Z = 46) is $[\\text{Kr}]4d^{10}5s^0$.', 'Mo is $4d^55s^1$, Nb $4d^45s^1$ and Zr $4d^25s^2$.']),
 ('properties', '210921E', 'Which property is NOT shown by interstitial compounds?', 'They are chemically more reactive than the parent metal', ['They are very hard', 'They have high melting points', 'They conduct electricity'], '@inter', ['Interstitial compounds are chemically inert, so the first statement is wrong.', 'They are hard, high melting and keep metallic conductivity.']),
 ('properties', '201014M', 'When {SO2} is passed through acidified {K2Cr2O7}, chromium is', 'reduced from +6 to +3', ['oxidised from +3 to +6', 'reduced from +6 to +2', 'not changed in oxidation state'], '@red', ['{K2Cr2O7 + H2SO4 + 3SO2 -> K2SO4 + Cr2(SO4)3 + H2O}', 'Cr goes from +6 (orange) to +3 (green): reduction.']),
 ('properties', '190502E', '{MnO2} is fused with KOH and {KClO3}. The product is', '{K2MnO4}', ['{KMnO4}', '{Mn2O3}', '{MnCl2}'], '@red', ['{3MnO2 + 6KOH + KClO3 -> 3K2MnO4 + KCl + 3H2O}', 'The green mass is potassium manganate, Mn = +6.']),
 ('properties', '190502M', 'The charges on chromate and dichromate ions are respectively', '−2 and −2', ['−1 and −2', '−2 and −1', '−2 and −3'], 'The charge is the sum of oxidation states. Cr = +6, O = −2.', ['{CrO4^2-}: $6-8=-2$', '{Cr2O7^2-}: $12-14=-2$']),
 ('properties', '201015M', 'The charge and magnetic nature of the manganate ion are', '−2 and paramagnetic', ['−1 and paramagnetic', '−2 and diamagnetic', '−1 and diamagnetic'], '@mu', ['Manganate is {MnO4^2-}, Mn = +6.', 'Mn(+6) is $3d^1$: 1 unpaired electron, paramagnetic.', 'Permanganate {MnO4-} is $3d^0$ and diamagnetic.']),
 ('properties', '190503M', 'The shape and magnetic nature of the permanganate ion are', 'tetrahedral and diamagnetic', ['tetrahedral and paramagnetic', 'square planar and diamagnetic', 'octahedral and paramagnetic'], '@mu', ['Mn is joined to 4 O atoms: tetrahedral.', 'Mn(+7) is $3d^0$: no unpaired electron, diamagnetic.']),
 ('lanthanoids', '220806E', 'Which lanthanoid has the most stable +2 oxidation state?', 'Eu', ['Ce', 'Lu', 'Nd'], '@ln', ['{Eu^2+} is $4f^7$, half-filled and stable.', 'Ce prefers +4 besides +3.']),
 ('lanthanoids', '210922E', 'Which lanthanoid has a half-filled 4f subshell in both the expected and the observed configurations?', 'Eu', ['Gd', 'Ce', 'Yb'], '@ln', ['Eu (Z = 63) is $4f^76s^2$, expected and observed.', 'Gd is expected $4f^8$ but observed $4f^75d^1$.']),
 ('lanthanoids', '201013E', 'Which lanthanoid has the smallest atomic size?', 'Lu', ['La', 'Ce', 'Eu'], '@lc', ['Size decreases from La to Lu.', 'Lu is the last, so it is the smallest.']),
 ('lanthanoids', '220805E', 'The number of unpaired f electrons in {Lu^3+} (Z = 71) is', '0', ['1', '7', '14'], '@ln', ['{Lu^3+} is $4f^{14}$: all paired.']),
 ('lanthanoids', '210924E', 'Which element forms colourless compounds in its +3 state?', 'Lu', ['Nd', 'Pr', 'Er'], '@ln', ['{Lu^3+} is $4f^{14}$: no f–f transition is possible.', 'The others have partly filled 4f subshells.']),
 ('lanthanoids', '201014M', 'The correct decreasing order of ionic radii is', '{La^3+} > {Ce^3+} > {Gd^3+} > {Lu^3+}', ['{Lu^3+} > {Gd^3+} > {Ce^3+} > {La^3+}', '{Ce^3+} > {La^3+} > {Gd^3+} > {Lu^3+}', '{Gd^3+} > {La^3+} > {Ce^3+} > {Lu^3+}'], '@lc', ['Radius falls with atomic number.', 'Z: La 57, Ce 58, Gd 64, Lu 71.']),
 ('lanthanoids', '201013E', 'Which pair does NOT represent chemical twins?', 'Zn and Hg', ['Zr and Hf', 'Nb and Ta', 'Mo and W'], '@lc', ['Because of lanthanoid contraction, 4d and 5d elements of a group have nearly equal size.', 'Zr/Hf, Nb/Ta and Mo/W are such pairs. Zn is a 3d element and much smaller than Hg.']),
 ('actinoids', '190503M', 'The highest oxidation state shown by plutonium (Z = 94) is', '+7', ['+4', '+5', '+3'], '@an', ['5f, 6d and 7s electrons can all take part.', 'Np and Pu show states up to +7.']),
 ('actinoids', '201019M', 'The highest oxidation state shown by the actinoids is', '+7', ['+8', '+4', '+3'], '@an', ['Np and Pu show +7.', 'Lanthanoids go only up to +4.'])]:
    C.add(t, cd, q, r_, w, c, None, st)
for q, r_, w, c, st in [('The size of 4d and 5d elements of the same group is nearly equal because of', 'lanthanoid contraction', ['actinoid contraction', 'inert pair effect', 'strong shielding by 4f electrons'], '@lc', ['14 lanthanoids come before Hf.', 'The steady decrease in size cancels the expected increase from 4d to 5d.']), ('From {La(OH)3} to {Lu(OH)3}, basic strength', 'decreases', ['increases', 'remains the same', 'first increases then decreases'], '@lc', ['The {Ln^3+} ion becomes smaller.', 'A smaller ion holds {OH-} more tightly, so basic strength falls.']), ('The common oxidation state of lanthanoids is', '+3', ['+2', '+4', '+1'], '@ln', ['They lose two 6s electrons and one 5d or 4f electron.']), ('{Ce^4+} is stable because it has', 'the noble gas configuration of xenon', ['a half-filled 4f subshell', 'a completely filled 4f subshell', 'a half-filled 5d subshell'], '@ln', ['Ce: $4f^15d^16s^2$.', 'Loss of 4 electrons leaves the Xe core: $4f^0$.'])]:
    C.add('lanthanoids', 'P', q, r_, w, c, None, st)
# ── end of sets ──
C.bank('Transition and Inner Transition Elements', {'Magnetic moment': ('magnetic', '@mu'), 'Lanthanoid contraction': ('lanthanoids', '@lc'), 'Potassium permanganate': ('properties', 'Oxidation states add up to the charge on the species. K = +1 and O = −2.'), 'Colour of ions': ('magnetic', '@col'), 'Electronic configuration': ('magnetic', '@col'),
       'Lanthanoids': ('lanthanoids', '@ln'), 'Lanthanoid and actinoid contraction': ('actinoids', '@an'), 'Lanthanoids and actinoids': ('actinoids', '@an'), 'Physical properties of 3d elements': ('properties', 'Melting point depends on the strength of metallic bonding, which rises with the number of unpaired d electrons and falls towards the end of the series.'),
       'Alloys': ('properties', 'An alloy is a homogeneous mixture of a metal with other metals or non-metals.'), 'Inner transition elements': ('actinoids', '@an'), 'Magnetic properties': ('properties', 'Only Fe, Co and Ni in the 3d series are ferromagnetic: strongly attracted by a magnet.'), 'Position in periodic table': ('config', '@tm')})
C.write()
