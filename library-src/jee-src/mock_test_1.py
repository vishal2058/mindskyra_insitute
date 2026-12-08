#!/usr/bin/env python3
"""JEE (Main) 2027 Paper 1 — Full Mock Test 1 (static page with test engine).

75 original questions written on the JEE (Main) pattern (not copied from any past paper).
Chapter spread follows recent JEE Main weightage across all 54 units of the 2027 syllabus.
Pattern (NTA Information Bulletin 2027): per subject 20 MCQ + 5 numerical (integer), +4 / −1 for both, 3 hours, 300 marks.

Each question: (unit, difficulty, statement, correct, [3 wrong options] or None for numerical, [solution steps])
Run: python3 mock_test_1.py   → writes /jee-main/mock-test-1.html
"""
import json, os, random, subprocess, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SYL = json.load(open(os.path.join(ROOT, "exam-data", "jee-main", "syllabus-2027.json")))
UNIT = {s["name"]: {u["n"]: u["title"] for u in s["units"]} for s in SYL["subjects"]}

PHYSICS = [
 (1, "M", r"In the relation $P=\dfrac{a-t^2}{b\,x}$, $P$ is pressure, $x$ is distance and $t$ is time. The dimensions of $b$ are",
  r"$[M^{-1}L^0T^4]$", [r"$[MLT^{-2}]$", r"$[M^{-1}LT^{2}]$", r"$[MT^{-4}]$"],
  [r"$a$ is subtracted from $t^2$, so $[a]=[T^2]$.", r"$P=\dfrac{a}{bx}\Rightarrow [b]=\dfrac{[T^2]}{[P][L]}=\dfrac{T^2}{ML^{-1}T^{-2}\cdot L}=M^{-1}T^{4}$."]),
 (2, "E", r"A ball is projected at $60^\circ$ to the horizontal. The ratio of its maximum height to its horizontal range is",
  r"$\dfrac{\sqrt3}{4}$", [r"$\dfrac{4}{\sqrt3}$", r"$\dfrac{\sqrt3}{2}$", r"$\dfrac14$"],
  [r"$H=\dfrac{u^2\sin^2\theta}{2g}$, $R=\dfrac{2u^2\sin\theta\cos\theta}{g}$.", r"$\dfrac HR=\dfrac{\tan\theta}{4}=\dfrac{\sqrt3}{4}$."]),
 (3, "E", r"A curve of radius $90\ \text{m}$ is banked with $\tan\theta=0.4$. The speed at which a car needs no friction to go round it is ($g=10\ \text{m/s}^2$)",
  r"$6\sqrt{10}\ \text{m/s}$", [r"$3\sqrt{10}\ \text{m/s}$", r"$30\ \text{m/s}$", r"$6\sqrt5\ \text{m/s}$"],
  [r"With no friction, $\tan\theta=\dfrac{v^2}{rg}$.", r"$v=\sqrt{rg\tan\theta}=\sqrt{90\times10\times0.4}=\sqrt{360}=6\sqrt{10}\ \text{m/s}$."]),
 (4, "M", r"A ball of mass $m$ moving with speed $u$ collides head-on and elastically with a stationary ball of mass $2m$. The fraction of kinetic energy transferred to the second ball is",
  r"$\dfrac89$", [r"$\dfrac19$", r"$\dfrac23$", r"$\dfrac13$"],
  [r"Elastic collision: $v_2=\dfrac{2m_1}{m_1+m_2}u=\dfrac{2u}{3}$.", r"$\dfrac{\tfrac12(2m)(4u^2/9)}{\tfrac12mu^2}=\dfrac89$."]),
 (5, "M", r"A solid sphere rolls without slipping down an incline of $30^\circ$. Its acceleration is ($g=10\ \text{m/s}^2$)",
  r"$\dfrac{25}{7}\ \text{m/s}^2$", [r"$\dfrac52\ \text{m/s}^2$", r"$\dfrac{10}{3}\ \text{m/s}^2$", r"$5\ \text{m/s}^2$"],
  [r"Rolling: $a=\dfrac{g\sin\theta}{1+k^2/R^2}$; for a solid sphere $\dfrac{k^2}{R^2}=\dfrac25$.", r"$a=\dfrac{10\times\tfrac12}{7/5}=\dfrac{25}{7}\ \text{m/s}^2$."]),
 (5, "M", r"A disc rotating freely with angular speed $\omega$ has a second identical, non-rotating disc gently placed on it coaxially. They finally rotate together. The fraction of the initial kinetic energy lost is",
  r"$\dfrac12$", [r"$\dfrac14$", r"$\dfrac34$", r"zero"],
  [r"No external torque: $I\omega=2I\omega'\Rightarrow\omega'=\dfrac\omega2$.", r"$K_f=\tfrac12(2I)\dfrac{\omega^2}{4}=\dfrac{I\omega^2}{4}=\dfrac12K_i$, so half is lost."]),
 (6, "M", r"Let $h$ be the height above the Earth’s surface and $d$ the depth below it at which the acceleration due to gravity becomes $\dfrac g4$. Then $h:d$ is",
  r"$4:3$", [r"$3:4$", r"$1:1$", r"$2:3$"],
  [r"Height: $\dfrac{g}{(1+h/R)^2}=\dfrac g4\Rightarrow h=R$.", r"Depth: $g\left(1-\dfrac dR\right)=\dfrac g4\Rightarrow d=\dfrac{3R}{4}$. So $h:d=4:3$."]),
 (7, "M", r"Two identical rain drops, each falling with terminal velocity $v$, merge into one drop. The terminal velocity of the bigger drop is",
  r"$2^{2/3}v$", [r"$2v$", r"$2^{1/3}v$", r"$4v$"],
  [r"Terminal velocity $v\propto r^2$.", r"Volume doubles, so $r'=2^{1/3}r$ and $v'=2^{2/3}v$."]),
 (7, "M", r"Two rods of equal length and equal cross-section, with thermal conductivities $K$ and $2K$, are joined end to end. The equivalent thermal conductivity of the combination is",
  r"$\dfrac{4K}{3}$", [r"$\dfrac{3K}{2}$", r"$\dfrac{3K}{4}$", r"$\dfrac{2K}{3}$"],
  [r"Series: thermal resistances add, $\dfrac{L}{KA}+\dfrac{L}{2KA}=\dfrac{3L}{2KA}$.", r"Set equal to $\dfrac{2L}{K_{eq}A}$: $K_{eq}=\dfrac{4K}{3}$."]),
 (8, "E", r"A monatomic ideal gas ($\gamma=\tfrac53$) is compressed adiabatically to $\tfrac18$ of its volume. The ratio of final to initial absolute temperature is",
  r"$4$", [r"$8$", r"$2$", r"$16$"],
  [r"Adiabatic: $TV^{\gamma-1}=$ constant.", r"$\dfrac{T_2}{T_1}=\left(\dfrac{V_1}{V_2}\right)^{2/3}=8^{2/3}=4$."]),
 (9, "E", r"The temperature at which oxygen molecules have the same rms speed as hydrogen molecules at $300\ \text{K}$ is",
  r"$4800\ \text{K}$", [r"$1200\ \text{K}$", r"$600\ \text{K}$", r"$9600\ \text{K}$"],
  [r"$v_{rms}=\sqrt{\dfrac{3RT}{M}}$, so equal speeds need equal $\dfrac TM$.", r"$\dfrac{T}{32}=\dfrac{300}{2}\Rightarrow T=4800\ \text{K}$."]),
 (10, "E", r"A particle executes SHM with amplitude $A$. At displacement $\dfrac A2$, the ratio of its kinetic energy to potential energy is",
  r"$3:1$", [r"$1:3$", r"$1:1$", r"$2:1$"],
  [r"$K=\tfrac12k(A^2-x^2)$, $U=\tfrac12kx^2$.", r"At $x=\dfrac A2$: $\dfrac KU=\dfrac{A^2-A^2/4}{A^2/4}=3$."]),
 (11, "M", r"A point charge $q$ is placed at one corner of a cube. The electric flux through the whole surface of the cube is",
  r"$\dfrac{q}{8\varepsilon_0}$", [r"$\dfrac{q}{6\varepsilon_0}$", r"$\dfrac{q}{24\varepsilon_0}$", r"$\dfrac{q}{\varepsilon_0}$"],
  [r"Eight such cubes would enclose the charge symmetrically.", r"So one cube gets $\dfrac18$ of the total flux $\dfrac{q}{\varepsilon_0}$."]),
 (11, "E", r"A charged parallel-plate capacitor storing energy $U$ is disconnected from the battery. A slab of dielectric constant $K$ then fills the gap. The stored energy becomes",
  r"$\dfrac UK$", [r"$KU$", r"$U$", r"$\dfrac{U}{K^2}$"],
  [r"Disconnected: charge $Q$ stays the same; $C\to KC$.", r"$U=\dfrac{Q^2}{2C}\to\dfrac{Q^2}{2KC}=\dfrac UK$."]),
 (12, "M", r"A wire of resistance $16\ \Omega$ is drawn out so that its radius becomes half. Its new resistance is",
  r"$256\ \Omega$", [r"$64\ \Omega$", r"$32\ \Omega$", r"$128\ \Omega$"],
  [r"Volume is constant: radius halves → area $\tfrac14$ → length $\times4$.", r"$R=\rho\dfrac LA\to\rho\dfrac{4L}{A/4}=16R=256\ \Omega$."]),
 (13, "M", r"An electron and a proton with equal kinetic energies enter a uniform magnetic field at right angles. The ratio of their path radii $r_e:r_p$ is",
  r"$\sqrt{m_e/m_p}$", [r"$m_e/m_p$", r"$\sqrt{m_p/m_e}$", r"$1$"],
  [r"$r=\dfrac{mv}{qB}=\dfrac{\sqrt{2mK}}{qB}$.", r"Same $K$ and same $|q|$: $r\propto\sqrt m$."]),
 (13, "E", r"A galvanometer of resistance $50\ \Omega$ gives full-scale deflection at $5\ \text{mA}$. To use it as a voltmeter of range $10\ \text{V}$, the resistance to connect in series is",
  r"$1950\ \Omega$", [r"$2000\ \Omega$", r"$2050\ \Omega$", r"$1900\ \Omega$"],
  [r"$V=I_g(G+R)$.", r"$R=\dfrac{10}{0.005}-50=2000-50=1950\ \Omega$."]),
 (14, "M", r"A series LCR circuit with $R=10\ \Omega$ and $X_L=X_C=20\ \Omega$ is connected to a $220\ \text{V}$ (rms) supply. The rms voltage across the inductor is",
  r"$440\ \text{V}$", [r"$220\ \text{V}$", r"zero", r"$110\ \text{V}$"],
  [r"$X_L=X_C$: resonance, so $Z=R=10\ \Omega$ and $I=22\ \text{A}$.", r"$V_L=IX_L=22\times20=440\ \text{V}$ — more than the supply voltage, which is possible at resonance."]),
 (15, "E", r"Which arrangement of electromagnetic radiations is in order of increasing wavelength?",
  r"γ-rays, X-rays, ultraviolet, visible", [r"X-rays, γ-rays, visible, ultraviolet", r"visible, ultraviolet, X-rays, γ-rays", r"ultraviolet, γ-rays, X-rays, visible"],
  [r"Wavelength increases from γ-rays → X-rays → UV → visible → IR → microwaves → radio waves."]),
 (16, "E", r"In Young’s double-slit experiment the fringe width in air is $\beta$. If the whole apparatus is immersed in water ($\mu=\tfrac43$), the fringe width becomes",
  r"$\dfrac{3\beta}{4}$", [r"$\dfrac{4\beta}{3}$", r"$\beta$", r"$\dfrac{9\beta}{16}$"],
  [r"$\beta=\dfrac{\lambda D}{d}$ and in water $\lambda'=\dfrac\lambda\mu$.", r"$\beta'=\dfrac\beta\mu=\dfrac{3\beta}{4}$."]),
 # ── Section B (integer answers) ──
 (16, "E", r"An object is placed $30\ \text{cm}$ in front of a convex lens of focal length $20\ \text{cm}$. The distance (in cm) of the image from the lens is ______.",
  "60", None, [r"$\dfrac1v-\dfrac1u=\dfrac1f$ with $u=-30$, $f=20$.", r"$\dfrac1v=\dfrac1{20}-\dfrac1{30}=\dfrac1{60}\Rightarrow v=60\ \text{cm}$."]),
 (17, "E", r"Light of wavelength $248\ \text{nm}$ falls on a metal of work function $2\ \text{eV}$. The stopping potential (in volt) is ______. (Take $hc=1240\ \text{eV nm}$.)",
  "3", None, [r"$E=\dfrac{1240}{248}=5\ \text{eV}$.", r"$eV_0=E-\phi=5-2=3\ \text{eV}\Rightarrow V_0=3\ \text{V}$."]),
 (18, "E", r"Hydrogen atoms are excited to the $n=5$ level. The maximum number of different spectral lines they can emit while returning to the ground state is ______.",
  "10", None, [r"Number of lines $=\dfrac{n(n-1)}{2}$.", r"$\dfrac{5\times4}{2}=10$."]),
 (19, "M", r"A $5\ \text{V}$ Zener diode is used with a series resistance of $500\ \Omega$, an input of $15\ \text{V}$ and a load of $1\ \text{k}\Omega$ across the Zener. The current (in mA) through the Zener diode is ______.",
  "15", None, [r"Series current $=\dfrac{15-5}{500}=20\ \text{mA}$; load current $=\dfrac{5}{1000}=5\ \text{mA}$.", r"Zener current $=20-5=15\ \text{mA}$."]),
 (20, "M", r"A screw gauge has pitch $0.5\ \text{mm}$ and $50$ circular-scale divisions. It has a positive zero error of $3$ divisions. For a wire, the main scale reads $3\ \text{mm}$ and the circular scale reads $35$ divisions. If the corrected diameter is $x\times10^{-2}\ \text{mm}$, then $x$ is ______.",
  "332", None, [r"Least count $=\dfrac{0.5}{50}=0.01\ \text{mm}$.", r"Diameter $=3+35(0.01)-3(0.01)=3.32\ \text{mm}=332\times10^{-2}\ \text{mm}$."]),
]

CHEMISTRY = [
 (1, "E", r"The volume of $0.1\ \text{M}$ H$_2$SO$_4$ needed to neutralise $20\ \text{mL}$ of $0.2\ \text{M}$ NaOH is",
  r"$20\ \text{mL}$", [r"$40\ \text{mL}$", r"$10\ \text{mL}$", r"$80\ \text{mL}$"],
  [r"NaOH $=0.2\times20=4\ \text{mmol}$; H$_2$SO$_4$ is diprotic, so $2\ \text{mmol}$ are needed.", r"$V=\dfrac{2}{0.1}=20\ \text{mL}$."]),
 (2, "M", r"The maximum number of electrons in an atom that can have $n=4$ and $m_l=-1$ is",
  r"$6$", [r"$2$", r"$8$", r"$4$"],
  [r"For $n=4$, $l=0,1,2,3$; $m_l=-1$ is possible for $l=1,2,3$ — three orbitals.", r"Each orbital holds 2 electrons: $6$."]),
 (3, "M", r"The correct order of O–O bond length is",
  r"$\text{O}_2^{2-}>\text{O}_2^->\text{O}_2>\text{O}_2^+$", [r"$\text{O}_2^+>\text{O}_2>\text{O}_2^->\text{O}_2^{2-}$", r"$\text{O}_2>\text{O}_2^+>\text{O}_2^->\text{O}_2^{2-}$", r"$\text{O}_2^->\text{O}_2^{2-}>\text{O}_2^+>\text{O}_2$"],
  [r"Bond orders (MOT): O$_2^+$ 2.5, O$_2$ 2, O$_2^-$ 1.5, O$_2^{2-}$ 1.", r"Lower bond order → longer bond."]),
 (3, "E", r"Which molecule is square planar?",
  r"XeF$_4$", [r"SF$_4$", r"CCl$_4$", r"BrF$_3$"],
  [r"XeF$_4$: 4 bond pairs + 2 lone pairs (sp$^3$d$^2$) → square planar.", r"SF$_4$ is see-saw, CCl$_4$ tetrahedral, BrF$_3$ T-shaped."]),
 (4, "E", r"For a reaction, $\Delta H=+30\ \text{kJ mol}^{-1}$ and $\Delta S=+100\ \text{J K}^{-1}\text{mol}^{-1}$ (both constant). The reaction is spontaneous",
  r"above $300\ \text{K}$", [r"below $300\ \text{K}$", r"at all temperatures", r"at no temperature"],
  [r"Spontaneous when $\Delta G=\Delta H-T\Delta S<0$.", r"$T>\dfrac{\Delta H}{\Delta S}=\dfrac{30000}{100}=300\ \text{K}$."]),
 (5, "E", r"Which $0.1$ molal aqueous solution has the highest boiling point (complete dissociation of electrolytes)?",
  r"K$_4$[Fe(CN)$_6$]", [r"glucose", r"NaCl", r"K$_2$SO$_4$"],
  [r"$\Delta T_b=iK_bm$; the largest $i$ wins.", r"$i$: glucose 1, NaCl 2, K$_2$SO$_4$ 3, K$_4$[Fe(CN)$_6$] 5."]),
 (6, "M", r"The pH of a $10^{-8}\ \text{M}$ HCl solution at $25\ ^\circ\text{C}$ is about",
  r"$6.98$", [r"$8$", r"$7$", r"$6$"],
  [r"The acid is so dilute that H$^+$ from water ($\approx10^{-7}$ M) cannot be ignored.", r"$[\text{H}^+]\approx1.05\times10^{-7}$ M, so pH $\approx6.98$ — slightly acidic, never 8."]),
 (16, "E", r"The correct order of reactivity towards S$_\text{N}$1 reaction is",
  r"$(\text{CH}_3)_3\text{CBr}>(\text{CH}_3)_2\text{CHBr}>\text{CH}_3\text{CH}_2\text{Br}>\text{CH}_3\text{Br}$", [r"$\text{CH}_3\text{Br}>\text{CH}_3\text{CH}_2\text{Br}>(\text{CH}_3)_2\text{CHBr}>(\text{CH}_3)_3\text{CBr}$", r"$(\text{CH}_3)_2\text{CHBr}>(\text{CH}_3)_3\text{CBr}>\text{CH}_3\text{CH}_2\text{Br}>\text{CH}_3\text{Br}$", r"$\text{CH}_3\text{CH}_2\text{Br}>\text{CH}_3\text{Br}>(\text{CH}_3)_3\text{CBr}>(\text{CH}_3)_2\text{CHBr}$"],
  [r"S$_\text{N}$1 goes through a carbocation.", r"Carbocation stability: 3° > 2° > 1° > methyl, so the same order of reactivity."]),
 (7, "M", r"For the cell Zn | Zn$^{2+}$($0.1$ M) || Cu$^{2+}$($1$ M) | Cu, $E^\circ_\text{cell}=1.10\ \text{V}$. The cell emf at $298\ \text{K}$ is about",
  r"$1.13\ \text{V}$", [r"$1.07\ \text{V}$", r"$1.10\ \text{V}$", r"$1.16\ \text{V}$"],
  [r"$E=E^\circ-\dfrac{0.059}{2}\log\dfrac{[\text{Zn}^{2+}]}{[\text{Cu}^{2+}]}$.", r"$E=1.10-0.0295\log0.1=1.10+0.0295\approx1.13\ \text{V}$."]),
 (20, "E", r"In the titration of Mohr’s salt against KMnO$_4$ in dilute H$_2$SO$_4$, the indicator used is",
  r"KMnO$_4$ itself (self-indicator)", [r"phenolphthalein", r"methyl orange", r"starch"],
  [r"MnO$_4^-$ is purple and Mn$^{2+}$ is almost colourless.", r"The first excess drop of KMnO$_4$ turns the solution pale pink — the end point."]),
 (8, "M", r"For a first-order reaction, the time needed for $99.9\%$ completion is about",
  r"$10$ half-lives", [r"$3.3$ half-lives", r"$100$ half-lives", r"$6.93$ half-lives"],
  [r"$t=\dfrac{2.303}{k}\log\dfrac{100}{0.1}=\dfrac{2.303\times3}{k}$.", r"$t_{1/2}=\dfrac{0.693}{k}$, so $\dfrac{t}{t_{1/2}}=\dfrac{6.909}{0.693}\approx10$."]),
 (9, "M", r"The correct order of first ionisation enthalpy is",
  r"N > O > C > B", [r"O > N > C > B", r"B > C > N > O", r"N > C > O > B"],
  [r"IE generally rises across period 2, but N (half-filled 2p$^3$) is more stable than O.", r"So N > O > C > B."]),
 (10, "M", r"The strongest Lewis acid among the boron trihalides is",
  r"BI$_3$", [r"BF$_3$", r"BCl$_3$", r"BBr$_3$"],
  [r"p$\pi$–p$\pi$ back-bonding from halogen to boron reduces Lewis acidity.", r"It is strongest in BF$_3$ (similar orbital size) and weakest in BI$_3$, so BI$_3$ is the strongest acid."]),
 (11, "E", r"Which ion has the highest spin-only magnetic moment?",
  r"Mn$^{2+}$", [r"Fe$^{2+}$", r"Cr$^{3+}$", r"Cu$^{2+}$"],
  [r"Unpaired electrons: Mn$^{2+}$ (d$^5$) 5, Fe$^{2+}$ (d$^6$) 4, Cr$^{3+}$ (d$^3$) 3, Cu$^{2+}$ (d$^9$) 1.", r"$\mu=\sqrt{n(n+2)}$ is largest for Mn$^{2+}$: $\sqrt{35}\approx5.92$ BM."]),
 (12, "E", r"The IUPAC name of K$_3$[Fe(CN)$_6$] is",
  r"potassium hexacyanidoferrate(III)", [r"potassium hexacyanidoferrate(II)", r"potassium hexacyanoiron(III)", r"tripotassium hexacyanidoiron(II)"],
  [r"Charge: $3(+1)+x+6(-1)=0\Rightarrow x=+3$.", r"In an anionic complex the metal takes the “-ate” form: ferrate; cyanide ligand is “cyanido”."]),
 (14, "M", r"The most stable carbocation among the following is",
  r"p-methoxybenzyl cation", [r"benzyl cation", r"p-nitrobenzyl cation", r"tert-butyl cation"],
  [r"The –OCH$_3$ group at the para position donates electrons by resonance (+R) and spreads the positive charge further.", r"–NO$_2$ (−R, −I) destabilises; benzylic resonance beats hyperconjugation in tert-butyl."]),
 (15, "E", r"Propene reacts with HBr in the presence of a peroxide. The major product is",
  r"1-bromopropane", [r"2-bromopropane", r"1,2-dibromopropane", r"propan-2-ol"],
  [r"Peroxide effect (Kharasch): free-radical addition.", r"Br adds to the terminal carbon (anti-Markovnikov), giving 1-bromopropane."]),
 (17, "E", r"Which compound undergoes the Cannizzaro reaction?",
  r"benzaldehyde", [r"acetaldehyde", r"propanal", r"acetone"],
  [r"The Cannizzaro reaction needs an aldehyde with no α-hydrogen.", r"Benzaldehyde has none; acetaldehyde and propanal have α-H (they undergo aldol); acetone is a ketone."]),
 (18, "M", r"The correct order of basic strength in aqueous solution is",
  r"$(\text{CH}_3)_2\text{NH}>\text{CH}_3\text{NH}_2>(\text{CH}_3)_3\text{N}>\text{NH}_3$", [r"$(\text{CH}_3)_3\text{N}>(\text{CH}_3)_2\text{NH}>\text{CH}_3\text{NH}_2>\text{NH}_3$", r"$\text{NH}_3>\text{CH}_3\text{NH}_2>(\text{CH}_3)_2\text{NH}>(\text{CH}_3)_3\text{N}$", r"$\text{CH}_3\text{NH}_2>(\text{CH}_3)_2\text{NH}>\text{NH}_3>(\text{CH}_3)_3\text{N}$"],
  [r"In water, basicity depends on +I effect, solvation (H-bonding) of the cation and steric hindrance together.", r"For methyl amines the result is 2° > 1° > 3° > NH$_3$."]),
 (19, "E", r"Which of these is a non-reducing sugar?",
  r"sucrose", [r"maltose", r"lactose", r"glucose"],
  [r"In sucrose the glycosidic link joins C1 of glucose and C2 of fructose — both reducing ends are used up.", r"Maltose, lactose and glucose have a free hemiacetal group."]),
 (1, "E", r"The mass (in g) of CO$_2$ produced on complete combustion of $0.5$ mol of propane is ______.",
  "66", None, [r"C$_3$H$_8$ + 5O$_2$ → 3CO$_2$ + 4H$_2$O.", r"$0.5$ mol C$_3$H$_8$ → $1.5$ mol CO$_2$ = $1.5\times44=66\ \text{g}$."]),
 (8, "E", r"A first-order reaction has $k=0.0693\ \text{min}^{-1}$. The time (in minutes) for the reactant to fall to $25\%$ of its initial amount is ______.",
  "20", None, [r"$t_{1/2}=\dfrac{0.693}{0.0693}=10\ \text{min}$.", r"$25\%$ remains after 2 half-lives: $20\ \text{min}$."]),
 (12, "M", r"The total number of stereoisomers of [Co(en)$_2$Cl$_2$]$^+$ is ______.",
  "3", None, [r"Geometrical isomers: cis and trans.", r"The cis form is chiral (2 enantiomers); trans is achiral. Total $=3$."]),
 (13, "M", r"In Kjeldahl’s method, the ammonia from $0.5\ \text{g}$ of an organic compound neutralised $10\ \text{mL}$ of $1\ \text{M}$ H$_2$SO$_4$. The percentage of nitrogen in the compound is ______.",
  "56", None, [r"H$_2$SO$_4$ $=0.01$ mol neutralises $0.02$ mol NH$_3$, i.e. $0.02$ mol N $=0.28\ \text{g}$.", r"$\%\text{N}=\dfrac{0.28}{0.5}\times100=56$."]),
 (4, "M", r"$\Delta_fH^\circ(\text{CO}_2)=-393\ \text{kJ mol}^{-1}$ and $\Delta_cH^\circ(\text{CO})=-283\ \text{kJ mol}^{-1}$. If $\Delta_fH^\circ(\text{CO})=-x\ \text{kJ mol}^{-1}$, then $x$ is ______.",
  "110", None, [r"Hess’s law: C → CO → CO$_2$ equals C → CO$_2$.", r"$\Delta_fH(\text{CO})=-393-(-283)=-110$, so $x=110$."]),
]

MATHEMATICS = [
 (1, "M", r"The number of equivalence relations on the set $\{1,2,3\}$ is",
  r"$5$", [r"$3$", r"$8$", r"$6$"],
  [r"Equivalence relations ↔ partitions of the set.", r"Partitions of 3 elements: one block (1), a pair + single (3), all singles (1) → $5$."]),
 (2, "E", r"If $z=\dfrac{1+i}{1-i}$, then $z^{100}$ equals",
  r"$1$", [r"$-1$", r"$i$", r"$-i$"],
  [r"$z=\dfrac{(1+i)^2}{(1-i)(1+i)}=\dfrac{2i}{2}=i$.", r"$i^{100}=(i^4)^{25}=1$."]),
 (2, "E", r"If $\alpha,\beta$ are the roots of $x^2-5x+6=0$, then $\alpha^3+\beta^3$ equals",
  r"$35$", [r"$125$", r"$215$", r"$91$"],
  [r"$\alpha+\beta=5$, $\alpha\beta=6$.", r"$\alpha^3+\beta^3=(\alpha+\beta)^3-3\alpha\beta(\alpha+\beta)=125-90=35$."]),
 (3, "M", r"$A$ is a $3\times3$ matrix with $|A|=4$. Then $|\text{adj}(2A)|$ equals",
  r"$1024$", [r"$256$", r"$128$", r"$512$"],
  [r"$\text{adj}(kA)=k^{n-1}\text{adj}A=4\,\text{adj}A$ for $n=3$.", r"$|4\,\text{adj}A|=4^3|A|^{2}=64\times16=1024$."]),
 (3, "M", r"The system $x+y+z=6$, $x+2y+3z=10$, $x+2y+\lambda z=\mu$ has infinitely many solutions when",
  r"$\lambda=3,\ \mu=10$", [r"$\lambda=3,\ \mu\ne10$", r"$\lambda\ne3$", r"$\lambda=2,\ \mu=10$"],
  [r"Subtract equation 2 from equation 3: $(\lambda-3)z=\mu-10$.", r"Infinitely many solutions need $0=0$: $\lambda=3$ and $\mu=10$."]),
 (4, "E", r"The number of distinct arrangements of the letters of the word ARRANGE is",
  r"$1260$", [r"$2520$", r"$5040$", r"$630$"],
  [r"7 letters with A twice and R twice.", r"$\dfrac{7!}{2!\,2!}=\dfrac{5040}{4}=1260$."]),
 (5, "M", r"The term independent of $x$ in $\left(x^2+\dfrac1x\right)^9$ is",
  r"$84$", [r"$36$", r"$126$", r"$9$"],
  [r"$T_{r+1}=\binom9r x^{2(9-r)}x^{-r}=\binom9r x^{18-3r}$.", r"$18-3r=0\Rightarrow r=6$: $\binom96=84$."]),
 (6, "E", r"The A.M. of two positive numbers is $10$ and their G.M. is $8$. The numbers are the roots of",
  r"$x^2-20x+64=0$", [r"$x^2-10x+64=0$", r"$x^2-20x+8=0$", r"$x^2-10x+16=0$"],
  [r"Sum $=2\times10=20$, product $=8^2=64$.", r"Equation: $x^2-20x+64=0$ (roots 16 and 4)."]),
 (7, "M", r"$\displaystyle\lim_{x\to0}\frac{\tan x-\sin x}{x^3}$ equals",
  r"$\dfrac12$", [r"$1$", r"$0$", r"$\dfrac16$"],
  [r"$\tan x-\sin x=\tan x(1-\cos x)$.", r"$\dfrac{\tan x}{x}\cdot\dfrac{1-\cos x}{x^2}\to1\cdot\dfrac12=\dfrac12$."]),
 (7, "E", r"$f(x)=\dfrac{\sin3x}{x}$ for $x\ne0$ and $f(0)=k$. If $f$ is continuous at $x=0$, then $k$ is",
  r"$3$", [r"$1$", r"$\dfrac13$", r"$0$"],
  [r"$\displaystyle\lim_{x\to0}\frac{\sin3x}{x}=3\lim\frac{\sin3x}{3x}=3$.", r"Continuity needs $k=3$."]),
 (7, "E", r"The maximum value of $f(x)=xe^{-x}$ is",
  r"$\dfrac1e$", [r"$e$", r"$1$", r"$\dfrac{2}{e^2}$"],
  [r"$f'(x)=e^{-x}(1-x)=0\Rightarrow x=1$; $f'$ changes from + to −.", r"$f(1)=\dfrac1e$."]),
 (8, "M", r"$\displaystyle\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}\,dx$ equals",
  r"$\dfrac\pi4$", [r"$\dfrac\pi2$", r"$1$", r"$\dfrac\pi8$"],
  [r"Using $x\to\dfrac\pi2-x$, $I=\displaystyle\int_0^{\pi/2}\frac{\cos x}{\cos x+\sin x}dx$.", r"Adding: $2I=\dfrac\pi2\Rightarrow I=\dfrac\pi4$."]),
 (8, "E", r"The area enclosed between $y=x^2$ and $y=x$ is",
  r"$\dfrac16$", [r"$\dfrac13$", r"$\dfrac12$", r"$\dfrac23$"],
  [r"They meet at $x=0$ and $x=1$; $y=x$ is on top.", r"Area $=\displaystyle\int_0^1(x-x^2)dx=\dfrac12-\dfrac13=\dfrac16$."]),
 (9, "M", r"The solution of $\dfrac{dy}{dx}+\dfrac yx=x^2$ with $y(1)=1$ is",
  r"$y=\dfrac{x^3}{4}+\dfrac{3}{4x}$", [r"$y=\dfrac{x^3}{4}+\dfrac{3x}{4}$", r"$y=\dfrac{x^3}{3}+\dfrac{2}{3x}$", r"$y=x^3$"],
  [r"Integrating factor $e^{\int dx/x}=x$: $\dfrac{d}{dx}(xy)=x^3\Rightarrow xy=\dfrac{x^4}{4}+C$.", r"$y(1)=1\Rightarrow C=\dfrac34$, so $y=\dfrac{x^3}{4}+\dfrac{3}{4x}$."]),
 (10, "E", r"The distance between the parallel lines $3x+4y=5$ and $6x+8y=20$ is",
  r"$1$", [r"$\dfrac32$", r"$3$", r"$\dfrac15$"],
  [r"Write the second line as $3x+4y=10$.", r"Distance $=\dfrac{|10-5|}{\sqrt{3^2+4^2}}=1$."]),
 (10, "E", r"A circle passes through the origin and has centre $(3,4)$. The length of the chord it cuts on the $x$-axis is",
  r"$6$", [r"$8$", r"$10$", r"$3$"],
  [r"Radius $=5$; equation $x^2+y^2-6x-8y=0$.", r"Put $y=0$: $x^2-6x=0\Rightarrow x=0,6$. Chord length $6$."]),
 (10, "E", r"The distance between the foci of the ellipse $\dfrac{x^2}{25}+\dfrac{y^2}{16}=1$ is",
  r"$6$", [r"$10$", r"$8$", r"$3$"],
  [r"$c^2=a^2-b^2=25-16=9\Rightarrow c=3$.", r"Foci $(\pm3,0)$; distance $2c=6$."]),
 (11, "E", r"The angle between two lines with direction ratios $1,1,0$ and $1,0,1$ is",
  r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$90^\circ$"],
  [r"$\cos\theta=\dfrac{1\cdot1+1\cdot0+0\cdot1}{\sqrt2\sqrt2}=\dfrac12$.", r"$\theta=60^\circ$."]),
 (12, "E", r"If $|\vec a|=3$, $|\vec b|=4$ and $\vec a\cdot\vec b=6$, then $|\vec a\times\vec b|$ is",
  r"$6\sqrt3$", [r"$6$", r"$12$", r"$3\sqrt3$"],
  [r"$|\vec a\times\vec b|^2=|\vec a|^2|\vec b|^2-(\vec a\cdot\vec b)^2=144-36=108$.", r"$|\vec a\times\vec b|=6\sqrt3$."]),
 (14, "E", r"$\tan^{-1}\dfrac12+\tan^{-1}\dfrac13$ equals",
  r"$\dfrac\pi4$", [r"$\dfrac\pi3$", r"$\dfrac\pi6$", r"$\dfrac\pi2$"],
  [r"$\tan^{-1}a+\tan^{-1}b=\tan^{-1}\dfrac{a+b}{1-ab}$ when $ab<1$.", r"$\dfrac{5/6}{1-1/6}=1$, so the sum is $\dfrac\pi4$."]),
 (13, "E", r"The variance of the data $2,4,6,8,10$ is ______.",
  "8", None, [r"Mean $=6$; squared deviations $16,4,0,4,16$.", r"Variance $=\dfrac{40}{5}=8$."]),
 (13, "E", r"Two fair dice are thrown. If $p$ is the probability that the sum is at least $10$, then $36p$ is ______.",
  "6", None, [r"Sum 10: 3 ways, 11: 2 ways, 12: 1 way — 6 of 36 outcomes.", r"$p=\dfrac{6}{36}$, so $36p=6$."]),
 (4, "E", r"The number of diagonals of a decagon is ______.",
  "35", None, [r"Diagonals $=\binom{n}{2}-n$.", r"$\binom{10}{2}-10=45-10=35$."]),
 (6, "E", r"The sum of the first $10$ terms of the A.P. $2,5,8,\dots$ is ______.",
  "155", None, [r"$S_n=\dfrac n2[2a+(n-1)d]$.", r"$S_{10}=5(4+27)=155$."]),
 (8, "M", r"$\displaystyle\int_0^3[x]\,dx$, where $[x]$ is the greatest integer $\le x$, equals ______.",
  "3", None, [r"$[x]=0,1,2$ on $[0,1),[1,2),[2,3)$.", r"Integral $=0+1+2=3$."]),
]

def render(strings):
    out = subprocess.run(["node", os.path.join(HERE, "..", "katex-render.js")], input=json.dumps(strings),
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)

def build():
    qs = []
    for subj, items in (("Physics", PHYSICS), ("Chemistry", CHEMISTRY), ("Mathematics", MATHEMATICS)):
        mcq = [i for i in items if i[4] is not None]; num = [i for i in items if i[4] is None]
        assert len(mcq) == 20 and len(num) == 5, (subj, len(mcq), len(num))
        units = {i[0] for i in items}
        assert units == set(UNIT[subj]), (subj, set(UNIT[subj]) - units)
        rng = random.Random("jee-mock-1-" + subj)
        for k, (u, diff, q, ans, wrong, sol) in enumerate(mcq + num):
            assert u in UNIT[subj], (subj, u)
            item = {"s": subj, "u": u, "ut": UNIT[subj][u], "d": diff, "q": q, "sol": sol, "sec": "A" if wrong else "B"}
            if wrong:
                assert len(set([ans] + wrong)) == 4
                opts = [ans] + wrong; rng.shuffle(opts)
                item["o"] = opts; item["a"] = opts.index(ans)
            else:
                assert ans.lstrip("-").isdigit(); item["a"] = int(ans)
            qs.append(item)
    # render math
    flat = []
    for it in qs:
        flat += [it["q"]] + it.get("o", []) + it["sol"]
    r = iter(render(flat))
    for it in qs:
        it["q"] = next(r)
        if "o" in it: it["o"] = [next(r) for _ in it["o"]]
        it["sol"] = [next(r) for _ in it["sol"]]
    return qs

if __name__ == "__main__":
    qs = build()
    tpl = open(os.path.join(HERE, "mock_template.html")).read()
    page = tpl.replace("/*__DATA__*/", "const QS=" + json.dumps(qs, ensure_ascii=False).replace("</", "<\\/") + ";")
    os.makedirs(os.path.join(ROOT, "jee-main"), exist_ok=True)
    open(os.path.join(ROOT, "jee-main", "mock-test-1.html"), "w").write(page)
    from collections import Counter
    print("questions:", len(qs), dict(Counter(q["s"] for q in qs)), "answer positions:", dict(Counter(q["a"] for q in qs if q["sec"] == "A")))
