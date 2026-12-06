#!/usr/bin/env python3
r"""Source for HSC Class 12 Physics Ch 8 – Electrostatics (MHT-CET PYQ practice).

Write math between $...$ (inline) or $$...$$ (display) in LaTeX; build.py renders it with KaTeX.
Each question: (source_tag, question, correct_option, [3 wrong options], [explanation steps]).
Options are shuffled with a fixed seed so the right answer is not always 'A'.
Run:  python3 library-src/practice-src/hsc-12-physics-ch8-electrostatics.py
"""
import json, os, random

OUT = os.path.join(os.path.dirname(__file__), '..', 'practice', 'hsc-12-physics-ch8-electrostatics.json')
T = []
def topic(id_, title, notes, formulas, qs, tip=None):
    T.append({"id": id_, "title": title, "notes": notes, "formulas": formulas, "tip": tip, "qs": qs})

K = r"k=\dfrac{1}{4\pi\varepsilon_0}=9\times10^{9}\ \text{N m}^2/\text{C}^2"

# ─────────────── 1. Coulomb's law ───────────────
topic("coulombs-law", "Electric Charge & Coulomb’s Law",
r"""<p>Like charges repel and unlike charges attract. Charge is <b>quantised</b> ($q = ne$) and <b>conserved</b>. The force between two point charges acts along the line joining them and follows an inverse-square law.</p>
<p>In a medium of dielectric constant $K$, the force becomes $K$ times smaller than in air.</p>""",
[["Coulomb’s law (air)", r"F=\dfrac{1}{4\pi\varepsilon_0}\,\dfrac{q_1q_2}{r^2}"], ["Constant", K],
 ["In a medium", r"F_m=\dfrac{F_{\text{air}}}{K}"], ["Same force in a medium", r"r_m=\dfrac{r}{\sqrt K}"],
 ["Quantisation", r"q=ne,\quad e=1.6\times10^{-19}\ \text{C}"], ["Touching identical spheres", r"q_{\text{each}}=\dfrac{q_1+q_2}{2}"]],
[
 ("MHT-CET 2025 · 25 Apr (M)", r"The force between two point charges is $F$. If one charge is doubled and the distance between them is halved, the new force is",
  r"$8F$", [r"$4F$", r"$2F$", r"$16F$"],
  [r"$F\propto \dfrac{q_1q_2}{r^2}$", r"New force $=F\times\dfrac{2}{(1/2)^2}=F\times 2\times4=8F$"]),
 ("MHT-CET 2024 · 3 May (M)", r"Two charges kept at distance $r$ in air exert force $F$. They are placed in a medium of dielectric constant $K$. To get the same force $F$, their separation must be",
  r"$\dfrac{r}{\sqrt K}$", [r"$r\sqrt K$", r"$\dfrac{r}{K}$", r"$Kr$"],
  [r"In the medium, $F=\dfrac{kq_1q_2}{K\,r_m^2}$", r"Equating with $\dfrac{kq_1q_2}{r^2}$ gives $r_m^2=\dfrac{r^2}{K}$, so $r_m=\dfrac{r}{\sqrt K}$"]),
 ("MHT-CET 2022 · 8 Aug (M)", r"The force between two charges is $80\ \text{N}$ in air and $20\ \text{N}$ in a medium, at the same distance. The relative permittivity of the medium is",
  r"$4$", [r"$2$", r"$\dfrac14$", r"$16$"],
  [r"$K=\dfrac{F_{\text{air}}}{F_{\text{medium}}}=\dfrac{80}{20}=4$"]),
 ("MHT-CET 2022 · 7 Aug (E)", r"Two identical metal spheres A and B, each with charge $q$, repel with force $F$. A third identical uncharged sphere C touches A, then B, and is removed. The new force between A and B is",
  r"$\dfrac{3F}{8}$", [r"$\dfrac{F}{2}$", r"$\dfrac{3F}{4}$", r"$\dfrac{F}{4}$"],
  [r"C touches A: both get $\dfrac{q}{2}$", r"C touches B: both get $\dfrac{1}{2}\left(\dfrac q2+q\right)=\dfrac{3q}{4}$",
   r"New force $\propto \dfrac q2\times\dfrac{3q}{4}=\dfrac38 q^2$, so $F'=\dfrac{3F}{8}$"]),
 ("MHT-CET 2021 · 23 Sep (M)", r"In a hydrogen atom the electron is $0.53\ \text{Å}$ from the proton. The electrostatic force between them is about",
  r"$8.2\times10^{-8}\ \text{N}$", [r"$4.1\times10^{-8}\ \text{N}$", r"$8.2\times10^{-10}\ \text{N}$", r"$2.3\times10^{-8}\ \text{N}$"],
  [r"$F=\dfrac{ke^2}{r^2}=\dfrac{9\times10^{9}\times(1.6\times10^{-19})^2}{(0.53\times10^{-10})^2}$", r"$F=\dfrac{2.304\times10^{-28}}{2.81\times10^{-21}}\approx 8.2\times10^{-8}\ \text{N}$"]),
 ("MHT-CET 2021 · 21 Sep (E)", r"A polythene piece rubbed with wool gets a charge of $-3.2\times10^{-7}\ \text{C}$. The number of electrons transferred to it is",
  r"$2\times10^{12}$", [r"$2\times10^{11}$", r"$5\times10^{12}$", r"$3.2\times10^{12}$"],
  [r"$n=\dfrac{q}{e}=\dfrac{3.2\times10^{-7}}{1.6\times10^{-19}}=2\times10^{12}$"]),
 ("MHT-CET 2022 · 11 Aug (M)", r"Charges $+q$ and $+4q$ are fixed a distance $d$ apart. A third charge placed on the line joining them is in equilibrium. It must be at",
  r"$\dfrac d3$ from $+q$", [r"$\dfrac d3$ from $+4q$", r"$\dfrac d2$ from each", r"$\dfrac{2d}{3}$ from $+q$"],
  [r"Let the distance from $+q$ be $x$. Forces balance: $\dfrac{q}{x^2}=\dfrac{4q}{(d-x)^2}$", r"$d-x=2x\Rightarrow x=\dfrac d3$ (nearer the smaller charge)"]),
 ("MHT-CET 2021 · 22 Sep (M)", r"Two equal charges $Q$ are separated by distance $r$. A charge $q$ is placed at the midpoint so that the whole system is in equilibrium. Then $q$ is",
  r"$-\dfrac Q4$", [r"$-\dfrac Q2$", r"$+\dfrac Q4$", r"$-\dfrac Q8$"],
  [r"For the end charge: $\dfrac{kQ\cdot Q}{r^2}+\dfrac{kQ\cdot q}{(r/2)^2}=0$", r"$Q+4q=0\Rightarrow q=-\dfrac Q4$"]),
], tip=r"In ‘touching spheres’ questions, share the charge step by step. In ‘equilibrium’ questions, the third charge sits nearer the smaller charge.")

# ─────────────── 2. Electric field ───────────────
topic("electric-field", "Electric Field & Field Lines",
r"""<p>The <b>electric field</b> at a point is the force on a unit positive test charge: $\vec E=\vec F/q_0$. Its SI unit is N/C (or V/m).</p>
<p><b>Field lines</b> start on positive charges and end on negative charges, never cross each other, never form closed loops, and are crowded where the field is strong.</p>""",
[["Field of a point charge", r"E=\dfrac{1}{4\pi\varepsilon_0}\,\dfrac{q}{r^2}"], ["Force on a charge", r"\vec F=q\vec E,\quad a=\dfrac{qE}{m}"],
 ["Uniform field between plates", r"E=\dfrac{V}{d}"], ["Ring / arc of charge", r"E_{\text{semicircle}}=\dfrac{2k\lambda}{R}=\dfrac{\lambda}{2\pi\varepsilon_0R}"],
 ["Charged bob in horizontal field", r"g_{\text{eff}}=\sqrt{g^2+\left(\dfrac{qE}{m}\right)^2}"]],
[
 ("MHT-CET 2026 · 20 May (M)", r"An electron and a proton are placed in the same uniform electric field. The ratio of their accelerations $a_e : a_p$ is about",
  r"$1836 : 1$", [r"$1 : 1836$", r"$1 : 1$", r"$43 : 1$"],
  [r"Same charge magnitude, so same force $eE$", r"$a=\dfrac{eE}{m}\Rightarrow \dfrac{a_e}{a_p}=\dfrac{m_p}{m_e}\approx1836$"]),
 ("MHT-CET 2024 · 16 May (M)", r"Charges $+q$ and $+4q$ are at $x=0$ and $x=3\ \text{m}$. The electric field is zero at",
  r"$x=1\ \text{m}$", [r"$x=2\ \text{m}$", r"$x=1.5\ \text{m}$", r"$x=0.75\ \text{m}$"],
  [r"Between like charges: $\dfrac{q}{x^2}=\dfrac{4q}{(3-x)^2}$", r"$3-x=2x\Rightarrow x=1\ \text{m}$"]),
 ("MHT-CET 2023 · 9 May (E)", r"Three equal charges $q$ are placed at the corners of an equilateral triangle. The electric field at its centroid is",
  r"zero", [r"$\dfrac{3kq}{r^2}$", r"$\dfrac{kq}{r^2}$", r"$\dfrac{\sqrt3\,kq}{r^2}$"],
  [r"The three fields have equal size and are $120^\circ$ apart", r"Their vector sum is zero"]),
 ("MHT-CET 2025 · 26 Apr (M)", r"Which of the following is <b>not</b> a property of electric field lines?",
  r"They form closed loops", [r"They never intersect each other", r"They start on positive and end on negative charges", r"They are crowded where the field is strong"],
  [r"Electrostatic field lines start and end on charges, so they never form closed loops", r"(Magnetic field lines do form closed loops.)"]),
 ("MHT-CET 2023 · 14 May (M)", r"A thin wire bent into a semicircle of radius $R$ carries uniform linear charge density $\lambda$. The field at the centre is",
  r"$\dfrac{\lambda}{2\pi\varepsilon_0 R}$", [r"$\dfrac{\lambda}{4\pi\varepsilon_0 R}$", r"zero", r"$\dfrac{\lambda}{\pi\varepsilon_0 R}$"],
  [r"Components along the diameter cancel; the perpendicular parts add", r"$E=\dfrac{2k\lambda}{R}=\dfrac{\lambda}{2\pi\varepsilon_0R}$"]),
 ("MHT-CET 2023 · 11 May (M)", r"A simple pendulum of length $l$ has a bob of mass $m$ and charge $q$. It swings in a uniform horizontal electric field $E$. Its period is",
  r"$2\pi\sqrt{\dfrac{l}{\sqrt{g^2+(qE/m)^2}}}$", [r"$2\pi\sqrt{\dfrac lg}$", r"$2\pi\sqrt{\dfrac{l}{g+qE/m}}$", r"$2\pi\sqrt{\dfrac{l}{g-qE/m}}$"],
  [r"Gravity ($g$, down) and electric force ($qE/m$, sideways) are perpendicular", r"$g_{\text{eff}}=\sqrt{g^2+(qE/m)^2}$ and $T=2\pi\sqrt{l/g_{\text{eff}}}$"]),
 ("MHT-CET 2024 · 11 May (M)", r"A particle carrying charge $1.6\times10^{-19}\ \text{C}$ stays suspended between two horizontal plates $8\ \text{cm}$ apart with $980\ \text{V}$ across them. Its mass is about $(g=9.8\ \text{m/s}^2)$",
  r"$2\times10^{-16}\ \text{kg}$", [r"$2\times10^{-14}\ \text{kg}$", r"$1.6\times10^{-16}\ \text{kg}$", r"$5\times10^{-17}\ \text{kg}$"],
  [r"$E=\dfrac Vd=\dfrac{980}{0.08}=12250\ \text{V/m}$", r"$qE=mg\Rightarrow m=\dfrac{1.6\times10^{-19}\times12250}{9.8}=2\times10^{-16}\ \text{kg}$"]),
 ("MHT-CET 2022 · 8 Aug (E)", r"A particle of mass $m$ and charge $q$ is between two parallel plates with potential difference $V$ and separation $d$. Its acceleration is",
  r"$\dfrac{qV}{md}$", [r"$\dfrac{qVd}{m}$", r"$\dfrac{qd}{mV}$", r"$\dfrac{mV}{qd}$"],
  [r"$E=\dfrac Vd$ and $F=qE$", r"$a=\dfrac Fm=\dfrac{qV}{md}$"]),
], tip=r"Zero-field point: for like charges it lies <b>between</b> them, nearer the smaller one; for unlike charges it lies <b>outside</b>, beyond the smaller one.")

# ─────────────── 3. Flux & Gauss's law ───────────────
topic("gauss-law", "Electric Flux & Gauss’s Law",
r"""<p><b>Electric flux</b> measures how many field lines pass through a surface: $\phi=\vec E\cdot\vec A=EA\cos\theta$.</p>
<p><b>Gauss’s law:</b> the total flux through any closed surface equals the enclosed charge divided by $\varepsilon_0$. It does <b>not</b> depend on the size or shape of the surface, or on charges outside it.</p>""",
[["Flux through a flat area", r"\phi=EA\cos\theta"], ["Gauss’s law", r"\oint \vec E\cdot d\vec A=\dfrac{q_{\text{in}}}{\varepsilon_0}"],
 ["Charge at centre of a cube", r"\phi_{\text{one face}}=\dfrac{q}{6\varepsilon_0}"], ["Charge at a corner of a cube", r"\phi_{\text{cube}}=\dfrac{q}{8\varepsilon_0}"],
 ["Unit of flux", r"\text{N m}^2/\text{C}\ \ \text{or}\ \ \text{V m}"], ["Permittivity of free space", r"\varepsilon_0=8.85\times10^{-12}\ \text{C}^2/\text{N m}^2"]],
[
 ("MHT-CET 2025 · 22 Apr (E)", r"A charge $q$ is at the centre of a cube. The flux through two opposite faces together is",
  r"$\dfrac{q}{3\varepsilon_0}$", [r"$\dfrac{q}{6\varepsilon_0}$", r"$\dfrac{q}{\varepsilon_0}$", r"$\dfrac{2q}{\varepsilon_0}$"],
  [r"Total flux $=\dfrac{q}{\varepsilon_0}$, shared equally by 6 faces", r"Two faces: $2\times\dfrac{q}{6\varepsilon_0}=\dfrac{q}{3\varepsilon_0}$"]),
 ("MHT-CET 2007", r"A charge $q$ is placed at one corner of a cube. The total flux through the cube is",
  r"$\dfrac{q}{8\varepsilon_0}$", [r"$\dfrac{q}{6\varepsilon_0}$", r"$\dfrac{q}{24\varepsilon_0}$", r"$\dfrac{q}{\varepsilon_0}$"],
  [r"8 such cubes would surround the corner completely", r"So one cube gets $\dfrac18\cdot\dfrac{q}{\varepsilon_0}$"]),
 ("MHT-CET 2024 · 9 May (E)", r"A point charge is at the centre of a spherical Gaussian surface. If the radius of the sphere is doubled, the flux through it",
  r"remains the same", [r"becomes double", r"becomes half", r"becomes four times"],
  [r"Flux $=\dfrac{q_{\text{in}}}{\varepsilon_0}$ depends only on the enclosed charge, not on the size of the surface"]),
 ("MHT-CET 2022 · 7 Aug (M)", r"A charge $q$ is at the centre of a balloon. As the balloon is blown up (still enclosing the charge), the total flux through its surface",
  r"stays $\dfrac{q}{\varepsilon_0}$", [r"increases", r"decreases", r"becomes zero"],
  [r"The enclosed charge does not change", r"So by Gauss’s law the flux stays $q/\varepsilon_0$"]),
 ("MHT-CET 2024 · 9 May (M)", r"The flux entering a closed surface is $8000\ \text{V m}$ and the flux leaving it is $4000\ \text{V m}$. The charge enclosed is $(\varepsilon_0=8.85\times10^{-12})$",
  r"$-3.54\times10^{-8}\ \text{C}$", [r"$+3.54\times10^{-8}\ \text{C}$", r"$-1.06\times10^{-7}\ \text{C}$", r"$+1.06\times10^{-7}\ \text{C}$"],
  [r"Net outward flux $=4000-8000=-4000\ \text{V m}$", r"$q=\varepsilon_0\phi=8.85\times10^{-12}\times(-4000)=-3.54\times10^{-8}\ \text{C}$"]),
 ("MHT-CET 2026 · 16 Apr (M)", r"A uniform field of $200\ \text{N/C}$ passes through a square of side $10\ \text{cm}$. The normal to the square makes $60^\circ$ with the field. The flux through the square is",
  r"$1\ \text{N m}^2/\text{C}$", [r"$2\ \text{N m}^2/\text{C}$", r"$\sqrt3\ \text{N m}^2/\text{C}$", r"zero"],
  [r"$A=(0.1)^2=0.01\ \text{m}^2$", r"$\phi=EA\cos60^\circ=200\times0.01\times\dfrac12=1\ \text{N m}^2/\text{C}$"]),
 ("MHT-CET 2022 · 5 Aug (M)", r"A hollow cylinder is placed in a uniform field parallel to its axis. The flux through its curved surface is",
  r"zero", [r"$\pi R^2E$", r"$2\pi R^2E$", r"$2\pi RLE$"],
  [r"On the curved surface, the area vector is perpendicular to $\vec E$", r"$\cos90^\circ=0$, so the flux is zero"]),
 ("MHT-CET 2025 · 19 Apr (E)", r"A sphere of diameter $3.5\ \text{cm}$ carries charge $8.85\ \mu\text{C}$. The total flux coming out of its surface is",
  r"$10^{6}\ \text{N m}^2/\text{C}$", [r"$10^{5}\ \text{N m}^2/\text{C}$", r"$3.5\times10^{6}\ \text{N m}^2/\text{C}$", r"$10^{-6}\ \text{N m}^2/\text{C}$"],
  [r"The size of the sphere does not matter", r"$\phi=\dfrac{q}{\varepsilon_0}=\dfrac{8.85\times10^{-6}}{8.85\times10^{-12}}=10^{6}\ \text{N m}^2/\text{C}$"]),
], tip=r"Flux through a closed surface never depends on its size or shape. If a question changes only the radius, the answer is “no change”.")

# ─────────────── 4. Applications of Gauss's law ───────────────
topic("gauss-applications", "Applications of Gauss’s Law",
r"""<p>Gauss’s law quickly gives the field of symmetric charge distributions:</p>
<ul><li><b>Infinite line</b> of charge: field falls as $1/r$.</li><li><b>Infinite plane sheet</b>: field is the same at every distance.</li>
<li><b>Charged spherical shell / conductor</b>: zero inside; outside it behaves like a point charge at the centre.</li>
<li><b>Uniformly charged solid sphere</b>: field grows as $r$ inside, falls as $1/r^2$ outside.</li></ul>""",
[["Infinite line charge", r"E=\dfrac{\lambda}{2\pi\varepsilon_0 r}"], ["Infinite plane sheet", r"E=\dfrac{\sigma}{2\varepsilon_0}"],
 ["Just outside a conductor", r"E=\dfrac{\sigma}{\varepsilon_0}"], ["Shell / conducting sphere", r"E_{\text{in}}=0,\quad E_{\text{out}}=\dfrac{1}{4\pi\varepsilon_0}\dfrac{Q}{r^2}"],
 ["Solid sphere (volume charge)", r"E_{\text{in}}=\dfrac{\rho r}{3\varepsilon_0},\quad E_{\text{surface}}=\dfrac{\rho R}{3\varepsilon_0}"],
 ["Sphere in terms of σ", r"E=\dfrac{\sigma R^2}{\varepsilon_0 r^2}\ \ (r\ge R)"]],
[
 ("MHT-CET 2018", r"The field due to a uniformly charged infinite thin sheet (surface density $\sigma$) at distance $r$ from it is",
  r"$\dfrac{\sigma}{2\varepsilon_0}$, independent of $r$", [r"$\dfrac{\sigma}{\varepsilon_0}$, independent of $r$", r"$\dfrac{\sigma}{2\varepsilon_0 r}$", r"$\dfrac{\sigma}{2\varepsilon_0 r^2}$"],
  [r"Gauss’s law with a cylinder through the sheet: $2EA=\dfrac{\sigma A}{\varepsilon_0}$", r"$E=\dfrac{\sigma}{2\varepsilon_0}$ — the distance cancels out"]),
 ("MHT-CET 2026 · 14 May (E)", r"For the same surface charge density, the ratio of the field just outside a charged conductor to that near an infinite charged sheet is",
  r"$2 : 1$", [r"$1 : 2$", r"$1 : 1$", r"$4 : 1$"],
  [r"Conductor: $\dfrac{\sigma}{\varepsilon_0}$. Sheet: $\dfrac{\sigma}{2\varepsilon_0}$", r"Ratio $=2:1$"]),
 ("MHT-CET 2021 · 21 Sep (E)", r"A hollow charged sphere of radius $r$ has field $E$ at its surface. The field at a distance $3r$ from its centre is",
  r"$\dfrac E9$", [r"$\dfrac E3$", r"$3E$", r"zero"],
  [r"Outside, $E\propto\dfrac{1}{r^2}$", r"At $3r$: $E\times\dfrac{1}{3^2}=\dfrac E9$"]),
 ("MHT-CET 2026 · 14 May (E)", r"A long straight wire produces a field of $9\times10^{4}\ \text{N/C}$ at $2\ \text{cm}$ from it. The linear charge density is",
  r"$1\times10^{-7}\ \text{C/m}$", [r"$2\times10^{-7}\ \text{C/m}$", r"$5\times10^{-8}\ \text{C/m}$", r"$1\times10^{-6}\ \text{C/m}$"],
  [r"$E=\dfrac{2k\lambda}{r}\Rightarrow\lambda=\dfrac{Er}{2k}$", r"$\lambda=\dfrac{9\times10^{4}\times0.02}{2\times9\times10^{9}}=1\times10^{-7}\ \text{C/m}$"]),
 ("MHT-CET 2023 · 14 May (M)", r"A solid non-conducting sphere of radius $R$ has uniform volume charge density $\rho$. The field at its surface is",
  r"$\dfrac{\rho R}{3\varepsilon_0}$", [r"$\dfrac{\rho R}{\varepsilon_0}$", r"$\dfrac{\rho R^2}{3\varepsilon_0}$", r"zero"],
  [r"$Q=\rho\cdot\dfrac43\pi R^3$ and $E=\dfrac{Q}{4\pi\varepsilon_0R^2}$", r"$E=\dfrac{\rho R}{3\varepsilon_0}$"]),
 ("MHT-CET 2024 · 15 May (M)", r"Inside a long uniformly charged solid cylinder, the field at distance $r$ from the axis is proportional to",
  r"$r$", [r"$\dfrac1r$", r"$\dfrac1{r^2}$", r"$r^2$"],
  [r"Charge inside a Gaussian cylinder of radius $r$: $\rho\pi r^2L$", r"$E(2\pi rL)=\dfrac{\rho\pi r^2L}{\varepsilon_0}\Rightarrow E=\dfrac{\rho r}{2\varepsilon_0}\propto r$"]),
 ("MHT-CET 2025 · 20 Apr (M)", r"A conducting sphere of radius $R$ carries charge $Q$. At its centre, the electric field and potential are",
  r"$E=0,\ V=\dfrac{Q}{4\pi\varepsilon_0R}$", [r"$E=0,\ V=0$", r"$E=\dfrac{Q}{4\pi\varepsilon_0R^2},\ V=0$", r"$E=\dfrac{Q}{4\pi\varepsilon_0R^2},\ V=\dfrac{Q}{4\pi\varepsilon_0R}$"],
  [r"Field inside a conductor is zero", r"So the potential inside equals the surface potential $\dfrac{kQ}{R}$"]),
 ("MHT-CET 2020 · 16 Oct (M)", r"A charged sphere of radius $R$ produces field $E$ at distance $r$ from its centre ($r>R$). Its surface charge density is",
  r"$\dfrac{\varepsilon_0 E r^2}{R^2}$", [r"$\dfrac{\varepsilon_0 E R^2}{r^2}$", r"$\varepsilon_0E$", r"$\dfrac{E r^2}{\varepsilon_0R^2}$"],
  [r"$E=\dfrac{\sigma\cdot4\pi R^2}{4\pi\varepsilon_0r^2}=\dfrac{\sigma R^2}{\varepsilon_0r^2}$", r"$\sigma=\dfrac{\varepsilon_0Er^2}{R^2}$"]),
], tip=r"Sheet: $\sigma/2\varepsilon_0$. Conductor surface: $\sigma/\varepsilon_0$. Mixing these two up is the most common mistake.")

# ─────────────── 5. Electric potential ───────────────
topic("potential", "Electric Potential & Potential Difference",
r"""<p><b>Potential</b> at a point is the work done per unit charge to bring a positive test charge from infinity to that point. It is a <b>scalar</b>, so potentials from several charges simply add (with sign).</p>
<p>No work is done in moving a charge along an <b>equipotential surface</b>. The field points from higher to lower potential: $E=-\dfrac{dV}{dr}$.</p>""",
[["Point charge", r"V=\dfrac{1}{4\pi\varepsilon_0}\,\dfrac{q}{r}"], ["Work by external agent", r"W=q\,(V_B-V_A)"],
 ["Field from potential", r"E_x=-\dfrac{\partial V}{\partial x},\ E_y=-\dfrac{\partial V}{\partial y}"], ["Uniform field", r"V_A-V_B=E\,d"],
 ["n drops combine into one", r"V_{\text{big}}=n^{2/3}V,\quad q_{\text{big}}=nq"]],
[
 ("MHT-CET 2025 · 25 Apr (E)", r"27 identical charged drops, each at potential $V$, combine into one big drop. The potential of the big drop is",
  r"$9V$", [r"$27V$", r"$3V$", r"$V$"],
  [r"Charge becomes $27q$; volume $\times27$ means radius $\times3$", r"$V_{\text{big}}=\dfrac{k(27q)}{3r}=9V$"]),
 ("MHT-CET 2025 · 20 Apr (M)", r"$n$ identical drops, each at potential $V$, merge into a single drop. Its potential is",
  r"$n^{2/3}V$", [r"$nV$", r"$n^{1/3}V$", r"$n^{4/3}V$"],
  [r"Charge $\times n$, radius $\times n^{1/3}$", r"$V\propto\dfrac qr\Rightarrow V_{\text{big}}=\dfrac{n}{n^{1/3}}V=n^{2/3}V$"]),
 ("MHT-CET 2025 · 23 Apr (M)", r"Charges of $1\ \mu\text{C}$ each are placed at the six corners of a regular hexagon of side $6\ \text{cm}$. The potential at its centre is",
  r"$9\times10^{5}\ \text{V}$", [r"$1.5\times10^{5}\ \text{V}$", r"zero", r"$5.4\times10^{5}\ \text{V}$"],
  [r"Each corner is $6\ \text{cm}$ from the centre", r"$V=6\times\dfrac{kq}{a}=6\times\dfrac{9\times10^{9}\times10^{-6}}{0.06}=9\times10^{5}\ \text{V}$"]),
 ("MHT-CET 2026 · 20 Apr (M)", r"Two charges, each $-q$, are a distance $d$ apart. The potential at the midpoint is",
  r"$-\dfrac{q}{\pi\varepsilon_0 d}$", [r"zero", r"$-\dfrac{q}{2\pi\varepsilon_0 d}$", r"$-\dfrac{q}{4\pi\varepsilon_0 d}$"],
  [r"Each is at $d/2$: $V=2\times\dfrac{k(-q)}{d/2}=-\dfrac{4kq}{d}$", r"$-\dfrac{4q}{4\pi\varepsilon_0d}=-\dfrac{q}{\pi\varepsilon_0d}$ (potentials add — they do not cancel)"]),
 ("MHT-CET 2024 · 15 May (E)", r"Charges $+2\ \mu\text{C}$ at A and $-1\ \mu\text{C}$ at B are $1\ \text{m}$ apart. The point between them where the potential is zero is at a distance from A of",
  r"$\dfrac23\ \text{m}$", [r"$\dfrac13\ \text{m}$", r"$\dfrac12\ \text{m}$", r"$\dfrac34\ \text{m}$"],
  [r"$\dfrac{k(2)}{x}+\dfrac{k(-1)}{1-x}=0$", r"$2(1-x)=x\Rightarrow x=\dfrac23\ \text{m}$"]),
 ("MHT-CET 2024 · 2 May (M)", r"The work done in moving a $2\ \mu\text{C}$ charge from a point at $10\ \text{V}$ to a point at $60\ \text{V}$ is",
  r"$1\times10^{-4}\ \text{J}$", [r"$1.2\times10^{-4}\ \text{J}$", r"$2\times10^{-5}\ \text{J}$", r"$5\times10^{-5}\ \text{J}$"],
  [r"$W=q(V_B-V_A)=2\times10^{-6}\times(60-10)=1\times10^{-4}\ \text{J}$"]),
 ("MHT-CET 2025 · 19 Apr (E)", r"The potential in a region is $V=5x^2+10y$ volt ($x,y$ in metre). The magnitude of the field at $(1,\,1)$ is",
  r"$10\sqrt2\ \text{V/m}$", [r"$20\ \text{V/m}$", r"$10\ \text{V/m}$", r"$15\ \text{V/m}$"],
  [r"$E_x=-\dfrac{\partial V}{\partial x}=-10x=-10$, $\ E_y=-\dfrac{\partial V}{\partial y}=-10$", r"$|E|=\sqrt{10^2+10^2}=10\sqrt2\ \text{V/m}$"]),
 ("MHT-CET 2024 · 4 May (E)", r"A charge $Q$ is at the centre of a square. The work done in carrying a charge $q$ from one corner to the opposite corner is",
  r"zero", [r"$\dfrac{kQq}{a}$", r"$\dfrac{2kQq}{a}$", r"$\dfrac{kQq}{\sqrt2\,a}$"],
  [r"All corners are at the same distance from $Q$, so they have the same potential", r"$W=q\,\Delta V=0$"]),
 ("MHT-CET 2024 · 10 May (E)", r"The work done in moving a charge along an equipotential surface is",
  r"zero", [r"always positive", r"always negative", r"equal to $qV$"],
  [r"$\Delta V=0$ along an equipotential, so $W=q\Delta V=0$", r"The field is perpendicular to the surface, so the force does no work"]),
 ("MHT-CET 2021 · 24 Sep (M)", r"In a uniform field of $100\ \text{V/m}$ along the $x$-axis, point A is at $x=0$ and B at $x=2\ \text{m}$. Then $V_A-V_B$ is",
  r"$200\ \text{V}$", [r"$-200\ \text{V}$", r"$50\ \text{V}$", r"zero"],
  [r"Potential falls along the field direction", r"$V_A-V_B=Ed=100\times2=200\ \text{V}$"]),
], tip=r"Potential is a scalar: add with signs, no vectors needed. Field is a vector: always check directions.")

# ─────────────── 6. Potential energy ───────────────
topic("potential-energy", "Electric Potential Energy",
r"""<p>The <b>potential energy</b> of a system of charges is the work needed to assemble it from infinity. For a group of charges, add $\dfrac{kq_iq_j}{r_{ij}}$ for <b>every pair</b> once.</p>
<p>When a charge is accelerated through a potential difference $V$, it gains kinetic energy $qV$.</p>""",
[["Two charges", r"U=\dfrac{1}{4\pi\varepsilon_0}\,\dfrac{q_1q_2}{r}"], ["System of charges", r"U=\sum_{\text{pairs}}\dfrac{kq_iq_j}{r_{ij}}"],
 ["Accelerated through V", r"\tfrac12mv^2=qV\ \Rightarrow\ v=\sqrt{\dfrac{2qV}{m}}"], ["1 electron-volt", r"1\ \text{eV}=1.6\times10^{-19}\ \text{J}"],
 ["Distance of closest approach", r"r_0=\dfrac{1}{4\pi\varepsilon_0}\,\dfrac{(2e)(Ze)}{K}"]],
[
 ("MHT-CET 2025 · 22 Apr (E)", r"Three equal charges $q$ are at the corners of an equilateral triangle of side $a$. The potential energy of the system is",
  r"$\dfrac{3q^2}{4\pi\varepsilon_0 a}$", [r"$\dfrac{q^2}{4\pi\varepsilon_0 a}$", r"$\dfrac{3q^2}{4\pi\varepsilon_0 a^2}$", r"zero"],
  [r"There are 3 pairs, each at distance $a$", r"$U=3\times\dfrac{kq^2}{a}$"]),
 ("MHT-CET 2026 · 17 Apr (E)", r"Charges $q$, $q$ and $Q$ are at the corners of an equilateral triangle. The potential energy of the system is zero when $Q$ is",
  r"$-\dfrac q2$", [r"$-q$", r"$-2q$", r"$+\dfrac q2$"],
  [r"$\dfrac{k}{a}\,(q\cdot q+qQ+qQ)=0$", r"$q^2+2qQ=0\Rightarrow Q=-\dfrac q2$"]),
 ("MHT-CET 2023 · 12 May (E)", r"In a right-angled isosceles triangle with equal sides $a$, charges $+q$ are at the two ends of the hypotenuse and $Q$ is at the right-angle corner. The energy of the system is zero when $Q$ is",
  r"$-\dfrac{q}{2\sqrt2}$", [r"$-\dfrac{q}{\sqrt2}$", r"$-2q$", r"$-\sqrt2\,q$"],
  [r"Hypotenuse $=a\sqrt2$: $\ \dfrac{kq^2}{a\sqrt2}+2\cdot\dfrac{kqQ}{a}=0$", r"$Q=-\dfrac{q}{2\sqrt2}$"]),
 ("MHT-CET 2023 · 11 May (M)", r"Two charges $q$ are a distance $r$ apart, and a charge $Q$ is placed midway between them. The potential energy of the system is zero if $Q$ is",
  r"$-\dfrac q4$", [r"$-\dfrac q2$", r"$-q$", r"$+\dfrac q4$"],
  [r"$\dfrac{kq^2}{r}+2\cdot\dfrac{kqQ}{r/2}=0$", r"$q+4Q=0\Rightarrow Q=-\dfrac q4$"]),
 ("MHT-CET 2026 · 13 May (M)", r"Three charges $q$ are at the corners of an equilateral triangle of side $a$. If the side is made $2a$, the potential energy of the system",
  r"decreases by $\dfrac{3kq^2}{2a}$", [r"increases by $\dfrac{3kq^2}{2a}$", r"decreases by $\dfrac{3kq^2}{a}$", r"does not change"],
  [r"$U_i=\dfrac{3kq^2}{a}$, $\ U_f=\dfrac{3kq^2}{2a}$", r"Change $=-\dfrac{3kq^2}{2a}$ (like charges move apart, so energy falls)"]),
 ("MHT-CET 2023 · 11 May (E)", r"An electron starting from rest is accelerated through $100\ \text{V}$. Its speed becomes about $(e/m=1.76\times10^{11}\ \text{C/kg})$",
  r"$5.9\times10^{6}\ \text{m/s}$", [r"$3.5\times10^{13}\ \text{m/s}$", r"$5.9\times10^{5}\ \text{m/s}$", r"$1.9\times10^{6}\ \text{m/s}$"],
  [r"$v=\sqrt{2\,\dfrac em\,V}=\sqrt{2\times1.76\times10^{11}\times100}$", r"$v=\sqrt{3.52\times10^{13}}\approx5.9\times10^{6}\ \text{m/s}$"]),
 ("MHT-CET 2021 · 22 Sep (E)", r"Two particles of equal mass with charges $q$ and $4q$ are accelerated from rest through the same potential difference. The ratio of their speeds is",
  r"$1 : 2$", [r"$1 : 4$", r"$2 : 1$", r"$1 : 16$"],
  [r"$\tfrac12mv^2=qV\Rightarrow v\propto\sqrt q$", r"$\sqrt{q}:\sqrt{4q}=1:2$"]),
 ("MHT-CET 2026 · 19 Apr (E)", r"An $\alpha$-particle of kinetic energy $K$ moves head-on towards a nucleus of charge $Ze$. Its distance of closest approach is",
  r"$\dfrac{2Ze^2}{4\pi\varepsilon_0K}$", [r"$\dfrac{Ze^2}{4\pi\varepsilon_0K}$", r"$\dfrac{Ze^2}{8\pi\varepsilon_0K}$", r"$\dfrac{4Ze^2}{4\pi\varepsilon_0K}$"],
  [r"At the closest point, all KE becomes PE: $K=\dfrac{k(2e)(Ze)}{r_0}$", r"$r_0=\dfrac{2Ze^2}{4\pi\varepsilon_0K}$"]),
], tip=r"Count pairs, not charges: 3 charges → 3 pairs, 4 charges → 6 pairs.")

# ─────────────── 7. Electric dipole ───────────────
topic("dipole", "Electric Dipole",
r"""<p>An <b>electric dipole</b> is a pair of equal and opposite charges $\pm q$ separated by $2a$. Its dipole moment $\vec p=q(2\vec a)$ points from $-q$ to $+q$.</p>
<p>In a <b>uniform</b> field a dipole feels <b>zero net force</b> but a <b>torque</b> that tries to align it with the field. It has least energy when aligned ($\theta=0^\circ$) and most when anti-aligned ($\theta=180^\circ$).</p>""",
[["Dipole moment", r"p=q\,(2a)"], ["Axial field / equatorial field", r"E_{\text{ax}}=\dfrac{2kp}{r^3},\qquad E_{\text{eq}}=\dfrac{kp}{r^3}"],
 ["Potential on axis", r"V=\dfrac{kp}{r^2}\ \ (\text{zero on the equator})"], ["Torque", r"\tau=pE\sin\theta"],
 ["Potential energy", r"U=-pE\cos\theta"], ["Work to rotate from θ₁ to θ₂", r"W=pE\,(\cos\theta_1-\cos\theta_2)"]],
[
 ("MHT-CET 2024 · 10 May (E)", r"The potential at a point on the axis of a short dipole, at distance $r$, is proportional to",
  r"$\dfrac{1}{r^2}$", [r"$\dfrac1r$", r"$\dfrac{1}{r^3}$", r"$r$"],
  [r"$V=\dfrac{kp\cos\theta}{r^2}$; on the axis $\cos\theta=1$", r"So $V\propto\dfrac{1}{r^2}$ (the field goes as $1/r^3$)"]),
 ("MHT-CET 2023 · 14 May (E)", r"At the same distance from a short dipole, the ratio of the axial field to the equatorial field is",
  r"$2 : 1$", [r"$1 : 2$", r"$1 : 1$", r"$4 : 1$"],
  [r"$E_{\text{ax}}=\dfrac{2kp}{r^3}$, $\ E_{\text{eq}}=\dfrac{kp}{r^3}$", r"Ratio $=2:1$"]),
 ("MHT-CET 2026 · 17 Apr (M)", r"A dipole of length $2\ \text{cm}$ is at $30^\circ$ to a field of $2\times10^{5}\ \text{N/C}$ and feels a torque of $8\ \text{N m}$. The charge on the dipole is",
  r"$4\times10^{-3}\ \text{C}$", [r"$2\times10^{-3}\ \text{C}$", r"$8\times10^{-3}\ \text{C}$", r"$4\times10^{-4}\ \text{C}$"],
  [r"$\tau=q(2a)E\sin\theta$", r"$q=\dfrac{8}{0.02\times2\times10^{5}\times\frac12}=\dfrac{8}{2000}=4\times10^{-3}\ \text{C}$"]),
 ("MHT-CET 2023 · 10 May (M)", r"A dipole of moment $4\times10^{-9}\ \text{C m}$ is in a uniform field of $5\times10^{4}\ \text{N/C}$. The maximum torque on it is",
  r"$2\times10^{-4}\ \text{N m}$", [r"$2\times10^{-5}\ \text{N m}$", r"$1.25\times10^{-13}\ \text{N m}$", r"zero"],
  [r"Maximum torque at $\theta=90^\circ$: $\tau_{\max}=pE$", r"$4\times10^{-9}\times5\times10^{4}=2\times10^{-4}\ \text{N m}$"]),
 ("MHT-CET 2026 · 19 May (E)", r"The potential energy of a dipole in a uniform electric field is maximum when the angle between $\vec p$ and $\vec E$ is",
  r"$180^\circ$", [r"$0^\circ$", r"$90^\circ$", r"$45^\circ$"],
  [r"$U=-pE\cos\theta$", r"Largest when $\cos\theta=-1$, i.e. $\theta=180^\circ$ (unstable equilibrium)"]),
 ("MHT-CET 2024 · 3 May (M)", r"The work done in rotating a dipole of moment $p$ from the direction of a uniform field $E$ to the opposite direction is",
  r"$2pE$", [r"$pE$", r"zero", r"$-2pE$"],
  [r"$W=pE(\cos0^\circ-\cos180^\circ)=pE(1-(-1))=2pE$"]),
 ("MHT-CET 2021 · 20 Sep (M)", r"A dipole is placed at an angle to a uniform electric field. It experiences",
  r"a torque but no net force", [r"a net force but no torque", r"both a net force and a torque", r"neither a force nor a torque"],
  [r"Forces $+qE$ and $-qE$ are equal and opposite, so the net force is zero", r"They act at different points, so they form a couple (torque)"]),
 ("MHT-CET 2023 · 13 May (M)", r"The axial field of a short dipole at distance $r_1$ equals its equatorial field at distance $r_2$. Then $r_1 : r_2$ is",
  r"$2^{1/3} : 1$", [r"$2 : 1$", r"$1 : 2^{1/3}$", r"$\sqrt2 : 1$"],
  [r"$\dfrac{2kp}{r_1^3}=\dfrac{kp}{r_2^3}$", r"$\dfrac{r_1^3}{r_2^3}=2\Rightarrow r_1:r_2=2^{1/3}:1$"]),
 ("MHT-CET 2019 · 3 May (M)", r"The dimensional formula of electric dipole moment is",
  r"$[\text{L}^1\text{T}^1\text{A}^1]$", [r"$[\text{L}^{-1}\text{T}^1\text{A}^1]$", r"$[\text{L}^2\text{T}^1\text{A}^1]$", r"$[\text{M}^1\text{L}^1\text{T}^{-3}\text{A}^{-1}]$"],
  [r"$p=q\times d$ and $q=It$", r"$[p]=[\text{A T}][\text{L}]=[\text{L}^1\text{T}^1\text{A}^1]$"]),
], tip=r"Remember the pattern: potential $\propto 1/r^2$, field $\propto 1/r^3$, axial field = 2 × equatorial field.")

# ─────────────── 8. Conductors ───────────────
topic("conductors", "Conductors, Charge Distribution & Van de Graaff",
r"""<p>In electrostatic equilibrium, a conductor has <b>zero field inside</b>, all excess charge on its <b>outer surface</b>, and the <b>same potential</b> everywhere. The field just outside is perpendicular to the surface.</p>
<p>Charge density is highest where the surface is most curved (sharp points) — this <b>action of points</b> (corona discharge) and the fact that charge moves to the outer surface are the principles of the <b>Van de Graaff generator</b>.</p>""",
[["Conductor surface", r"E=\dfrac{\sigma}{\varepsilon_0},\quad E_{\text{inside}}=0"], ["Spheres joined by a wire (same V)", r"\dfrac{Q_1}{Q_2}=\dfrac{r_1}{r_2},\qquad \dfrac{\sigma_1}{\sigma_2}=\dfrac{r_2}{r_1}"],
 ["Maximum charge on a sphere in air", r"Q_{\max}=4\pi\varepsilon_0R^2E_{\text{breakdown}}"], ["Dielectric strength of air", r"\approx3\times10^{6}\ \text{V/m}"]],
[
 ("MHT-CET 2021 · 22 Sep (E)", r"Two charged spheres of radii $r_1$ and $r_2$ are at the same potential. The ratio of their surface charge densities $\sigma_1:\sigma_2$ is",
  r"$r_2 : r_1$", [r"$r_1 : r_2$", r"$r_1^2 : r_2^2$", r"$r_2^2 : r_1^2$"],
  [r"$V=\dfrac{kQ}{r}=\dfrac{\sigma r}{\varepsilon_0}$; same $V$ means $\sigma r$ is the same", r"So $\sigma\propto\dfrac1r$: $\ \sigma_1:\sigma_2=r_2:r_1$"]),
 ("MHT-CET 2023 · 13 May (M)", r"Two conducting spheres of radii $1\ \text{cm}$ and $3\ \text{cm}$ are charged and joined by a thin wire. The ratio of their charges is",
  r"$1 : 3$", [r"$3 : 1$", r"$1 : 9$", r"$1 : 1$"],
  [r"Joined spheres reach the same potential: $\dfrac{Q_1}{r_1}=\dfrac{Q_2}{r_2}$", r"$Q_1:Q_2=r_1:r_2=1:3$"]),
 ("MHT-CET 2024 · 4 May (M)", r"A sphere of radius $R$ with charge $Q$ is touched to an uncharged sphere of radius $R/2$ (far apart otherwise). The charge on the smaller sphere becomes",
  r"$\dfrac Q3$", [r"$\dfrac Q2$", r"$\dfrac{2Q}{3}$", r"$\dfrac Q4$"],
  [r"Charge divides in the ratio of radii: $R : \dfrac R2=2:1$", r"Smaller sphere gets $\dfrac13Q$"]),
 ("MHT-CET 2023 · 13 May (M)", r"Which statement about a charged conductor in electrostatic equilibrium is <b>wrong</b>?",
  r"The field inside the conductor is non-zero", [r"Excess charge resides on its outer surface", r"Its surface is an equipotential", r"The field just outside is normal to the surface"],
  [r"Free electrons would move if there were any field inside", r"So in equilibrium $E_{\text{inside}}=0$; the other three statements are true"]),
 ("MHT-CET 2024 · 9 May (E)", r"The Van de Graaff generator works on the principle of",
  r"action of points and charge residing on the outer surface of a conductor", [r"electromagnetic induction", r"the heating effect of current", r"photoelectric emission"],
  [r"Sharp combs spray charge onto a moving belt (action of points / corona discharge)", r"The charge moves to the outer surface of the hollow dome, building a very high potential"]),
 ("MHT-CET 2022 · 7 Aug (E)", r"A conducting sphere of radius $3\ \text{cm}$ is in air (dielectric strength $3\times10^{6}\ \text{V/m}$). The maximum charge it can hold is",
  r"$3\times10^{-7}\ \text{C}$", [r"$3\times10^{-5}\ \text{C}$", r"$9\times10^{-7}\ \text{C}$", r"$1\times10^{-7}\ \text{C}$"],
  [r"$E_{\text{surface}}=\dfrac{kQ}{R^2}\le3\times10^{6}$", r"$Q=\dfrac{R^2E}{k}=\dfrac{(0.03)^2\times3\times10^{6}}{9\times10^{9}}=3\times10^{-7}\ \text{C}$"]),
 ("MHT-CET 2021 · 20 Sep (M)", r"A point charge $q$ is at the centre of an uncharged conducting spherical shell of inner radius $a$ and outer radius $b$. The charge densities on the inner and outer surfaces are",
  r"$-\dfrac{q}{4\pi a^2}$ and $+\dfrac{q}{4\pi b^2}$", [r"$+\dfrac{q}{4\pi a^2}$ and $-\dfrac{q}{4\pi b^2}$", r"zero and $\dfrac{q}{4\pi b^2}$", r"$-\dfrac{q}{4\pi a^2}$ and zero"],
  [r"Field inside the metal is zero, so the inner surface gets $-q$", r"The shell is neutral, so the outer surface gets $+q$; divide each by its area"]),
 ("MHT-CET 2022 · 8 Aug (E)", r"A solid metal sphere and a hollow metal sphere of the same radius are given equal charges. Then",
  r"both have the same potential", [r"the solid sphere has higher potential", r"the hollow sphere has higher potential", r"the hollow sphere holds less charge"],
  [r"In both cases the charge sits on the outer surface", r"So both behave identically: $V=\dfrac{kQ}{R}$"]),
], tip=r"Joined spheres: charge ∝ radius, but surface density ∝ 1/radius — smaller sphere, denser charge.")

# ─────────────── 9. Dielectrics ───────────────
topic("dielectrics", "Dielectrics & Polarisation",
r"""<p>A <b>dielectric</b> is an insulator. In a field its molecules become (or line up as) tiny dipoles — this is <b>polarisation</b>. The induced surface charges set up a field opposite to the applied one, so the field inside is reduced by the factor $K$.</p>
<p><b>Polar molecules</b> (H₂O, HCl, NH₃) have a permanent dipole moment, but their random orientation gives zero net moment without a field. <b>Non-polar</b> molecules (O₂, N₂, CO₂, CH₄) have none until a field is applied.</p>""",
[["Dielectric constant", r"K=\dfrac{\varepsilon}{\varepsilon_0}=\dfrac{E_0}{E}=1+\chi"], ["Field inside a dielectric", r"E=\dfrac{E_0}{K}"],
 ["Polarisation", r"P=\dfrac{\text{dipole moment}}{\text{volume}}=\chi\,\varepsilon_0E\quad(\text{C/m}^2)"], ["Induced (bound) charge", r"\sigma_b=\sigma\left(1-\dfrac1K\right)"]],
[
 ("MHT-CET 2025 · 23 Apr (E)", r"Which of the following molecules is polar?",
  r"$\text{H}_2\text{O}$", [r"$\text{CO}_2$", r"$\text{CH}_4$", r"$\text{O}_2$"],
  [r"$\text{H}_2\text{O}$ is bent, so the bond dipoles do not cancel", r"$\text{CO}_2$ is linear and $\text{CH}_4$ is symmetric, so their moments cancel; $\text{O}_2$ has no bond dipole"]),
 ("MHT-CET 2026 · 20 Apr (E)", r"Which statement about polar molecules is <b>wrong</b>?",
  r"Each molecule has zero dipole moment when no field is applied", [r"Each molecule has a permanent dipole moment", r"Without a field the net dipole moment of the material is zero", r"In a field the dipoles tend to align with it"],
  [r"Polar molecules always have their own dipole moment", r"Only the <b>net</b> moment of the material is zero without a field, because of random orientation"]),
 ("MHT-CET 2024 · 16 May (M)", r"A slab of dielectric constant $K$ is placed in a uniform field $E_0$ (perpendicular to its faces). The field inside the slab is",
  r"$\dfrac{E_0}{K}$", [r"$KE_0$", r"$E_0$", r"zero"],
  [r"The induced charges on the slab faces oppose the applied field", r"The field is reduced by the factor $K$: $E=E_0/K$"]),
 ("MHT-CET 2019 · 3 May (M)", r"The dimensional formula of electric polarisation is",
  r"$[\text{L}^{-2}\text{T}^1\text{A}^1]$", [r"$[\text{L}^{-1}\text{T}^1\text{A}^1]$", r"$[\text{L}^{1}\text{T}^1\text{A}^1]$", r"$[\text{M}^1\text{L}^{-2}\text{T}^1\text{A}^1]$"],
  [r"Polarisation = dipole moment per unit volume, unit C/m²", r"$[\text{A T}][\text{L}^{-2}]=[\text{L}^{-2}\text{T}^1\text{A}^1]$"]),
 ("Practice (CET pattern)", r"A capacitor plate has charge density $\sigma$ and the gap is filled with a dielectric of constant $K=4$. The induced charge density on the dielectric surface is",
  r"$\dfrac{3\sigma}{4}$", [r"$\dfrac{\sigma}{4}$", r"$\sigma$", r"$4\sigma$"],
  [r"$\sigma_b=\sigma\left(1-\dfrac1K\right)=\sigma\left(1-\dfrac14\right)=\dfrac{3\sigma}{4}$"]),
 ("Practice (CET pattern)", r"The dielectric constant of a medium is $K$. Its electric susceptibility is",
  r"$K-1$", [r"$K+1$", r"$\dfrac1K$", r"$K$"],
  [r"$K=1+\chi$, so $\chi=K-1$"]),
], tip=r"Polar or not? Ask whether the shape is symmetric. Symmetric (CO₂, CH₄, O₂) → non-polar. Bent or lopsided (H₂O, NH₃, HCl) → polar.")

# ─────────────── 10. Capacitors ───────────────
topic("capacitance", "Capacitors & Capacitance",
r"""<p>A <b>capacitor</b> stores charge and energy. Its capacitance $C=Q/V$ depends only on its geometry and the medium between the plates, not on $Q$ or $V$. Unit: farad (F).</p>
<p>Filling the gap with a dielectric multiplies the capacitance by $K$. A slab of thickness $t$ (less than the gap) acts as if it reduced the gap by $t(1-1/K)$. A <b>metal</b> slab behaves like $K=\infty$.</p>""",
[["Definition", r"C=\dfrac QV"], ["Parallel-plate capacitor", r"C=\dfrac{\varepsilon_0KA}{d}"], ["Isolated sphere", r"C=4\pi\varepsilon_0R"],
 ["Dielectric slab of thickness t", r"C=\dfrac{\varepsilon_0A}{d-t+\dfrac tK}"], ["Metal slab of thickness t", r"C=\dfrac{\varepsilon_0A}{d-t}"],
 ["Two dielectrics side by side", r"C=\dfrac{\varepsilon_0A}{2d}\,(K_1+K_2)"]],
[
 ("MHT-CET 2025 · 22 Apr (E)", r"Treating the Earth as a conducting sphere of radius $6400\ \text{km}$, its capacitance is about",
  r"$711\ \mu\text{F}$", [r"$7.11\ \mu\text{F}$", r"$71.1\ \text{mF}$", r"$1\ \text{F}$"],
  [r"$C=4\pi\varepsilon_0R=\dfrac Rk=\dfrac{6.4\times10^{6}}{9\times10^{9}}$", r"$C\approx7.11\times10^{-4}\ \text{F}=711\ \mu\text{F}$"]),
 ("MHT-CET 2024 · 3 May (M)", r"The plates of a parallel-plate capacitor are circular. If their radius is doubled and the separation is halved, the capacitance becomes",
  r"$8$ times", [r"$4$ times", r"$2$ times", r"unchanged"],
  [r"$C\propto\dfrac{A}{d}\propto\dfrac{r^2}{d}$", r"$\dfrac{2^2}{1/2}=8$"]),
 ("MHT-CET 2025 · 21 Apr (E)", r"A capacitor has plate area $50\ \text{cm}^2$ and separation $3\ \text{mm}$. A slab $1\ \text{mm}$ thick with $K=4$ is placed between the plates. The capacitance is about",
  r"$19.7\ \text{pF}$", [r"$14.8\ \text{pF}$", r"$59\ \text{pF}$", r"$29.5\ \text{pF}$"],
  [r"$C=\dfrac{\varepsilon_0A}{d-t+t/K}=\dfrac{8.85\times10^{-12}\times50\times10^{-4}}{(3-1+0.25)\times10^{-3}}$", r"$C=\dfrac{4.43\times10^{-14}}{2.25\times10^{-3}}\approx1.97\times10^{-11}\ \text{F}=19.7\ \text{pF}$"]),
 ("MHT-CET 2024 · 4 May (M)", r"A capacitor has plate area $40\ \text{cm}^2$ and separation $2\ \text{mm}$. A slab $1\ \text{mm}$ thick with $K=5$ is inserted. The capacitance is about",
  r"$29.5\ \text{pF}$", [r"$17.7\ \text{pF}$", r"$88.5\ \text{pF}$", r"$35.4\ \text{pF}$"],
  [r"$d-t+\dfrac tK=(2-1+0.2)\ \text{mm}=1.2\ \text{mm}$", r"$C=\dfrac{8.85\times10^{-12}\times40\times10^{-4}}{1.2\times10^{-3}}\approx2.95\times10^{-11}\ \text{F}=29.5\ \text{pF}$"]),
 ("MHT-CET 2025 · 26 Apr (M)", r"Half the gap of an air capacitor (thickness $d/2$, full plate area) is filled with a dielectric of constant $K$. The ratio of new to old capacitance is",
  r"$\dfrac{2K}{K+1}$", [r"$\dfrac{K+1}{2}$", r"$\dfrac{K+1}{2K}$", r"$K$"],
  [r"$C'=\dfrac{\varepsilon_0A}{\frac d2+\frac{d}{2K}}=\dfrac{\varepsilon_0A}{d}\cdot\dfrac{2K}{K+1}$", r"So $\dfrac{C'}{C}=\dfrac{2K}{K+1}$"]),
 ("MHT-CET 2025 · 23 Apr (M)", r"A metal sheet of thickness $d/2$ is inserted between the plates of an air capacitor (separation $d$). The ratio of new to old capacitance is",
  r"$2$", [r"$\dfrac12$", r"$1$", r"$4$"],
  [r"A metal slab simply removes its thickness from the gap", r"$C'=\dfrac{\varepsilon_0A}{d-d/2}=2C$"]),
 ("MHT-CET 2023 · 14 May (E)", r"The plate area of an air capacitor is divided into two equal halves filled with dielectrics $K_1$ and $K_2$ (side by side, each across the full gap $d$). The capacitance is",
  r"$\dfrac{\varepsilon_0A}{2d}(K_1+K_2)$", [r"$\dfrac{\varepsilon_0A}{d}\cdot\dfrac{K_1K_2}{K_1+K_2}$", r"$\dfrac{2\varepsilon_0A}{d}\cdot\dfrac{K_1K_2}{K_1+K_2}$", r"$\dfrac{\varepsilon_0A}{d}(K_1+K_2)$"],
  [r"Side by side = two capacitors in parallel, each of area $A/2$", r"$C=\dfrac{K_1\varepsilon_0A}{2d}+\dfrac{K_2\varepsilon_0A}{2d}$"]),
 ("MHT-CET 2023 · 13 May (E)", r"An air capacitor is filled with a dielectric of $K=8$ and its capacitance becomes 16 times. The new plate separation is",
  r"$\dfrac d2$", [r"$2d$", r"$\dfrac d4$", r"$d$"],
  [r"$C'=\dfrac{8\varepsilon_0A}{d'}=16\,\dfrac{\varepsilon_0A}{d}$", r"$d'=\dfrac d2$"]),
], tip=r"Slab in series with the gap → use $d-t+t/K$. Slabs side by side → add them like parallel capacitors.")

# ─────────────── 11. Combinations ───────────────
topic("combinations", "Combination of Capacitors",
r"""<p><b>Series:</b> same charge on each capacitor; voltages add; the smallest capacitor takes the largest voltage. <b>Parallel:</b> same voltage; charges add.</p>
<p>When charged capacitors are joined, <b>charge is conserved</b> but some energy is always lost as heat (and radiation) in the connecting wires.</p>""",
[["Series", r"\dfrac1{C_s}=\dfrac1{C_1}+\dfrac1{C_2}+\cdots"], ["Parallel", r"C_p=C_1+C_2+\cdots"],
 ["Voltage across C₁ in series", r"V_1=\dfrac{C_2}{C_1+C_2}\,V"], ["Common potential", r"V=\dfrac{C_1V_1+C_2V_2}{C_1+C_2}"],
 ["Energy lost on joining", r"\Delta U=\dfrac{C_1C_2}{2(C_1+C_2)}\,(V_1-V_2)^2"], ["n identical capacitors", r"C_s=\dfrac Cn,\qquad C_p=nC"]],
[
 ("MHT-CET 2026 · 14 May (E)", r"A $20\ \mu\text{F}$ capacitor charged to $500\ \text{V}$ is connected in parallel with an uncharged $30\ \mu\text{F}$ capacitor. The common potential is",
  r"$200\ \text{V}$", [r"$300\ \text{V}$", r"$250\ \text{V}$", r"$500\ \text{V}$"],
  [r"Charge is conserved: $Q=20\times500=10000\ \mu\text{C}$", r"$V=\dfrac{10000}{20+30}=200\ \text{V}$"]),
 ("MHT-CET 2025 · 23 Apr (E)", r"Capacitors of $100\ \mu\text{F}$ at $20\ \text{V}$ and $50\ \mu\text{F}$ at $40\ \text{V}$ are joined in parallel (positive to positive). The common potential is",
  r"$26.7\ \text{V}$", [r"$30\ \text{V}$", r"$20\ \text{V}$", r"$33.3\ \text{V}$"],
  [r"Total charge $=100(20)+50(40)=4000\ \mu\text{C}$", r"$V=\dfrac{4000}{150}\approx26.7\ \text{V}$"]),
 ("MHT-CET 2026 · 15 Apr (E)", r"Capacitors $C_1$ and $C_2$ are in series across a supply $V$. The potential difference across $C_1$ is",
  r"$\dfrac{C_2V}{C_1+C_2}$", [r"$\dfrac{C_1V}{C_1+C_2}$", r"$\dfrac{(C_1+C_2)V}{C_1}$", r"$\dfrac{C_1C_2V}{C_1+C_2}$"],
  [r"Same charge: $Q=\dfrac{C_1C_2}{C_1+C_2}V$", r"$V_1=\dfrac{Q}{C_1}=\dfrac{C_2V}{C_1+C_2}$"]),
 ("MHT-CET 2026 · 18 Apr (E)", r"Three identical capacitors are connected first in series and then in parallel across the same supply. The ratio of energies stored (series : parallel) is",
  r"$1 : 9$", [r"$1 : 3$", r"$3 : 1$", r"$9 : 1$"],
  [r"$C_s=\dfrac C3$, $\ C_p=3C$; with the same $V$, $U\propto C$", r"$\dfrac{C/3}{3C}=\dfrac19$"]),
 ("MHT-CET 2024 · 9 May (E)", r"Four identical capacitors store the same energy in series (voltage $V_s$) as in parallel (voltage $V_p$). Then $V_s : V_p$ is",
  r"$4 : 1$", [r"$1 : 4$", r"$16 : 1$", r"$2 : 1$"],
  [r"$\tfrac12\cdot\dfrac C4\,V_s^2=\tfrac12\cdot4C\,V_p^2$", r"$V_s^2=16V_p^2\Rightarrow V_s:V_p=4:1$"]),
 ("MHT-CET 2024 · 10 May (M)", r"Seven capacitors of $2\ \mu\text{F}$ each are to give a total of $\dfrac{10}{11}\ \mu\text{F}$. The arrangement is",
  r"5 in parallel, connected in series with the other 2 (in series)", [r"5 in series, connected in parallel with the other 2", r"all 7 in series", r"4 in parallel, connected in series with the other 3 (in parallel)"],
  [r"5 in parallel give $10\ \mu\text{F}$; 2 in series give $1\ \mu\text{F}$", r"$10$ and $1$ in series: $\dfrac{10\times1}{10+1}=\dfrac{10}{11}\ \mu\text{F}$"]),
 ("MHT-CET 2023 · 11 May (M)", r"Two identical capacitors $C$, charged to $V_1$ and $V_2$, are joined (positive to positive). The loss of energy is",
  r"$\dfrac C4(V_1-V_2)^2$", [r"$\dfrac C2(V_1-V_2)^2$", r"$\dfrac C4(V_1^2-V_2^2)$", r"$C(V_1-V_2)^2$"],
  [r"$\Delta U=\dfrac{C_1C_2}{2(C_1+C_2)}(V_1-V_2)^2$", r"With $C_1=C_2=C$: $\dfrac{C^2}{4C}(V_1-V_2)^2=\dfrac C4(V_1-V_2)^2$"]),
 ("MHT-CET 2024 · 9 May (M)", r"A capacitor $C$ at potential $V$ and another $3C$ at $3V$ are joined in parallel with opposite plates connected. The final energy stored is",
  r"$8CV^2$", [r"$14CV^2$", r"$2CV^2$", r"$4CV^2$"],
  [r"Charges $CV$ and $9CV$ partly cancel: net $8CV$ on $4C$", r"$V'=2V$, so $U=\tfrac12(4C)(2V)^2=8CV^2$"]),
 ("MHT-CET 2022 · 11 Aug (M)", r"$n$ identical capacitors are charged in parallel to voltage $V$, then disconnected and reconnected in series (+ to −). The total voltage of the combination is",
  r"$nV$", [r"$V$", r"$\dfrac Vn$", r"$n^2V$"],
  [r"Each capacitor still has voltage $V$", r"In series, voltages add: $nV$"]),
 ("MHT-CET 2024 · 15 May (M)", r"Capacitors of $1$, $2$ and $3\ \mu\text{F}$ are in series across a battery. The ratio of the voltages across them is",
  r"$6 : 3 : 2$", [r"$1 : 2 : 3$", r"$3 : 2 : 1$", r"$2 : 3 : 6$"],
  [r"Same charge, so $V\propto\dfrac1C$", r"$1:\dfrac12:\dfrac13=6:3:2$"]),
], tip=r"Series → same Q, V ∝ 1/C. Parallel → same V, Q ∝ C. Joining charged capacitors → conserve Q, never energy.")

# ─────────────── 12. Energy ───────────────
topic("energy", "Energy Stored in a Capacitor",
r"""<p>Charging a capacitor stores energy in the electric field between its plates. If the battery is <b>disconnected</b>, the charge $Q$ stays fixed; if it stays <b>connected</b>, the voltage $V$ stays fixed. Decide which one is constant first.</p>""",
[["Energy stored", r"U=\tfrac12CV^2=\dfrac{Q^2}{2C}=\tfrac12QV"], ["Energy density", r"u=\tfrac12\varepsilon_0E^2"],
 ["Force between plates", r"F=\dfrac{Q^2}{2\varepsilon_0A}=\tfrac12QE"], ["Dielectric inserted, battery removed", r"C\to KC,\ V\to\dfrac VK,\ U\to\dfrac UK"],
 ["Dielectric inserted, battery connected", r"C\to KC,\ Q\to KQ,\ U\to KU"]],
[
 ("MHT-CET 2026 · 18 Apr (M)", r"A capacitor with charge $Q$ stores energy $W$. If the charge is increased to $3Q$, the energy becomes",
  r"$9W$", [r"$3W$", r"$\dfrac W3$", r"$6W$"],
  [r"$U=\dfrac{Q^2}{2C}\propto Q^2$", r"$3^2=9$, so $9W$"]),
 ("MHT-CET 2023 · 12 May (E)", r"When the charge on a capacitor is increased by $2\ \text{C}$, its energy increases by $44\%$. The original charge is",
  r"$10\ \text{C}$", [r"$20\ \text{C}$", r"$5\ \text{C}$", r"$12\ \text{C}$"],
  [r"$\dfrac{(Q+2)^2}{Q^2}=1.44\Rightarrow\dfrac{Q+2}{Q}=1.2$", r"$Q+2=1.2Q\Rightarrow Q=10\ \text{C}$"]),
 ("MHT-CET 2023 · 10 May (M)", r"The energy density between the plates of a charged air capacitor with field $E$ is",
  r"$\tfrac12\varepsilon_0E^2$", [r"$\varepsilon_0E^2$", r"$\tfrac12\varepsilon_0E$", r"$\dfrac{E^2}{2\varepsilon_0}$"],
  [r"$U=\tfrac12CV^2=\tfrac12\dfrac{\varepsilon_0A}{d}(Ed)^2=\tfrac12\varepsilon_0E^2(Ad)$", r"Dividing by the volume $Ad$: $u=\tfrac12\varepsilon_0E^2$"]),
 ("MHT-CET 2022 · 11 Aug (E)", r"A capacitor of capacitance $C$, plate separation $d$, is charged to potential $V$. The force of attraction between its plates is",
  r"$\dfrac{CV^2}{2d}$", [r"$\dfrac{CV^2}{d}$", r"$\dfrac{C^2V^2}{2d}$", r"$\dfrac{CV}{2d}$"],
  [r"$F=\tfrac12QE$, with $Q=CV$ and $E=\dfrac Vd$", r"$F=\tfrac12\,CV\cdot\dfrac Vd=\dfrac{CV^2}{2d}$"]),
 ("MHT-CET 2023 · 10 May (M)", r"An isolated capacitor $C$ has charge $Q$. Its plates are slowly pulled apart to three times the original separation. The work done is",
  r"$\dfrac{Q^2}{C}$", [r"$\dfrac{Q^2}{2C}$", r"$\dfrac{3Q^2}{2C}$", r"$\dfrac{Q^2}{3C}$"],
  [r"$Q$ is fixed and $C\to C/3$, so $U=\dfrac{Q^2}{2C}\to\dfrac{3Q^2}{2C}$", r"$W=\Delta U=\dfrac{3Q^2}{2C}-\dfrac{Q^2}{2C}=\dfrac{Q^2}{C}$"]),
 ("MHT-CET 2024 · 3 May (E)", r"A charged capacitor is disconnected from the battery and its plate separation is increased. Which statement is <b>incorrect</b>?",
  r"The field between the plates increases", [r"The charge stays the same", r"The capacitance decreases", r"The potential difference increases"],
  [r"$Q$ is fixed and $E=\dfrac{\sigma}{\varepsilon_0}=\dfrac{Q}{\varepsilon_0A}$ does not depend on $d$", r"So the field stays the same; $C$ falls and $V=Ed$ rises"]),
 ("MHT-CET 2023 · 9 May (M)", r"A charged capacitor stores energy $U$ and is disconnected from the battery. A dielectric slab of constant $K$ is then inserted to fill the gap. The new energy is",
  r"$\dfrac UK$", [r"$KU$", r"$U$", r"$K^2U$"],
  [r"Battery disconnected → $Q$ constant, $C\to KC$", r"$U=\dfrac{Q^2}{2C}\to\dfrac{Q^2}{2KC}=\dfrac UK$"]),
 ("MHT-CET 2024 · 2 May (E)", r"The work done in charging a capacitor from $5\ \text{V}$ to $10\ \text{V}$ is $W$. The work needed to charge it further from $10\ \text{V}$ to $15\ \text{V}$ is",
  r"$\dfrac{5W}{3}$", [r"$W$", r"$2W$", r"$\dfrac{3W}{5}$"],
  [r"$W=\tfrac12C(10^2-5^2)=\tfrac12C(75)$", r"$W'=\tfrac12C(15^2-10^2)=\tfrac12C(125)=\dfrac{125}{75}W=\dfrac{5W}{3}$"]),
], tip=r"First ask: is the battery connected (V fixed) or removed (Q fixed)? That one decision solves almost every energy question.")

# ─────────────── write ───────────────
rng = random.Random(20261206)
total = 0
for t in T:
    out = []
    for tag, q, right, wrong, steps in t["qs"]:
        opts = [right] + wrong
        assert len(opts) == 4 and len(set(opts)) == 4, q
        order = list(range(4)); rng.shuffle(order)
        sh = [opts[i] for i in order]
        out.append({"tag": tag, "q": q, "o": sh, "a": sh.index(right), "exp": steps})
    t["qs"] = out; total += len(out)
json.dump({"chapter": "Electrostatics", "math": True, "total": total, "topics": T}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print("Electrostatics:", total, "questions,", len(T), "topics; answer positions", dict(Counter(q["a"] for t in T for q in t["qs"])))
