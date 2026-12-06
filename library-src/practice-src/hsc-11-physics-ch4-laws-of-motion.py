#!/usr/bin/env python3
"""HSC Class 11 Physics Ch 4 – Laws of Motion (MHT-CET PYQ practice). Run this file to rebuild its JSON."""
from _common import topic, write
T = []

topic(T, "newtons-laws", "Newton’s Laws, Inertia & Frames of Reference",
r"""<ul><li><b>First law (inertia):</b> a body keeps its state of rest or uniform motion unless a net external force acts. A frame where this holds is an <b>inertial frame</b>.</li>
<li><b>Second law:</b> $\vec F=\dfrac{d\vec p}{dt}=m\vec a$.</li><li><b>Third law:</b> forces come in equal and opposite pairs acting on <b>different</b> bodies.</li></ul>
<p>Contact forces: normal reaction, friction, tension, spring force. Non-contact: gravitational, electric, magnetic.</p>""",
[["Second law", r"\vec F=\dfrac{d\vec p}{dt}=m\vec a"], ["Equilibrium", r"\sum\vec F=0\Rightarrow\vec v=\text{constant}"], ["From position", r"a=\dfrac{d^2x}{dt^2},\quad F=ma"]],
[
 ("MHT-CET 2026 · 19 Apr (M)", r"For a person in an inertial frame of reference,",
  r"a body with no net force on it moves with constant velocity", [r"every body accelerates", r"pseudo forces must always be added", r"Newton’s first law fails"],
  [r"An inertial frame is one where Newton’s first law holds"]),
 ("MHT-CET 2019 · 2 May (E)", r"An aircraft flies horizontally with uniform velocity. The net force on it is",
  r"zero", [r"equal to its weight", r"equal to engine thrust", r"directed forward"],
  [r"Uniform velocity means zero acceleration", r"Lift balances weight and thrust balances drag"]),
 ("MHT-CET 2024 · 10 May (E)", r"Which of the following is <b>not</b> a contact force?",
  r"gravitational force", [r"friction", r"normal reaction", r"tension"],
  [r"Gravity acts at a distance without contact"]),
 ("MHT-CET 2020 · 15 Oct (M)", r"A $5\ \text{kg}$ body moves as $x=t^3$ (SI units). The force on it at $t=5\ \text{s}$ is",
  r"$150\ \text{N}$", [r"$30\ \text{N}$", r"$75\ \text{N}$", r"$125\ \text{N}$"],
  [r"$a=\dfrac{d^2x}{dt^2}=6t=30\ \text{m/s}^2$", r"$F=5\times30=150\ \text{N}$"]),
 ("MHT-CET 2020 · 20 Oct (E)", r"Two forces of $3\ \text{N}$ each act on a body of mass $\sqrt3\ \text{kg}$ at $60^\circ$ to each other. Its acceleration is",
  r"$3\ \text{m/s}^2$", [r"$\sqrt3\ \text{m/s}^2$", r"$6\ \text{m/s}^2$", r"$1.5\ \text{m/s}^2$"],
  [r"Resultant $=2\times3\cos30^\circ=3\sqrt3\ \text{N}$", r"$a=\dfrac{3\sqrt3}{\sqrt3}=3\ \text{m/s}^2$"]),
 ("MHT-CET 2008", r"A driver suddenly sees a wide wall straight ahead. To avoid hitting it, it is better to",
  r"apply the brakes and stop straight", [r"turn sharply in a circle", r"accelerate", r"brake and turn at the same time"],
  [r"With friction force $f$: stopping distance $=\dfrac{mv^2}{2f}$, turning radius $=\dfrac{mv^2}{f}$", r"Turning needs twice the distance"]),
 ("Practice (CET pattern)", r"According to Newton’s third law, action and reaction forces",
  r"act on different bodies, so they never cancel", [r"act on the same body and cancel", r"are unequal in magnitude", r"act in the same direction"],
  [r"Equal and opposite, but on two different bodies"]),
], tip=r"Uniform velocity always means zero net force — no matter how big the individual forces are.")

topic(T, "momentum-impulse", "Momentum, Impulse & Conservation",
r"""<p><b>Impulse</b> = force × time = change in momentum. It equals the area under a force–time graph.</p>
<p>A stream of bodies (bullets, balls) hitting or leaving something exerts an average force $F=n\,\Delta p$, where $n$ is the number per second.</p>
<p>With no external force, total momentum is conserved — e.g. gun recoil: $m_bv_b=M_gV_g$.</p>""",
[["Impulse", r"J=F\,\Delta t=\Delta p"], ["Force from a stream", r"F=n\,m\,\Delta v"], ["Recoil", r"MV=mv"], ["Rebound", r"\Delta p=m(v_1+v_2)"]],
[
 ("MHT-CET 2026 · 19 May (M)", r"A $150\ \text{g}$ ball coming at $20\ \text{m/s}$ is hit straight back at $30\ \text{m/s}$. The impulse given by the bat is",
  r"$7.5\ \text{N s}$", [r"$1.5\ \text{N s}$", r"$4.5\ \text{N s}$", r"$3\ \text{N s}$"],
  [r"Velocity reverses: $\Delta p=m(v_1+v_2)=0.15\times50$", r"$=7.5\ \text{N s}$"]),
 ("MHT-CET 2025 · 25 Apr (M)", r"A machine gun fires $35\ \text{g}$ bullets at $420\ \text{m/s}$. The gunner can hold back a force of $147\ \text{N}$. The maximum number of bullets fired per second is",
  r"$10$", [r"$7$", r"$14$", r"$5$"],
  [r"$F=nmv\Rightarrow n=\dfrac{147}{0.035\times420}=10$"]),
 ("MHT-CET 2026 · 13 Apr (E)", r"Each second, 100 balls of $50\ \text{g}$ strike a wall at $10\ \text{m/s}$ and rebound with the same speed. The force on the wall is",
  r"$100\ \text{N}$", [r"$50\ \text{N}$", r"$200\ \text{N}$", r"$5\ \text{N}$"],
  [r"Each ball: $\Delta p=0.05\times20=1\ \text{N s}$", r"$F=100\times1=100\ \text{N}$"]),
 ("MHT-CET 2025 · 19 Apr (E)", r"The area under a force–time graph gives",
  r"impulse (change in momentum)", [r"work done", r"power", r"acceleration"],
  [r"$\int F\,dt=\Delta p$"]),
 ("Practice (CET pattern)", r"A $5\ \text{kg}$ gun fires a $50\ \text{g}$ bullet at $400\ \text{m/s}$. The recoil speed of the gun is",
  r"$4\ \text{m/s}$", [r"$40\ \text{m/s}$", r"$0.4\ \text{m/s}$", r"$2\ \text{m/s}$"],
  [r"$MV=mv\Rightarrow V=\dfrac{0.05\times400}{5}=4\ \text{m/s}$"]),
 ("MHT-CET 2026 · 14 May (M)", r"A bullet of mass $20\ \text{g}$ moving at $500\ \text{m/s}$ stops in a block in $0.01\ \text{s}$. The average force on the bullet is",
  r"$1000\ \text{N}$", [r"$100\ \text{N}$", r"$10000\ \text{N}$", r"$500\ \text{N}$"],
  [r"$F=\dfrac{\Delta p}{\Delta t}=\dfrac{0.02\times500}{0.01}=1000\ \text{N}$"]),
], tip=r"Rebound doubles the momentum change: $\Delta p=2mv$ for equal speeds.")

topic(T, "lift", "Apparent Weight in a Lift",
r"""<p>A weighing scale reads the normal reaction $N$, not the true weight.</p>
<ul><li>Accelerating <b>up</b> (or slowing while going down): $N=m(g+a)$ — you feel heavier.</li><li>Accelerating <b>down</b>: $N=m(g-a)$ — lighter. In free fall ($a=g$) the reading is zero.</li>
<li>Uniform velocity: $N=mg$.</li></ul>""",
[["Going up / down", r"N=m(g\pm a)"], ["Cable tension", r"T=M(g+a)\ \ (\text{accelerating up})"], ["Free fall", r"N=0"]],
[
 ("MHT-CET 2021 · 20 Sep (M)", r"A man’s apparent weight is $620\ \text{N}$ in a lift accelerating up and $340\ \text{N}$ when it accelerates down at the same rate. His true weight is",
  r"$480\ \text{N}$", [r"$960\ \text{N}$", r"$280\ \text{N}$", r"$620\ \text{N}$"],
  [r"$m(g+a)=620$ and $m(g-a)=340$", r"Adding: $2mg=960\Rightarrow mg=480\ \text{N}$"]),
 ("MHT-CET 2024 · 2 May (E)", r"A $200\ \text{kg}$ lift accelerates upward at $2\ \text{m/s}^2$. The tension in the cable is ($g=9.8$)",
  r"$2360\ \text{N}$", [r"$1960\ \text{N}$", r"$1560\ \text{N}$", r"$400\ \text{N}$"],
  [r"$T=m(g+a)=200\times11.8=2360\ \text{N}$"]),
 ("MHT-CET 2023 · 13 May (E)", r"A spring balance in a freely falling lift carries a body of mass $m$. It reads",
  r"zero", [r"$mg$", r"$2mg$", r"$\dfrac{mg}2$"],
  [r"$N=m(g-g)=0$"]),
 ("MHT-CET 2024 · 4 May (E)", r"A man’s apparent weight in a lift moving down is $\dfrac34$ of his weight at rest. The lift’s acceleration is",
  r"$\dfrac g4$ downward", [r"$\dfrac g4$ upward", r"$\dfrac{3g}4$ downward", r"$\dfrac g3$ downward"],
  [r"$m(g-a)=\dfrac34mg\Rightarrow a=\dfrac g4$"]),
 ("MHT-CET 2026 · 20 Apr (M)", r"A lift moves upward with uniform velocity. A man in it weighs $600\ \text{N}$ at rest. The scale reads",
  r"$600\ \text{N}$", [r"more than $600\ \text{N}$", r"less than $600\ \text{N}$", r"zero"],
  [r"Uniform velocity → no acceleration → $N=mg$"]),
], tip=r"Only acceleration matters in lift questions — not the direction of motion.")

topic(T, "connected-bodies", "Connected Bodies & Pulleys",
r"""<p>Treat the whole system together to find the common acceleration $a=\dfrac{F_{\text{net}}}{\text{total mass}}$, then isolate one body to find the force between them.</p>
<p><b>Atwood machine</b> (masses $m_1>m_2$ over a light pulley): $a=\dfrac{(m_1-m_2)g}{m_1+m_2}$, $\ T=\dfrac{2m_1m_2g}{m_1+m_2}$.</p>""",
[["Common acceleration", r"a=\dfrac{F}{m_1+m_2+\cdots}"], ["Atwood machine", r"a=\dfrac{(m_1-m_2)g}{m_1+m_2},\quad T=\dfrac{2m_1m_2g}{m_1+m_2}"],
 ["Contact force on block 2", r"N=m_2a"]],
[
 ("MHT-CET 2024 · 3 May (M)", r"Blocks of $6\ \text{kg}$ and $4\ \text{kg}$ in contact on a smooth floor are pushed by $5\ \text{N}$ applied to the $6\ \text{kg}$ block. The force on the $4\ \text{kg}$ block is",
  r"$2\ \text{N}$", [r"$3\ \text{N}$", r"$5\ \text{N}$", r"$0.5\ \text{N}$"],
  [r"$a=\dfrac{5}{10}=0.5\ \text{m/s}^2$", r"$N=4\times0.5=2\ \text{N}$"]),
 ("MHT-CET 2026 · 20 Apr (E)", r"Blocks of masses $m$, $2m$, $3m$ are tied in a line on a smooth floor and pulled by force $F$ applied to $3m$. The ratio of tensions (between $m$ and $2m$) : (between $2m$ and $3m$) is",
  r"$1:3$", [r"$1:2$", r"$2:3$", r"$3:1$"],
  [r"$a=\dfrac{F}{6m}$", r"$T_1=m a=\dfrac F6$; $\ T_2=3m\,a=\dfrac F2$; ratio $1:3$"]),
 ("MHT-CET 2026 · 18 Apr (E)", r"Two masses on an Atwood machine accelerate at $\dfrac g8$. The ratio of the masses is",
  r"$9:7$", [r"$8:7$", r"$9:8$", r"$4:3$"],
  [r"$\dfrac{m_1-m_2}{m_1+m_2}=\dfrac18\Rightarrow8m_1-8m_2=m_1+m_2$", r"$7m_1=9m_2\Rightarrow m_1:m_2=9:7$"]),
 ("Practice (CET pattern)", r"Masses of $5\ \text{kg}$ and $3\ \text{kg}$ hang over a light frictionless pulley. The tension in the string is",
  r"$\dfrac{15g}{4}$", [r"$\dfrac{g}{4}$", r"$2g$", r"$8g$"],
  [r"$T=\dfrac{2m_1m_2g}{m_1+m_2}=\dfrac{2\times5\times3}{8}g=\dfrac{15g}{4}$"]),
 ("MHT-CET 2024 · 2 May (M)", r"Two identical blocks of mass $M$ hang over a pulley. A small mass $m$ is added to one side. The acceleration is",
  r"$\dfrac{mg}{2M+m}$", [r"$\dfrac{mg}{M}$", r"$\dfrac{mg}{2M}$", r"$\dfrac{(M+m)g}{2M+m}$"],
  [r"Net force $=mg$; total mass $=2M+m$"]),
 ("MHT-CET 2026 · 18 Apr (M)", r"A block of mass $m$ is pulled by a uniform rope of mass $\dfrac m2$ with force $F$ applied at the free end on a smooth floor. The tension at the middle of the rope is",
  r"$\dfrac{5F}{6}$", [r"$\dfrac{F}{2}$", r"$\dfrac{2F}{3}$", r"$F$"],
  [r"$a=\dfrac{F}{3m/2}=\dfrac{2F}{3m}$", r"Middle point pulls the block plus half the rope: $T=\left(m+\dfrac m4\right)a=\dfrac{5m}{4}\cdot\dfrac{2F}{3m}=\dfrac{5F}{6}$"]),
], tip=r"System first (find $a$), then one body (find the internal force).")

topic(T, "friction", "Friction",
r"""<ul><li><b>Static friction</b> adjusts to match the applied force, up to a limit $\mu_sN$. Once sliding, <b>kinetic friction</b> $\mu_kN$ acts (with $\mu_k<\mu_s$).</li>
<li>On a level road, braking distance $\dfrac{v^2}{2\mu g}$ is independent of mass.</li>
<li><b>Angle of repose</b>: a block just starts sliding when $\tan\theta=\mu$.</li></ul>""",
[["Limiting friction", r"f_{\max}=\mu_sN"], ["Deceleration on level ground", r"a=\mu g"], ["Angle of repose", r"\tan\theta=\mu"],
 ["Sliding down an incline", r"a=g(\sin\theta-\mu\cos\theta)"], ["Plumb line in accelerating car", r"\tan\theta=\dfrac ag"]],
[
 ("MHT-CET 2026 · 12 May (E)", r"A block sliding on ice at $10\ \text{m/s}$ stops after $50\ \text{m}$ because of friction. The coefficient of friction is ($g=10$)",
  r"$0.1$", [r"$0.2$", r"$0.05$", r"$0.5$"],
  [r"$a=\dfrac{v^2}{2s}=\dfrac{100}{100}=1\ \text{m/s}^2$", r"$\mu=\dfrac ag=0.1$"]),
 ("MHT-CET 2022 · 7 Aug (M)", r"A loaded truck and an empty truck move at the same speed on the same road and brake with locked wheels. Compared with the empty truck, the loaded truck stops in",
  r"the same distance", [r"a longer distance", r"a shorter distance", r"half the distance"],
  [r"$a=\mu g$ does not depend on mass, so $s=\dfrac{v^2}{2\mu g}$ is the same"]),
 ("MHT-CET 2020 · 12 Oct (E)", r"A $4\ \text{kg}$ block rests on a floor ($\mu_s=0.5$, $\mu_k=0.4$, $g=10$). A horizontal force of $15\ \text{N}$ is applied. The friction force is",
  r"$15\ \text{N}$", [r"$20\ \text{N}$", r"$16\ \text{N}$", r"zero"],
  [r"Limiting friction $=0.5\times40=20\ \text{N}>15\ \text{N}$", r"The block stays at rest; static friction equals the applied $15\ \text{N}$"]),
 ("MHT-CET 2012", r"A body takes $n$ times as long to slide down a rough incline of angle $\theta$ as down a smooth one of the same angle. The coefficient of friction is",
  r"$\tan\theta\left(1-\dfrac1{n^2}\right)$", [r"$\tan\theta\left(1-n^2\right)$", r"$\dfrac{\tan\theta}{n^2}$", r"$\tan\theta\,(n^2-1)$"],
  [r"Same distance: $a\propto\dfrac1{t^2}$, so $g(\sin\theta-\mu\cos\theta)=\dfrac{g\sin\theta}{n^2}$", r"$\mu=\tan\theta\left(1-\dfrac1{n^2}\right)$"]),
 ("MHT-CET 2012", r"A plumb line hangs in a car accelerating at $a$ on a level road. It makes an angle with the vertical of",
  r"$\tan^{-1}\dfrac ag$", [r"$\tan^{-1}\dfrac ga$", r"$\sin^{-1}\dfrac ag$", r"zero"],
  [r"$T\sin\theta=ma$, $T\cos\theta=mg$"]),
 ("MHT-CET 2020 · 16 Oct (E)", r"A block of mass $m$ with momentum $p$ slides on a rough horizontal floor (coefficient $\mu$). It stops after a distance",
  r"$\dfrac{p^2}{2\mu m^2g}$", [r"$\dfrac{p^2}{2\mu mg}$", r"$\dfrac{p}{\mu mg}$", r"$\dfrac{p^2}{\mu m^2g}$"],
  [r"$v=\dfrac pm$, deceleration $\mu g$", r"$s=\dfrac{v^2}{2\mu g}=\dfrac{p^2}{2\mu m^2g}$"]),
 ("MHT-CET 2020 · 15 Oct (E)", r"A block of mass $m$ slides on a rough horizontal surface (coefficient $\mu$). The total force exerted by the surface on it is",
  r"$mg\sqrt{1+\mu^2}$", [r"$mg(1+\mu)$", r"$\mu mg$", r"$mg$"],
  [r"Normal $mg$ and friction $\mu mg$ are perpendicular", r"Resultant $=\sqrt{(mg)^2+(\mu mg)^2}$"]),
 ("MHT-CET 2012", r"A rope can bear only $\dfrac23$ of a fireman’s weight. To slide down it safely, his minimum downward acceleration must be",
  r"$\dfrac g3$", [r"$\dfrac{2g}3$", r"$\dfrac g2$", r"zero"],
  [r"$m(g-a)\le\dfrac23mg\Rightarrow a\ge\dfrac g3$"]),
], tip=r"Before using $\mu_kN$, check whether the body actually moves: friction never exceeds the applied force at rest.")

write(T, "hsc-11-physics-ch4-laws-of-motion", "Laws of Motion")
