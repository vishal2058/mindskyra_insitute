#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 10 – Electrostatics (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "charge-coulomb", "Electric Charge & Coulomb’s Law",
r"""<p>Charge is <b>quantised</b> ($q=ne$, $e=1.6\times10^{-19}\ \text{C}$), <b>conserved</b> and additive.</p>
<p>Coulomb’s law: $F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r^2}$ with $\dfrac1{4\pi\varepsilon_0}=9\times10^9\ \text{N m}^2/\text{C}^2$. In a medium of dielectric constant $K$ the force becomes $\dfrac FK$.</p>
<ul><li>Same force in a medium needs a smaller distance: $r_{\text{medium}}=\dfrac{r_{\text{air}}}{\sqrt K}$.</li>
<li>Identical conducting spheres that touch share their total charge equally.</li></ul>""",
[["Quantisation", r"q=ne"], ["Coulomb’s law", r"F=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r^2}"], ["In a medium", r"F_m=\dfrac{F}{K}"], ["Equal force", r"r_{\text{air}}=r_m\sqrt K"]],
[
 ("Practice (CET pattern)", r"Which of these cannot be the charge on a body?",
  r"$2.4\times10^{-19}\ \text{C}$", [r"$3.2\times10^{-19}\ \text{C}$", r"$4.8\times10^{-19}\ \text{C}$", r"$1.6\times10^{-18}\ \text{C}$"],
  [r"Charge must be a whole multiple of $1.6\times10^{-19}\ \text{C}$", r"$\dfrac{2.4}{1.6}=1.5$ — not a whole number"]),
 ("Practice (CET pattern)", r"A body gains $10^{12}$ extra electrons. Its charge is",
  r"$-1.6\times10^{-7}\ \text{C}$", [r"$+1.6\times10^{-7}\ \text{C}$", r"$-1.6\times10^{-31}\ \text{C}$", r"$-6.25\times10^{-7}\ \text{C}$"],
  [r"$q=ne=10^{12}\times1.6\times10^{-19}=1.6\times10^{-7}\ \text{C}$, negative for electrons"]),
 ("MHT-CET 2026 · 18 Apr (E)", r"Two equal charges exert force $F$ at distance $d$ in air. In a medium of dielectric constant $K$, the distance $D$ for the same force is",
  r"$\dfrac{d}{\sqrt K}$", [r"$d\sqrt K$", r"$\dfrac dK$", r"$dK$"],
  [r"$\dfrac{q^2}{d^2}=\dfrac{q^2}{KD^2}\Rightarrow D=\dfrac{d}{\sqrt K}$"]),
 ("MHT-CET 2026 · 13 Apr (E)", r"Two charges are $d$ apart in a medium of dielectric constant $K$. The distance in air that gives the same force is",
  r"$d\sqrt K$", [r"$\dfrac d{\sqrt K}$", r"$dK$", r"$\dfrac dK$"],
  [r"$\dfrac{q_1q_2}{Kd^2}=\dfrac{q_1q_2}{r^2}\Rightarrow r=d\sqrt K$"]),
 ("MHT-CET 2025 · 27 Apr (E)", r"Charges of $2\ \text{C}$ and $6\ \text{C}$ repel each other with $18\ \text{N}$. If $-4\ \text{C}$ is added to each, the new force is",
  r"$6\ \text{N}$, attractive", [r"$6\ \text{N}$, repulsive", r"$18\ \text{N}$, attractive", r"$12\ \text{N}$, attractive"],
  [r"New charges: $-2\ \text{C}$ and $+2\ \text{C}$ — opposite, so they attract", r"$F\propto|q_1q_2|$: $18\times\dfrac{4}{12}=6\ \text{N}$"]),
 ("MHT-CET 2026 · 20 Apr (M)", r"One of two point charges is doubled and the distance between them is halved. The force becomes $n$ times. Then $n$ is",
  r"$8$", [r"$4$", r"$2$", r"$16$"],
  [r"$F\propto\dfrac{q_1q_2}{r^2}$: $\dfrac{2}{(1/2)^2}=8$"]),
 ("MHT-CET 2024 · 15 May (E)", r"One charge is increased by $50\%$ and the other decreased by $50\%$, at the same separation. The force",
  r"decreases by $25\%$", [r"increases by $25\%$", r"stays the same", r"decreases by $50\%$"],
  [r"$1.5\times0.5=0.75$, so the force is $75\%$ of the original"]),
 ("MHT-CET 2026 · 15 May (M)", r"Identical spheres A and B, each with charge $q$, repel with force $F$ when $r$ apart. An identical uncharged sphere C touches A and is then placed midway between A and B. The net force on C is",
  r"$F$", [r"$2F$", r"$\dfrac F2$", r"zero"],
  [r"After contact: A and C each have $\dfrac q2$", r"From A: $k\dfrac{(q/2)(q/2)}{(r/2)^2}=F$; from B: $k\dfrac{(q/2)q}{(r/2)^2}=2F$, in opposite directions", r"Net $=2F-F=F$"]),
], tip=r"Force in a medium is $F/K$; touching identical spheres share the total charge equally.")

topic(T, "equilibrium", "Superposition & Equilibrium of Charges",
r"""<p>The net force on a charge is the vector sum of the forces from all others.</p>
<ul><li><b>Two like charges</b> $q_1,q_2$ ($d$ apart): a third charge is in equilibrium <b>between</b> them, at $x=\dfrac{d\sqrt{q_1}}{\sqrt{q_1}+\sqrt{q_2}}$ from $q_1$.</li>
<li><b>Two unlike charges:</b> the zero-field point lies <b>outside</b>, beyond the smaller charge.</li>
<li>Charge $Q$ at the midpoint of two charges $q$ keeps the whole system in equilibrium if $Q=-\dfrac q4$.</li></ul>""",
[["Like charges – null point", r"\dfrac{q_1}{x^2}=\dfrac{q_2}{(d-x)^2}"], ["Unlike charges – null point", r"\dfrac{q_1}{x^2}=\dfrac{q_2}{(x-d)^2}"], ["System equilibrium", r"Q=-\dfrac q4"]],
[
 ("MHT-CET 2026 · 14 May (E)", r"Charges $8q$ and $2q$ are placed $9\ \text{cm}$ apart on the x-axis. A proton is in equilibrium at a distance from $8q$ of",
  r"$6\ \text{cm}$", [r"$3\ \text{cm}$", r"$4.5\ \text{cm}$", r"$7.2\ \text{cm}$"],
  [r"$\dfrac{8}{x^2}=\dfrac{2}{(9-x)^2}\Rightarrow\dfrac{2}{x}=\dfrac{1}{9-x}$", r"$18-2x=x\Rightarrow x=6\ \text{cm}$"]),
 ("MHT-CET 2026 · 17 Apr (E)", r"Charges $+e$ and $+4e$ are $d$ apart. A charge $+q$ is in equilibrium between them at a distance from $+e$ of",
  r"$\dfrac d3$", [r"$\dfrac d2$", r"$\dfrac{2d}3$", r"$\dfrac d4$"],
  [r"$x=\dfrac{d\sqrt1}{\sqrt1+\sqrt4}=\dfrac d3$"]),
 ("MHT-CET 2025 · 19 Apr (M)", r"Charge $16q$ is at $x=0$ and $-q$ at $x=3\ \text{cm}$. A proton is in equilibrium at",
  r"$x=4\ \text{cm}$", [r"$x=2.4\ \text{cm}$", r"$x=1\ \text{cm}$", r"$x=6\ \text{cm}$"],
  [r"Unlike charges ⇒ point lies beyond the smaller charge", r"$\dfrac{16}{x^2}=\dfrac1{(x-3)^2}\Rightarrow4(x-3)=x\Rightarrow x=4\ \text{cm}$"]),
 ("MHT-CET 2024 · 16 May (M)", r"Charge $8q$ is at the origin and $-2q$ at $x=x_0$. The net electric field on the x-axis is zero at",
  r"$x=2x_0$", [r"$x=\dfrac{2x_0}3$", r"$x=-x_0$", r"$x=\dfrac{x_0}2$"],
  [r"$\dfrac{8}{x^2}=\dfrac{2}{(x-x_0)^2}\Rightarrow2(x-x_0)=x\Rightarrow x=2x_0$"]),
 ("MHT-CET 2026 · 12 May (M)", r"A charge $Q$ is placed at the midpoint between two equal charges $q$. The whole system is in equilibrium if $Q$ is",
  r"$-\dfrac q4$", [r"$+\dfrac q4$", r"$-\dfrac q2$", r"$-q$"],
  [r"For an end charge: $\dfrac{kq^2}{d^2}+\dfrac{kqQ}{(d/2)^2}=0$", r"$q+4Q=0\Rightarrow Q=-\dfrac q4$"]),
 ("MHT-CET 2024 · 10 May (M)", r"Charges $+9q$ and $-4q$ are $10\ \text{cm}$ apart. The point where the electric field is zero lies",
  r"$20\ \text{cm}$ beyond $-4q$", [r"$6\ \text{cm}$ from $+9q$, between them", r"$20\ \text{cm}$ beyond $+9q$", r"$4\ \text{cm}$ from $-4q$, between them"],
  [r"Outside, beyond the smaller charge: $\dfrac{9}{(10+y)^2}=\dfrac4{y^2}$", r"$3y=2(10+y)\Rightarrow y=20\ \text{cm}$"]),
], tip=r"Like charges → null point between them, nearer the smaller charge. Unlike charges → outside, beyond the smaller charge.")

topic(T, "field", "Electric Field & Field Lines",
r"""<p>Field $\vec E=\dfrac{\vec F}{q_0}$; for a point charge $E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{r^2}$ (N/C or V/m).</p>
<p><b>Field lines</b> start on positive and end on negative charges, never cross, are perpendicular to a conductor’s surface and <b>never form closed loops</b>. They are crowded where the field is strong.</p>""",
[["Field", r"\vec E=\dfrac{\vec F}{q_0}"], ["Point charge", r"E=\dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{r^2}"], ["Force on a charge", r"F=qE"]],
[
 ("Practice (CET pattern)", r"The electric field at $3\ \text{cm}$ from a point charge of $1\ \mu\text{C}$ in air is",
  r"$10^7\ \text{N/C}$", [r"$3\times10^5\ \text{N/C}$", r"$10^5\ \text{N/C}$", r"$3\times10^7\ \text{N/C}$"],
  [r"$E=\dfrac{9\times10^9\times10^{-6}}{(0.03)^2}=\dfrac{9\times10^3}{9\times10^{-4}}=10^7\ \text{N/C}$"]),
 ("MHT-CET 2025 · 26 Apr (M)", r"Which of these is <b>not</b> a property of electric lines of force?",
  r"They form closed loops", [r"They never cross each other", r"They start on positive and end on negative charges", r"They are normal to the surface of a conductor"],
  [r"Electrostatic field lines begin and end on charges, so they cannot be closed loops"]),
 ("MHT-CET 2026 · 15 Apr (M)", r"A point charge $q$ is placed in a medium of dielectric constant $K$. The number of electric lines of force (flux) coming out of it is",
  r"$\dfrac{q}{K\varepsilon_0}$", [r"$\dfrac{q}{\varepsilon_0}$", r"$\dfrac{Kq}{\varepsilon_0}$", r"$q\varepsilon_0$"],
  [r"In a medium, $\varepsilon=K\varepsilon_0$, so flux $=\dfrac{q}{K\varepsilon_0}$"]),
 ("Practice (CET pattern)", r"An electron in a uniform field of $10^4\ \text{N/C}$ experiences a force of",
  r"$1.6\times10^{-15}\ \text{N}$", [r"$1.6\times10^{-23}\ \text{N}$", r"$6.25\times10^{22}\ \text{N}$", r"$1.6\times10^{-19}\ \text{N}$"],
  [r"$F=eE=1.6\times10^{-19}\times10^4=1.6\times10^{-15}\ \text{N}$"]),
], tip=r"Field lines never cross and never close on themselves in electrostatics.")

topic(T, "dipole", "Electric Dipole in a Uniform Field",
r"""<p>Dipole moment $p=q\times2l$, directed from $-q$ to $+q$. In a uniform field:</p>
<ul><li>Net force $=0$, torque $\tau=pE\sin\theta$ (maximum $pE$ at $90^\circ$).</li>
<li>Potential energy $U=-pE\cos\theta$: minimum $-pE$ (aligned), maximum $+pE$ (anti-aligned).</li>
<li>Work to turn from $\theta_1$ to $\theta_2$: $W=pE(\cos\theta_1-\cos\theta_2)$. From $0^\circ$ to $180^\circ$: $2pE$.</li>
<li>Polar molecules (e.g. $\text{H}_2\text{O}$, $\text{HCl}$) have a permanent dipole moment.</li></ul>""",
[["Dipole moment", r"p=q\,(2l)"], ["Torque", r"\tau=pE\sin\theta"], ["Potential energy", r"U=-pE\cos\theta"], ["Work", r"W=pE(\cos\theta_1-\cos\theta_2)"]],
[
 ("MHT-CET 2026 · 17 Apr (M)", r"A dipole of length $3\ \text{cm}$ at $30^\circ$ to a field of $2\times10^5\ \text{N/C}$ experiences a torque of $6\times10^{-3}\ \text{N m}$. The magnitude of each charge is",
  r"$2\ \mu\text{C}$", [r"$1\ \mu\text{C}$", r"$4\ \mu\text{C}$", r"$6\ \mu\text{C}$"],
  [r"$p=\dfrac{\tau}{E\sin30^\circ}=\dfrac{6\times10^{-3}}{10^5}=6\times10^{-8}\ \text{C m}$", r"$q=\dfrac pl=\dfrac{6\times10^{-8}}{0.03}=2\times10^{-6}\ \text{C}$"]),
 ("MHT-CET 2025 · 21 Apr (M)", r"A dipole has charges of $2\ \mu\text{C}$. In a field of $2\times10^5\ \text{N/C}$ its maximum torque is $8\times10^{-3}\ \text{N m}$. The length of the dipole is",
  r"$2\ \text{cm}$", [r"$4\ \text{cm}$", r"$1\ \text{cm}$", r"$8\ \text{cm}$"],
  [r"$p=\dfrac{\tau_{\max}}{E}=4\times10^{-8}\ \text{C m}$", r"$l=\dfrac pq=\dfrac{4\times10^{-8}}{2\times10^{-6}}=0.02\ \text{m}$"]),
 ("MHT-CET 2026 · 18 Apr (M)", r"A dipole parallel to a uniform field is turned through $60^\circ$ with work $W$. The work to turn it from the parallel position through $90^\circ$ is",
  r"$2W$", [r"$W$", r"$\dfrac W2$", r"$\sqrt3W$"],
  [r"$W=pE(1-\cos60^\circ)=\dfrac{pE}{2}$", r"For $90^\circ$: $pE(1-0)=pE=2W$"]),
 ("MHT-CET 2025 · 19 Apr (M)", r"A dipole aligned with a uniform field $E$ is rotated through $180^\circ$. The energy needed is",
  r"$2pE$", [r"$pE$", r"zero", r"$\dfrac{pE}{2}$"],
  [r"$W=pE(\cos0^\circ-\cos180^\circ)=2pE$"]),
 ("Practice (CET pattern)", r"An electric dipole placed in a uniform electric field experiences",
  r"a torque but no net force", [r"a net force but no torque", r"both a net force and a torque", r"neither a force nor a torque"],
  [r"Forces $+qE$ and $-qE$ cancel but act along different lines, forming a couple"]),
 ("MHT-CET 2025 · 23 Apr (E)", r"Which of these molecules is polar?",
  r"$\text{H}_2\text{O}$", [r"$\text{CO}_2$", r"$\text{CH}_4$", r"$\text{O}_2$"],
  [r"Water’s bent shape leaves a net dipole moment; the others are symmetric"]),
 ("MHT-CET 2021 · 24 Sep (E)", r"The potential energy of a dipole in a uniform field is minimum when the angle between $\vec p$ and $\vec E$ is",
  r"$0^\circ$", [r"$90^\circ$", r"$180^\circ$", r"$45^\circ$"],
  [r"$U=-pE\cos\theta$ is most negative at $\theta=0^\circ$ — stable equilibrium"]),
], tip=r"Work to rotate a dipole: $pE(\cos\theta_1-\cos\theta_2)$. Remember $U=-pE\cos\theta$.")

topic(T, "flux-gauss", "Electric Flux & Gauss’s Law",
r"""<p>Flux $\phi=\vec E\cdot\vec A=EA\cos\theta$ (N m²/C). <b>Gauss’s law:</b> total flux through any closed surface $=\dfrac{q_{\text{enclosed}}}{\varepsilon_0}$.</p>
<ul><li>The flux does not depend on the size or shape of the closed surface (a balloon being blown up, a bigger Gaussian sphere).</li>
<li>Charge at the centre of a cube: each face gets $\dfrac{q}{6\varepsilon_0}$.</li>
<li>Net flux $=$ flux leaving $-$ flux entering.</li>
<li>Solid sphere (charge density $\rho$): $E_{\text{surface}}=\dfrac{\rho R}{3\varepsilon_0}$; inside a uniformly charged cylinder $E\propto r$.</li></ul>""",
[["Flux", r"\phi=EA\cos\theta"], ["Gauss’s law", r"\oint\vec E\cdot d\vec A=\dfrac{q_{\text{in}}}{\varepsilon_0}"], ["Cube, charge at centre", r"\phi_{\text{face}}=\dfrac{q}{6\varepsilon_0}"],
 ["Charged solid sphere", r"E_{\text{surface}}=\dfrac{\rho R}{3\varepsilon_0}"]],
[
 ("MHT-CET 2024 · 9 May (M)", r"Electric flux entering a closed surface is $4000\ \text{V m}$ and leaving it is $8000\ \text{V m}$. The charge enclosed is about",
  r"$3.54\times10^{-8}\ \text{C}$", [r"$7.08\times10^{-8}\ \text{C}$", r"$1.06\times10^{-7}\ \text{C}$", r"$-3.54\times10^{-8}\ \text{C}$"],
  [r"Net flux $=8000-4000=4000\ \text{V m}$", r"$q=\varepsilon_0\phi=8.85\times10^{-12}\times4000\approx3.54\times10^{-8}\ \text{C}$"]),
 ("MHT-CET 2026 · 13 Apr (M)", r"A charge $Q$ is at the centre of a cube. The flux through two opposite faces together is",
  r"$\dfrac{Q}{3\varepsilon_0}$", [r"$\dfrac{Q}{6\varepsilon_0}$", r"$\dfrac{Q}{\varepsilon_0}$", r"$\dfrac{2Q}{\varepsilon_0}$"],
  [r"Each face: $\dfrac{Q}{6\varepsilon_0}$; two faces: $\dfrac{Q}{3\varepsilon_0}$"]),
 ("MHT-CET 2026 · 11 Apr (E)", r"The radius of a Gaussian sphere around a point charge is increased. The electric flux through it",
  r"remains the same", [r"increases", r"decreases", r"becomes zero"],
  [r"Flux depends only on the enclosed charge: $\dfrac{q}{\varepsilon_0}$"]),
 ("MHT-CET 2024 · 4 May (E)", r"A charge is spread on the surface of a spherical balloon, which is then blown up. The total flux coming out of the balloon",
  r"remains the same", [r"increases", r"decreases", r"first increases, then decreases"],
  [r"The enclosed charge does not change, so the flux $\dfrac q{\varepsilon_0}$ does not change"]),
 ("MHT-CET 2025 · 22 Apr (M)", r"Charges $2\ \mu\text{C}$, $3\ \mu\text{C}$, $4\ \mu\text{C}$ and $-5\ \mu\text{C}$ lie inside a Gaussian sphere of radius $2\ \text{m}$. The net outward flux is about",
  r"$4.5\times10^5\ \text{N m}^2/\text{C}$", [r"$1.6\times10^6\ \text{N m}^2/\text{C}$", r"$9\times10^4\ \text{N m}^2/\text{C}$", r"$1.1\times10^5\ \text{N m}^2/\text{C}$"],
  [r"$q_{\text{in}}=2+3+4-5=4\ \mu\text{C}$", r"$\phi=\dfrac{4\times10^{-6}}{8.85\times10^{-12}}\approx4.5\times10^5$ — the radius does not matter"]),
 ("MHT-CET 2025 · 20 Apr (E)", r"A closed hollow cylinder encloses charge $Q$. The flux through its curved surface is $\phi$. The flux through <b>each</b> plane end is",
  r"$\dfrac12\left(\dfrac{Q}{\varepsilon_0}-\phi\right)$", [r"$\dfrac{Q}{\varepsilon_0}-\phi$", r"$\dfrac{Q}{2\varepsilon_0}$", r"$\phi-\dfrac{Q}{\varepsilon_0}$"],
  [r"Total $=\dfrac{Q}{\varepsilon_0}=\phi+2\phi_{\text{end}}$ (the two ends are symmetric)"]),
 ("MHT-CET 2026 · 16 Apr (M)", r"The field is $\vec E=(a\sqrt x+b)\,\hat i$. The flux through a square of side $l$ placed parallel to the Y–Z plane at position $x$ is",
  r"$(a\sqrt x+b)\,l^2$", [r"$a\sqrt x\,l^2$", r"$b\,l^2$", r"zero"],
  [r"The square’s normal is along $\hat i$, the same as $\vec E$", r"$\phi=EA=(a\sqrt x+b)l^2$"]),
 ("MHT-CET 2025 · 21 Apr (E)", r"A solid sphere of radius $R$ has uniform volume charge density $\rho$. The field at its surface is",
  r"$\dfrac{\rho R}{3\varepsilon_0}$", [r"$\dfrac{\rho R}{\varepsilon_0}$", r"$\dfrac{\rho R^2}{3\varepsilon_0}$", r"$\dfrac{\rho}{3\varepsilon_0R}$"],
  [r"$q=\dfrac43\pi R^3\rho$; $E\cdot4\pi R^2=\dfrac{q}{\varepsilon_0}$", r"$E=\dfrac{\rho R}{3\varepsilon_0}$"]),
 ("MHT-CET 2024 · 15 May (M)", r"Inside a long uniformly charged solid cylinder, the electric field at distance $r$ from the axis is proportional to",
  r"$r$", [r"$\dfrac1r$", r"$r^2$", r"$\dfrac{1}{r^2}$"],
  [r"Gaussian cylinder: $E\cdot2\pi rL=\dfrac{\rho\pi r^2L}{\varepsilon_0}\Rightarrow E=\dfrac{\rho r}{2\varepsilon_0}$"]),
], tip=r"Gauss’s law cares only about the charge inside — not the size or shape of the surface.")

write(T, "hsc-11-physics-ch10-electrostatics", "Electrostatics")
