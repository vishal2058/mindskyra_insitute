#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 12 – Magnetism (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "bar-magnet", "Bar Magnet as a Magnetic Dipole",
r"""<p>Magnetic moment $M=m\times2l$ (A m²), directed from S to N; $m$ is the pole strength and $2l$ the magnetic length.</p>
<ul><li>Field lines are closed loops: outside from N to S, <b>inside from S to N</b>.</li>
<li>Gauss’s law for magnetism: net flux through any closed surface is zero — isolated poles do not exist.</li>
<li>Cutting a magnet <b>perpendicular</b> to its length keeps $m$ but shortens $2l$; cutting <b>along</b> its length halves $m$.</li>
<li>Bending a straight magnet changes the distance between its ends: semicircle $M'=\dfrac{2M}{\pi}$; L-shape (equal arms) $M'=\dfrac{M}{\sqrt2}$.</li></ul>""",
[["Magnetic moment", r"M=m\,(2l)"], ["Bent into semicircle", r"M'=\dfrac{2M}{\pi}"], ["Bent into L (equal arms)", r"M'=\dfrac{M}{\sqrt2}"], ["Perpendicular magnets", r"M_R=\sqrt{M_1^2+M_2^2}"],
 ["Gauss’s law (magnetism)", r"\oint\vec B\cdot d\vec A=0"]],
[
 ("MHT-CET 2020 · 13 Oct (M)", r"Inside a bar magnet, the magnetic field lines go",
  r"from the S pole to the N pole", [r"from the N pole to the S pole", r"nowhere — the field inside is zero", r"perpendicular to the axis"],
  [r"Field lines are closed loops: they leave N outside and return through the magnet from S to N"]),
 ("MHT-CET 2020 · 19 Oct (E)", r"A thin magnetised steel wire of moment $M$ is bent into a semicircle. Its new magnetic moment is",
  r"$\dfrac{2M}{\pi}$", [r"$\dfrac{M}{\pi}$", r"$\dfrac{M}{2}$", r"$M$"],
  [r"Pole strength is unchanged; the ends are now a diameter apart", r"$\pi R=2l\Rightarrow$ new separation $2R=\dfrac{4l}{\pi}$, so $M'=\dfrac{2M}{\pi}$"]),
 ("MHT-CET 2022 · 7 Aug (M)", r"A magnetised wire of moment $M$ is bent at its midpoint into an L-shape (right angle). The new magnetic moment is",
  r"$\dfrac{M}{\sqrt2}$", [r"$\dfrac M2$", r"$\sqrt2M$", r"$M$"],
  [r"The ends are now $\sqrt{l^2+l^2}=\sqrt2\,l$ apart instead of $2l$", r"$M'=\dfrac{\sqrt2}{2}M=\dfrac{M}{\sqrt2}$"]),
 ("MHT-CET 2020 · 12 Oct (E)", r"A bar magnet of moment $M$ is cut into two equal halves perpendicular to its length, and the halves are placed one over the other with like poles together. The resultant moment is",
  r"$M$", [r"$\dfrac M2$", r"$2M$", r"zero"],
  [r"Each half has moment $\dfrac M2$", r"Like poles together: moments add, $\dfrac M2+\dfrac M2=M$"]),
 ("MHT-CET 2010", r"A bar magnet of pole strength $m$ is cut into four equal parts — once along its length and once perpendicular to it. The pole strength of each part is",
  r"$\dfrac m2$", [r"$m$", r"$\dfrac m4$", r"$2m$"],
  [r"Cutting along the length halves the pole area, so $m$ halves", r"Cutting perpendicular to the length does not change $m$"]),
 ("MHT-CET 2020 · 13 Oct (E)", r"Two thin magnets of moments $3\ \text{A m}^2$ and $4\ \text{A m}^2$ are placed at right angles with their centres together. The resultant magnetic moment is",
  r"$5\ \text{A m}^2$", [r"$7\ \text{A m}^2$", r"$1\ \text{A m}^2$", r"$12\ \text{A m}^2$"],
  [r"$M_R=\sqrt{3^2+4^2}=5\ \text{A m}^2$"]),
 ("MHT-CET 2020 · 13 Oct (M)", r"A magnet of moment $0.4\ \text{A m}^2$ in a field of $0.2\ \text{T}$ has a force of $0.8\ \text{N}$ on each pole. Its magnetic length is",
  r"$10\ \text{cm}$", [r"$5\ \text{cm}$", r"$20\ \text{cm}$", r"$2\ \text{cm}$"],
  [r"$m=\dfrac FB=\dfrac{0.8}{0.2}=4\ \text{A m}$", r"$2l=\dfrac Mm=\dfrac{0.4}{4}=0.1\ \text{m}$"]),
 ("Practice (CET pattern)", r"The net magnetic flux through any closed surface is zero. This shows that",
  r"isolated magnetic poles do not exist", [r"magnetic field is always zero", r"magnetic field lines cross each other", r"magnets have only one pole"],
  [r"Every field line entering a closed surface also leaves it — no monopoles"]),
], tip=r"Bending a magnet keeps pole strength but shortens the distance between the poles.")

topic(T, "dipole-field", "Field of a Bar Magnet (Axial & Equatorial)",
r"""<p>For a short bar magnet at distance $r$:</p>
<ul><li>Axial (end-on) point: $B=\dfrac{\mu_0}{4\pi}\dfrac{2M}{r^3}$, along $\vec M$.</li>
<li>Equatorial (broad-side-on) point: $B=\dfrac{\mu_0}{4\pi}\dfrac{M}{r^3}$, opposite to $\vec M$.</li>
<li>So $B_{\text{axial}}:B_{\text{equatorial}}=2:1$ at equal distance, and $B\propto\dfrac{1}{r^3}$.</li></ul>""",
[["Axial field", r"B_a=\dfrac{\mu_0}{4\pi}\dfrac{2M}{r^3}"], ["Equatorial field", r"B_e=\dfrac{\mu_0}{4\pi}\dfrac{M}{r^3}"], ["Ratio", r"B_a:B_e=2:1"]],
[
 ("MHT-CET 2020 · 14 Oct (E)", r"At the same distance from a short bar magnet, the ratio of the fields at an axial point and an equatorial point is",
  r"$2:1$", [r"$1:2$", r"$1:1$", r"$4:1$"],
  [r"$\dfrac{2M/r^3}{M/r^3}=2$"]),
 ("MHT-CET 2020 · 14 Oct (M)", r"A point is moved on a circle around a short magnet from the axial line to the equatorial line. The magnitude of the field",
  r"becomes half", [r"doubles", r"stays the same", r"becomes one-fourth"],
  [r"Same $r$: $B_e=\dfrac12B_a$ (and the direction reverses relative to $\vec M$)"]),
 ("MHT-CET 2019 · 2 May (E)", r"The distance of a point from a short magnetic dipole is halved. The magnetic field there becomes",
  r"8 times", [r"4 times", r"2 times", r"16 times"],
  [r"$B\propto\dfrac{1}{r^3}=2^3=8$"]),
 ("MHT-CET 2007", r"The magnetic field at a point on the perpendicular bisector (equatorial line) of a short magnetic dipole of moment $M$, at distance $r$, is",
  r"$\dfrac{\mu_0}{4\pi}\dfrac{M}{r^3}$, opposite to $\vec M$", [r"$\dfrac{\mu_0}{4\pi}\dfrac{2M}{r^3}$, along $\vec M$", r"$\dfrac{\mu_0}{4\pi}\dfrac{M}{r^2}$, along $\vec M$", r"zero"],
  [r"On the equatorial line the field is half the axial value and points from N to S, i.e. opposite to $\vec M$"]),
 ("Practice (CET pattern)", r"A short magnet of moment $1\ \text{A m}^2$. The field at $10\ \text{cm}$ on its axis is ($\mu_0/4\pi=10^{-7}$)",
  r"$2\times10^{-4}\ \text{T}$", [r"$10^{-4}\ \text{T}$", r"$2\times10^{-5}\ \text{T}$", r"$2\times10^{-6}\ \text{T}$"],
  [r"$B=10^{-7}\times\dfrac{2\times1}{(0.1)^3}=2\times10^{-4}\ \text{T}$"]),
], tip=r"Axial is twice equatorial; both fall as $1/r^3$.")

topic(T, "torque-energy", "Magnet in a Uniform Field: Torque, Energy & Oscillations",
r"""<ul><li>Torque $\tau=MB\sin\theta$; potential energy $U=-MB\cos\theta$.</li>
<li>Work to turn from $\theta_1$ to $\theta_2$: $W=MB(\cos\theta_1-\cos\theta_2)$; from $0^\circ$ to $180^\circ$ it is $2MB$ (maximum).</li>
<li>A freely suspended magnet oscillates with $T=2\pi\sqrt{\dfrac{I}{MB}}$ (vibration magnetometer).</li>
<li>Two magnets together: like poles same side $M_1+M_2$; opposite $M_1-M_2$.</li></ul>""",
[["Torque", r"\tau=MB\sin\theta"], ["Potential energy", r"U=-MB\cos\theta"], ["Work", r"W=MB(\cos\theta_1-\cos\theta_2)"], ["Period", r"T=2\pi\sqrt{\dfrac{I}{MB}}"]],
[
 ("MHT-CET 2026 · 19 May (M)", r"A magnet of moment $2\ \text{A m}^2$ lies along a field of $0.1\ \text{T}$. The work to turn it through $60^\circ$, and the torque needed to hold it there, are",
  r"$0.1\ \text{J}$ and $0.173\ \text{N m}$", [r"$0.2\ \text{J}$ and $0.1\ \text{N m}$", r"$0.173\ \text{J}$ and $0.1\ \text{N m}$", r"$0.1\ \text{J}$ and $0.2\ \text{N m}$"],
  [r"$W=MB(1-\cos60^\circ)=0.2\times0.5=0.1\ \text{J}$", r"$\tau=MB\sin60^\circ=0.2\times0.866\approx0.173\ \text{N m}$"]),
 ("MHT-CET 2025 · 26 Apr (M)", r"A magnet is turned from the field direction through $60^\circ$ and, separately, through $90^\circ$. The ratio of works done is",
  r"$1:2$", [r"$2:1$", r"$1:\sqrt3$", r"$\sqrt3:2$"],
  [r"$\dfrac{1-\cos60^\circ}{1-\cos90^\circ}=\dfrac{0.5}{1}$"]),
 ("MHT-CET 2017", r"The maximum work needed to rotate a magnetic dipole that is aligned with a uniform field $B$ is",
  r"$2MB$", [r"$MB$", r"zero", r"$\dfrac{MB}{2}$"],
  [r"From $0^\circ$ to $180^\circ$: $MB(1-(-1))=2MB$"]),
 ("MHT-CET 2020 · 19 Oct (M)", r"A bar magnet is held at right angles to a uniform field. Through what angle must it be turned (towards the field) so that the couple on it becomes half?",
  r"$60^\circ$", [r"$30^\circ$", r"$45^\circ$", r"$90^\circ$"],
  [r"Couple $\propto\sin\theta$: from $\sin90^\circ=1$ to $\sin\theta=\tfrac12$ gives $\theta=30^\circ$", r"So it is turned through $90^\circ-30^\circ=60^\circ$"]),
 ("MHT-CET 2020 · 20 Oct (M)", r"A magnet at $30^\circ$ to a uniform field experiences torque $\tau$. At $90^\circ$ to the field the torque is",
  r"$2\tau$", [r"$\tau$", r"$\sqrt3\tau$", r"$\dfrac\tau2$"],
  [r"$\dfrac{\sin90^\circ}{\sin30^\circ}=2$"]),
 ("MHT-CET 2024 · 2 May (M)", r"The magnetic induction in which a magnet oscillates is doubled. Its period becomes",
  r"$\dfrac{T}{\sqrt2}$", [r"$\sqrt2T$", r"$\dfrac T2$", r"$2T$"],
  [r"$T\propto\dfrac{1}{\sqrt B}$"]),
 ("MHT-CET 2026 · 20 Apr (M)", r"In a vibration magnetometer the moment of inertia of the magnet is doubled and its magnetic moment is halved. The period becomes",
  r"$2T$", [r"$T$", r"$\dfrac T2$", r"$4T$"],
  [r"$T\propto\sqrt{\dfrac IM}=\sqrt{\dfrac{2}{1/2}}=2$"]),
 ("MHT-CET 2008", r"A magnet oscillates with period $T$. It is cut into three equal parts (perpendicular to its length) and the parts are stacked with like poles together. The new period is",
  r"$\dfrac T3$", [r"$T$", r"$3T$", r"$\dfrac{T}{\sqrt3}$"],
  [r"Each part: $\dfrac M3$ and $\dfrac{I}{27}$ (mass $\tfrac13$, length $\tfrac13$)", r"Stack: $M$ total, $I_{\text{total}}=\dfrac{3I}{27}=\dfrac I9$", r"$T'=T\sqrt{\dfrac19}=\dfrac T3$"]),
 ("MHT-CET 2025 · 20 Apr (E)", r"Two magnets of moments $3M$ and $M$ are tied together and oscillate in a field, first with like poles together, then with unlike poles together. The ratio of periods (like : unlike) is",
  r"$1:\sqrt2$", [r"$\sqrt2:1$", r"$1:2$", r"$2:1$"],
  [r"Same $I$ both times; $T\propto\dfrac{1}{\sqrt{M_{\text{net}}}}$", r"$\dfrac{T_1}{T_2}=\sqrt{\dfrac{3M-M}{3M+M}}=\sqrt{\dfrac12}$"]),
], tip=r"Work uses $(1-\cos\theta)$; torque uses $\sin\theta$. Period $T\propto\sqrt{I/(MB)}$.")

topic(T, "earth", "Earth’s Magnetism",
r"""<p>The Earth behaves like a huge magnet whose S pole lies near the geographic north. At a place:</p>
<ul><li><b>Declination</b>: angle between the magnetic and geographic meridians.</li>
<li><b>Dip (inclination) $\delta$</b>: angle that the total field makes with the horizontal. $0^\circ$ at the magnetic equator, $90^\circ$ at the magnetic poles.</li>
<li>$B_H=B\cos\delta$, $B_V=B\sin\delta$, $\tan\delta=\dfrac{B_V}{B_H}$.</li></ul>""",
[["Components", r"B_H=B\cos\delta,\quad B_V=B\sin\delta"], ["Dip", r"\tan\delta=\dfrac{B_V}{B_H}"], ["Total field", r"B=\sqrt{B_H^2+B_V^2}"]],
[
 ("MHT-CET 2020 · 16 Oct (E)", r"The Earth’s total field has the same magnitude at two places where the angles of dip are $30^\circ$ and $60^\circ$. The ratio of the horizontal components is",
  r"$\sqrt3:1$", [r"$1:\sqrt3$", r"$1:2$", r"$2:1$"],
  [r"$\dfrac{B\cos30^\circ}{B\cos60^\circ}=\dfrac{\sqrt3/2}{1/2}=\sqrt3$"]),
 ("Practice (CET pattern)", r"At a place the horizontal and vertical components of the Earth’s field are equal. The angle of dip is",
  r"$45^\circ$", [r"$0^\circ$", r"$90^\circ$", r"$30^\circ$"],
  [r"$\tan\delta=1\Rightarrow\delta=45^\circ$"]),
 ("Practice (CET pattern)", r"At the magnetic equator the angle of dip is",
  r"$0^\circ$", [r"$90^\circ$", r"$45^\circ$", r"$60^\circ$"],
  [r"The field is horizontal there, so $B_V=0$"]),
 ("Practice (CET pattern)", r"The angle between the magnetic meridian and the geographic meridian at a place is called",
  r"magnetic declination", [r"angle of dip", r"inclination", r"magnetic latitude"],
  [r"Declination tells how far a compass needle points away from true north"]),
 ("Practice (CET pattern)", r"At a place $B_H=0.3\ \text{G}$ and the angle of dip is $60^\circ$. The total field of the Earth there is",
  r"$0.6\ \text{G}$", [r"$0.15\ \text{G}$", r"$0.52\ \text{G}$", r"$0.35\ \text{G}$"],
  [r"$B=\dfrac{B_H}{\cos\delta}=\dfrac{0.3}{0.5}=0.6\ \text{G}$"]),
], tip=r"Dip is 0° at the magnetic equator and 90° at the poles.")

write(T, "hsc-11-physics-ch12-magnetism", "Magnetism")
