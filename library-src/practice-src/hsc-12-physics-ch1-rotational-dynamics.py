#!/usr/bin/env python3
"""Authoring source for HSC Class 12 Physics Ch 1 – Rotational Dynamics (MHT-CET PYQ practice).
Each question: (source_tag, question, correct_option, [wrong options], explanation).
Options are shuffled with a fixed seed so the correct answer is not always 'A'.
Writes library-src/practice/hsc-12-physics-ch1-rotational-dynamics.json
"""
import json, os, random, sys

T = []  # topics

def topic(id_, title, notes, formulas, qs, tip=None):
    T.append({"id": id_, "title": title, "notes": notes, "formulas": formulas, "tip": tip, "qs": qs})

# ───────────────────────── 1. Circular motion basics ─────────────────────────
topic("circular-motion", "Circular Motion – Basics",
"""<p>When a body moves along a circle, its direction keeps changing, so it is <b>accelerating</b> even if its speed is constant. We describe it with angles instead of distances.</p>
<ul><li><b>Angular displacement θ</b> – angle turned (radian). One revolution = 2π rad.</li>
<li><b>Angular velocity ω</b> = dθ/dt (rad/s). For n revolutions per second, ω = 2πn.</li>
<li><b>Uniform circular motion (UCM)</b> – speed constant, but velocity and acceleration keep changing direction. Acceleration points to the centre (centripetal).</li>
<li><b>Non-uniform circular motion</b> – speed changes, so there is also a <b>tangential acceleration</b>. The net acceleration is the vector sum of the two.</li></ul>""",
[["Angular velocity", "ω = dθ/dt = 2πn = 2π/T"], ["Linear & angular speed", "v = ωr  (vector: v⃗ = ω⃗ × r⃗)"],
 ["Centripetal acceleration", "a<sub>c</sub> = v²/r = ω²r = 4π²n²r"], ["Tangential acceleration", "a<sub>t</sub> = αr"],
 ["Net acceleration", "a = √(a<sub>c</sub>² + a<sub>t</sub>²)"], ["Kinematics (constant α)", "ω = ω₀ + αt,  θ = ω₀t + ½αt²,  ω² = ω₀² + 2αθ"],
 ["Angle in n-th second", "θ<sub>n</sub> = ω₀ + α(2n − 1)/2"]],
[
 ("MHT-CET 2022 · 6 Aug (E)", "The angular velocity of the minute hand of a clock, in degree per second, is",
  "0.1 °/s", ["0.5 °/s", "6 °/s", "1 °/s"],
  "Minute hand turns 360° in 60 min = 3600 s. ω = 360/3600 = 0.1 °/s."),
 ("MHT-CET 2022 · 5 Aug (M)", "The relative angular speed of the hour hand and the second hand of a clock is (in rad/s)",
  "719π/21600", ["721π/21600", "π/30", "719π/43200"],
  "ω(second) = 2π/60, ω(hour) = 2π/43200. Difference = 2π(1/60 − 1/43200) = 2π × 719/43200 = 719π/21600 rad/s."),
 ("MHT-CET 2024 · 2 May (M)", "A particle moves in a circle of diameter 1 m with a frequency of 4 Hz. Its acceleration is",
  "32π² m/s²", ["16π² m/s²", "64π² m/s²", "8π² m/s²"],
  "r = 0.5 m, ω = 2πn = 8π rad/s. a = ω²r = 64π² × 0.5 = 32π² m/s²."),
 ("MHT-CET 2023 · 14 May (M)", "A particle moves with uniform speed v in a circle of radius r. Its average acceleration while it covers half the circle is",
  "2v²/(πr)", ["v²/r", "zero", "πv²/(2r)"],
  "After half a circle the velocity reverses, so |Δv| = 2v. Time = πr/v. Average acceleration = 2v ÷ (πr/v) = 2v²/(πr)."),
 ("MHT-CET 2021 · 20 Sep (E)", "A particle starts from rest on a circle with constant angular acceleration α. Its centripetal and tangential accelerations become equal after time",
  "1/√α", ["√α", "1/α", "α"],
  "ω = αt. Equal accelerations: ω²r = αr ⇒ α²t² = α ⇒ t = 1/√α."),
 ("MHT-CET 2024 · 9 May (E)", "A disc starts from rest with uniform angular acceleration. The ratio of the angles turned in the 2nd and 3rd second is",
  "3 : 5", ["2 : 3", "4 : 9", "1 : 3"],
  "From rest, θ in n-th second ∝ (2n − 1). For n = 2 and 3: 3 : 5."),
 ("MHT-CET 2025 · 19 Apr (M)", "When a ceiling fan is switched off, its angular velocity falls to one-third while it makes 24 rotations. How many more rotations will it make before coming to rest?",
  "3", ["6", "9", "12"],
  "ω² = ω₀² − 2αθ. First part: ω₀²(1 − 1/9) = 2α(24) ⇒ ω₀² = 54α. Remaining: (ω₀/3)² = 2αθ′ ⇒ 6α = 2αθ′ ⇒ θ′ = 3 rotations."),
 ("MHT-CET 2021 · 24 Sep (E)", "A particle moves in a circle with constant speed and has centripetal acceleration a. If its speed is doubled (same radius), the centripetal acceleration becomes",
  "4a", ["2a", "a/2", "a"],
  "a = v²/r, so doubling v makes it 4 times."),
], tip="Clock-hand and ‘nth second’ questions appear almost every year — learn ω of each hand: second 2π/60, minute 2π/3600, hour 2π/43200 rad/s.")

# ───────────────────────── 2. Banking of roads ─────────────────────────
topic("banking", "Friction on Level Road & Banking of Roads",
"""<p>A car turning on a <b>level road</b> gets its centripetal force only from friction, so there is a maximum safe speed. On a <b>banked road</b> the outer edge is raised by angle θ; the horizontal component of the normal reaction supplies the centripetal force, so the car can turn even without friction at the <b>optimum speed</b>.</p>
<p>With friction μ on a banked road there is a <b>maximum</b> and a <b>minimum</b> safe speed. A motorcyclist on a vertical wall (“well of death”) needs friction to balance weight, so he needs a minimum speed.</p>""",
[["Level road (max speed)", "v<sub>max</sub> = √(μrg)"], ["Banked road, optimum speed", "tan θ = v²/(rg)  ⇒  v = √(rg tan θ)"],
 ["Banked road with friction (max)", "v<sub>max</sub> = √[rg (μ + tan θ)/(1 − μ tan θ)]"],
 ["Banked road with friction (min)", "v<sub>min</sub> = √[rg (tan θ − μ)/(1 + μ tan θ)]"],
 ["Elevation of outer edge / rail", "h = l sin θ ≈ l tan θ = l v²/(rg)"], ["Well of death (vertical wall)", "v<sub>min</sub> = √(rg/μ)"]],
[
 ("MHT-CET 2022 · 7 Aug (E)", "A road is 10 m wide and its radius of curvature is 50 m. The outer edge is 1.5 m above the inner edge. The road is most suited for a speed of about (g = 9.8 m/s²)",
  "8.6 m/s", ["12.1 m/s", "18.5 m/s", "5.4 m/s"],
  "tan θ ≈ sin θ = 1.5/10 = 0.15. v = √(rg tan θ) = √(50 × 9.8 × 0.15) = √73.5 ≈ 8.6 m/s."),
 ("MHT-CET 2022 · 5 Aug (M)", "A van moves at 108 km/h on a level road. The coefficient of friction is 0.5. The minimum radius of the curve it can take safely is (g = 10 m/s²)",
  "180 m", ["90 m", "360 m", "45 m"],
  "v = 108 km/h = 30 m/s. v² = μrg ⇒ r = v²/(μg) = 900/(0.5 × 10) = 180 m."),
 ("MHT-CET 2023 · 14 May (M)", "The maximum safe speed on a wet level road is half of that on the same road when dry. The ratio of coefficients of friction μ(dry) : μ(wet) is",
  "4 : 1", ["2 : 1", "1 : 4", "√2 : 1"],
  "v<sub>max</sub> = √(μrg) ⇒ μ ∝ v². Speed ratio 2 : 1 ⇒ μ ratio 4 : 1."),
 ("MHT-CET 2022 · 8 Aug (M)", "A curve of radius 20 m is banked for a speed of 36 km/h. Keeping the same banking angle, by how much must the radius be increased so that it is safe for 54 km/h?",
  "25 m", ["45 m", "10 m", "30 m"],
  "tan θ = v²/(rg) is fixed, so r ∝ v². (54/36)² = 2.25 ⇒ new r = 45 m. Increase = 45 − 20 = 25 m."),
 ("MHT-CET 2020 · 19 Oct (M)", "A motorcyclist rides on the inside vertical wall of a cylindrical chamber of radius r. If μ is the coefficient of friction, the minimum speed to avoid slipping down is",
  "√(rg/μ)", ["√(μrg)", "√(rg)/μ", "rg/μ"],
  "Normal force N = mv²/r gives friction μN that must balance mg: μmv²/r = mg ⇒ v = √(rg/μ)."),
 ("MHT-CET 2021 · 21 Sep (E)", "A railway track is banked for speed v on a curve of radius r. If the distance between the rails is l, the outer rail must be raised by",
  "l v²/(rg)", ["v²/(rg)", "rg/(l v²)", "l rg/v²"],
  "For small angles h = l sin θ ≈ l tan θ and tan θ = v²/(rg). So h = l v²/(rg)."),
 ("Practice (CET pattern)", "On a banked road with friction μ and banking angle θ, the maximum safe speed is",
  "√[rg (μ + tan θ)/(1 − μ tan θ)]", ["√[rg (tan θ − μ)/(1 + μ tan θ)]", "√(rg tan θ)", "√(μrg)"],
  "At maximum speed friction acts down the slope and helps the normal force, giving (μ + tan θ)/(1 − μ tan θ). The minus version is the minimum speed."),
], tip="If friction is not mentioned, use tan θ = v²/rg. Speed doubles ⇒ radius must become 4 times for the same banking.")

# ───────────────────────── 3. Conical pendulum ─────────────────────────
topic("conical-pendulum", "Conical Pendulum",
"""<p>A bob tied to a string of length L moves in a <b>horizontal circle</b>, so the string traces the surface of a cone of semi-vertical angle θ.</p>
<ul><li>Vertical: <b>T cos θ = mg</b> (balances weight)</li><li>Horizontal: <b>T sin θ = mv²/r</b> (gives centripetal force)</li>
<li>Dividing: tan θ = v²/(rg). The period does <b>not</b> depend on the mass of the bob.</li></ul>""",
[["Tension components", "T cos θ = mg,  T sin θ = mv²/r"], ["Angle", "tan θ = v²/(rg),  r = L sin θ"],
 ["Centripetal force", "F = mg tan θ"], ["Period", "T = 2π√(L cos θ / g) = 2π√(h/g)"],
 ["Speed", "v = √(rg tan θ)"], ["Particle in smooth cone/funnel", "v² = g h  (h = height of circle above vertex)"]],
[
 ("MHT-CET 2023 · 11 May (E)", "In a conical pendulum the bob of mass m moves in a horizontal circle, and the string makes angle θ with the vertical. The centripetal force on the bob is",
  "mg tan θ", ["mg sin θ", "mg cos θ", "mg / cos θ"],
  "T cos θ = mg and T sin θ = F. Dividing: F = mg tan θ."),
 ("MHT-CET 2020 · 15 Oct (E)", "In a conical pendulum, if T is the tension and θ the angle with the vertical, the component that balances the centrifugal force (in the rotating frame) is",
  "T sin θ", ["T cos θ", "T tan θ", "T"],
  "The vertical part T cos θ balances weight; the horizontal part T sin θ balances the centrifugal force (or provides the centripetal force)."),
 ("Practice (CET pattern)", "The period of a conical pendulum of string length L and semi-vertical angle θ is",
  "2π√(L cos θ / g)", ["2π√(L / g)", "2π√(L sin θ / g)", "2π√(g / L cos θ)"],
  "ω² = g/(L cos θ) from T cos θ = mg and T sin θ = mω²L sin θ. So period = 2π√(L cos θ/g). It is independent of the mass."),
 ("MHT-CET 2025 · 23 Apr (E)", "A particle moves in a horizontal circle on the smooth inner surface of a cone, 10 cm above the vertex. Its speed is (g = 10 m/s²)",
  "1 m/s", ["0.1 m/s", "2 m/s", "√2 m/s"],
  "For motion inside a smooth cone, v² = gh, whatever the cone angle. v = √(10 × 0.1) = 1 m/s."),
 ("MHT-CET 2025 · 22 Apr (M)", "A pendulum hangs from the roof of a vehicle going at 10 m/s round a curve of radius 20 m. The angle the string makes with the vertical is (g = 10 m/s²)",
  "tan⁻¹(0.5)", ["tan⁻¹(2)", "tan⁻¹(5)", "45°"],
  "The bob behaves like a conical pendulum: tan θ = v²/(rg) = 100/(20 × 10) = 0.5."),
], tip="Conical pendulum = banking-of-road formula in disguise: tan θ = v²/rg in both.")

# ───────────────────────── 4. Vertical circular motion ─────────────────────────
topic("vertical-circle", "Vertical Circular Motion",
"""<p>A body whirled in a <b>vertical circle</b> has different speeds at different points because gravity does work on it. Tension is <b>maximum at the bottom</b> and <b>minimum at the top</b>.</p>
<ul><li>To just complete the loop, the tension at the top becomes zero, so mg alone gives the centripetal force.</li>
<li>Use energy conservation between two points: v<sub>bottom</sub>² = v<sub>top</sub>² + 4gr.</li></ul>""",
[["Minimum speed at top", "v<sub>top</sub> = √(gr)"], ["Minimum speed at bottom", "v<sub>bottom</sub> = √(5gr)"],
 ["Minimum speed at horizontal position", "v = √(3gr)"], ["Tension at bottom / top", "T<sub>B</sub> = mv<sub>B</sub>²/r + mg,  T<sub>T</sub> = mv<sub>T</sub>²/r − mg"],
 ["Tension difference", "T<sub>B</sub> − T<sub>T</sub> = 6mg"], ["Pendulum released from angle θ₀", "T<sub>min</sub> = mg cos θ₀,  T<sub>max</sub> = mg(3 − 2 cos θ₀)"],
 ["Convex / concave road (top / bottom)", "N = mg − mv²/R  /  N = mg + mv²/R"]],
[
 ("MHT-CET 2023 · 12 May (E)", "A body tied to a string just completes a vertical circle. The tension in the string at the lowest point is",
  "6mg", ["mg", "3mg", "5mg"],
  "At the bottom v² = 5gr. T = mv²/r + mg = 5mg + mg = 6mg."),
 ("MHT-CET 2022 · 11 Aug (E)", "A bucket of water is whirled in a vertical circle of radius 1.6 m. The minimum speed at the top so that water does not spill is (g = 10 m/s²)",
  "4 m/s", ["2 m/s", "16 m/s", "5.6 m/s"],
  "At the top, weight must provide the centripetal force: v = √(gr) = √(10 × 1.6) = 4 m/s."),
 ("MHT-CET 2025 · 5 May (E)", "A stone of mass m is whirled in a vertical circle of radius 49 cm at 30 rpm. The tension at the lowest point is about (g = 9.8 m/s²)",
  "14.6 m N", ["9.8 m N", "4.8 m N", "19.6 m N"],
  "ω = 2π × 30/60 = π rad/s. ω²r = π² × 0.49 ≈ 4.84 m/s². T = m(g + ω²r) = m(9.8 + 4.84) ≈ 14.6 m N."),
 ("MHT-CET 2021 · 24 Sep (M)", "A body tied to a string just completes a vertical circle of radius r. Its centripetal acceleration when the string is horizontal is",
  "3g", ["2g", "g", "5g"],
  "v² at the horizontal position = v<sub>top</sub>² + 2gr = gr + 2gr = 3gr. So a = v²/r = 3g."),
 ("MHT-CET 2025 · 21 Apr (E)", "In a simple pendulum, the maximum tension in the string is 4 times the minimum tension. The angular amplitude is",
  "60°", ["30°", "45°", "90°"],
  "T<sub>min</sub> = mg cos θ₀ and T<sub>max</sub> = mg(3 − 2 cos θ₀). 3 − 2c = 4c ⇒ cos θ₀ = ½ ⇒ θ₀ = 60°."),
 ("MHT-CET 2025 · 22 Apr (M)", "A vehicle moves with the same speed on a horizontal road, at the bottom of a concave road and at the top of a convex road. The normal reaction is maximum",
  "at the bottom of the concave road", ["on the horizontal road", "at the top of the convex road", "same in all cases"],
  "Concave bottom: N = mg + mv²/R (largest). Horizontal: N = mg. Convex top: N = mg − mv²/R (smallest)."),
 ("Practice (CET pattern)", "For a body that just completes a vertical circle, the ratio of its speed at the lowest point to that at the highest point is",
  "√5 : 1", ["5 : 1", "√3 : 1", "2 : 1"],
  "v<sub>bottom</sub> = √(5gr) and v<sub>top</sub> = √(gr). Ratio = √5 : 1."),
], tip="Remember the numbers 1, 3, 5 for v²/(gr) at top, side and bottom, and 6mg for the tension difference.")

# ───────────────────────── 5. Moment of inertia & radius of gyration ─────────────────────────
topic("moment-of-inertia", "Moment of Inertia & Radius of Gyration",
"""<p><b>Moment of inertia (I)</b> is the rotational version of mass: it tells how hard it is to change a body’s rotation. I = Σ m r². It depends on the <b>mass</b>, how the mass is <b>distributed</b>, and the <b>axis</b> chosen. SI unit: kg m².</p>
<p><b>Radius of gyration (K)</b> is the distance from the axis at which the whole mass could be placed to give the same I: I = MK².</p>""",
[["Definition", "I = Σ m r² = MK²"], ["Ring (centre, ⟂ plane)", "MR²"], ["Disc / solid cylinder (axis)", "½ MR²"],
 ["Ring about diameter", "½ MR²"], ["Disc about diameter", "¼ MR²"], ["Solid sphere (diameter)", "⅖ MR²"], ["Hollow sphere (diameter)", "⅔ MR²"],
 ["Thin rod (centre, ⟂)", "ML²/12"], ["Thin rod (end, ⟂)", "ML²/3"], ["Square plate (centre, ⟂)", "Ma²/6"],
 ["Same wire, loop radius R", "M ∝ R ⇒ I ∝ R³"]],
[
 ("MHT-CET 2024 · 3 May (M)", "The ratio of radius of gyration of a circular disc to that of a circular ring, each of the same mass and radius, about their own axes (⟂ to plane through centre) is",
  "1 : √2", ["√2 : 1", "√2 : √3", "√3 : √2"],
  "Disc: K = R/√2. Ring: K = R. Ratio = 1 : √2."),
 ("MHT-CET 2024 · 15 May (E)", "The radius of gyration of a circular disc of radius R about its diameter is",
  "R/2", ["R√2", "R/√2", "R"],
  "I = MR²/4 = MK² ⇒ K = R/2."),
 ("MHT-CET 2022 · 11 Aug (M)", "A ring, a solid sphere and a disc have the same mass and radius. About their central symmetric axes, the largest moment of inertia is of the",
  "ring", ["disc", "solid sphere", "all are equal"],
  "Ring: MR², disc: ½MR², sphere: ⅖MR². All the ring’s mass is at the rim, so it has the largest I."),
 ("MHT-CET 2020 · 19 Oct (M)", "A thin rod of mass M and length L has moment of inertia I about a perpendicular axis through its centre. It is cut into 4 equal parts. The M.I. of each part about its own central perpendicular axis is",
  "I/64", ["I/16", "I/4", "I/8"],
  "Each part: mass M/4, length L/4. I′ = (M/4)(L/4)²/12 = (1/64)(ML²/12) = I/64."),
 ("MHT-CET 2020 · 12 Oct (E)", "A solid sphere has M.I. I about its diameter. It is melted and recast into 27 identical small spheres. The M.I. of each small sphere about its diameter is",
  "I/243", ["I/27", "I/81", "I/9"],
  "Each has mass M/27. Volume ÷ 27 ⇒ radius ÷ 3. I′ = ⅖(M/27)(R/3)² = I/(27 × 9) = I/243."),
 ("MHT-CET 2009", "A big drop has M.I. I about its diameter. It breaks into 8 identical droplets. The M.I. of each droplet about its diameter is",
  "I/32", ["I/8", "I/16", "I/64"],
  "Mass ÷ 8, radius ÷ 2. I′ = ⅖(M/8)(R/2)² = I/32."),
 ("MHT-CET 2020 · 20 Oct (M)", "Two rings A (radius nR) and B (radius R) are made from the same uniform wire. If the M.I. of A is 64 times that of B about their central perpendicular axes, n is",
  "4", ["8", "2", "16"],
  "Same wire ⇒ mass ∝ radius, so I = MR² ∝ R³. n³ = 64 ⇒ n = 4."),
 ("MHT-CET 2008", "A thin spherical shell and a solid sphere have equal mass and equal M.I. about their diameters. The ratio of their radii (shell : solid) is",
  "√3 : √5", ["√5 : √3", "3 : 5", "5 : 3"],
  "⅔MR₁² = ⅖MR₂² ⇒ R₁²/R₂² = 3/5 ⇒ R₁ : R₂ = √3 : √5."),
 ("MHT-CET 2019 · 2 May (M)", "The radius of a solid sphere is doubled while its mass stays the same. The ratio of new M.I. to old M.I. about a diameter is",
  "4 : 1", ["2 : 1", "8 : 1", "1 : 4"],
  "I = ⅖MR² ∝ R². Doubling R makes I four times."),
 ("MHT-CET 2020 · 20 Oct (M)", "Three point masses, each of mass m, are at the corners of an equilateral triangle of side L. The M.I. of the system about an axis along one side is",
  "3mL²/4", ["mL²/2", "3mL²/2", "mL²"],
  "Only the opposite vertex is off the axis, at distance equal to the height √3L/2. I = m(3L²/4)."),
 ("MHT-CET 2026 · 20 May (M)", "Three point masses m are at the corners of an equilateral triangle of side L. The M.I. about an axis through one vertex, parallel to the opposite side, is",
  "3mL²/2", ["3mL²/4", "mL²", "2mL²"],
  "The two other masses are each at distance √3L/2 from this axis. I = 2 × m × 3L²/4 = 3mL²/2."),
], tip="Melt-and-recast questions: keep mass, find new radius from volume (r³ ∝ V), then apply the formula.")

# ───────────────────────── 6. Theorems ─────────────────────────
topic("theorems", "Theorems of Parallel & Perpendicular Axes",
"""<p><b>Parallel axis theorem:</b> M.I. about any axis = M.I. about a parallel axis through the centre of mass + Mh², where h is the distance between the axes. Works for any body.</p>
<p><b>Perpendicular axis theorem:</b> for a <b>flat (laminar) body only</b>, I<sub>z</sub> = I<sub>x</sub> + I<sub>y</sub>, where x and y lie in the plane and z is perpendicular, all through the same point.</p>""",
[["Parallel axis", "I = I<sub>cm</sub> + Mh²"], ["Perpendicular axis (lamina)", "I<sub>z</sub> = I<sub>x</sub> + I<sub>y</sub>"],
 ["Ring: tangent ⟂ plane / tangent in plane", "2MR²  /  3⁄2 MR²"], ["Disc: tangent ⟂ plane / tangent in plane", "3⁄2 MR²  /  5⁄4 MR²"],
 ["Solid sphere about tangent", "7⁄5 MR²"], ["Rod about axis at distance x from centre", "ML²/12 + Mx²"]],
[
 ("MHT-CET 2018", "The M.I. of a thin uniform rod of length L and mass M about an axis perpendicular to it through a point L/4 from one end is",
  "7ML²/48", ["ML²/12", "ML²/3", "7ML²/12"],
  "Distance from centre = L/2 − L/4 = L/4. I = ML²/12 + M(L/4)² = ML²/12 + ML²/16 = 7ML²/48."),
 ("MHT-CET 2021 · 21 Sep (M)", "The M.I. of a disc about an axis through its centre perpendicular to its plane is I. Its M.I. about a parallel axis through a point on its rim is",
  "3I", ["2I", "3I/2", "5I/2"],
  "I = ½MR² ⇒ MR² = 2I. Parallel axis: I + MR² = I + 2I = 3I."),
 ("MHT-CET 2024 · 4 May (M)", "A disc and a ring have the same mass and radius. The ratio of M.I. of the disc about its diameter to that of the ring about a tangent in its plane is",
  "1 : 6", ["1 : 2", "1 : 4", "1 : 8"],
  "Disc about diameter = ¼MR². Ring about tangent in plane = ½MR² + MR² = 3⁄2 MR². Ratio = (1/4)/(3/2) = 1 : 6."),
 ("MHT-CET 2023 · 10 May (M)", "The ratio of M.I. of a disc about a tangent in its plane to that about the axis through its centre perpendicular to its plane is",
  "5 : 2", ["2 : 5", "3 : 2", "5 : 4"],
  "Tangent in plane: ¼MR² + MR² = 5⁄4 MR². Central ⟂ axis: ½MR². Ratio = 5 : 2."),
 ("MHT-CET 2022 · 6 Aug (M)", "The ratio of M.I. of a ring about its central perpendicular axis to that about a tangent in its plane is",
  "2 : 3", ["3 : 2", "1 : 2", "1 : 3"],
  "Central ⟂ axis: MR². Tangent in plane: ½MR² + MR² = 3⁄2 MR². Ratio = 2 : 3."),
 ("MHT-CET 2026 · 19 Apr (M)", "The ratio of radius of gyration of a solid sphere about its diameter to that about a tangent is",
  "√2 : √7", ["2 : 7", "√7 : √2", "√5 : √7"],
  "Diameter: K² = 2R²/5. Tangent: I = ⅖MR² + MR² = 7⁄5MR² ⇒ K² = 7R²/5. Ratio = √2 : √7."),
 ("MHT-CET 2022 · 8 Aug (M)", "The ratio of radii of gyration of a ring to a disc (same mass and radius) about a tangential axis perpendicular to their planes is",
  "2 : √3", ["√3 : √2", "2 : √5", "√2 : 1"],
  "Ring: 2MR² ⇒ K = √2 R. Disc: 3⁄2 MR² ⇒ K = √(3/2) R. Ratio = √2 : √(3/2) = 2 : √3."),
 ("MHT-CET 2024 · 10 May (M)", "The M.I. of a uniform circular disc is maximum about an axis perpendicular to the disc passing through",
  "a point on its rim", ["its centre", "a point midway between centre and rim", "any point – it is the same"],
  "I = I<sub>cm</sub> + Mh² is largest when h is largest, i.e. at the rim (h = R)."),
 ("MHT-CET 2023 · 11 May (E)", "From a uniform disc of mass M and radius R, a circular hole is cut whose rim passes through the centre (hole radius R/2). The M.I. of the remaining part about the central perpendicular axis is",
  "13MR²/32", ["15MR²/32", "3MR²/32", "11MR²/32"],
  "Hole mass = M/4 (area ¼). Its I about O = ½(M/4)(R/2)² + (M/4)(R/2)² = 3MR²/32. Remaining = ½MR² − 3MR²/32 = 13MR²/32."),
], tip="‘Tangent in its plane’ ⇒ use the diameter value + MR². ‘Tangent perpendicular to plane’ ⇒ use the central-axis value + MR².")

# ───────────────────────── 7. Torque & angular momentum ─────────────────────────
topic("torque-angular-momentum", "Torque, Angular Momentum & τ = Iα",
"""<p><b>Torque (τ)</b> is the turning effect of a force: τ⃗ = r⃗ × F⃗, magnitude rF sin θ. It has the same dimensions as work, [ML²T⁻²], but it is a vector.</p>
<p><b>Angular momentum (L)</b> is the rotational version of momentum: L⃗ = r⃗ × p⃗ = Iω⃗. Torque is the rate of change of angular momentum, just as force is the rate of change of momentum.</p>""",
[["Torque", "τ⃗ = r⃗ × F⃗,  τ = rF sin θ"], ["Newton’s 2nd law (rotation)", "τ = Iα"], ["Angular momentum", "L⃗ = r⃗ × p⃗ = Iω⃗,  L = mvr (particle)"],
 ["Torque & angular momentum", "τ = dL/dt ⇒ ΔL = τ·t"], ["Couple", "τ = F × d (perpendicular distance between forces)"],
 ["Particle in circle", "F<sub>c</sub> = L²/(mr³)"]],
[
 ("MHT-CET 2021 · 20 Sep (E)", "A disc of radius 0.4 m and mass 1 kg rotates about its axis with angular acceleration 10 rad/s². The tangential force applied at the rim is",
  "2 N", ["4 N", "8 N", "1 N"],
  "I = ½MR² = ½ × 1 × 0.16 = 0.08 kg m². τ = Iα = 0.8 N m. F = τ/R = 0.8/0.4 = 2 N."),
 ("MHT-CET 2020 · 16 Oct (M)", "The angular momentum of a body changes from 1 J s to 4 J s in 4 s. The average torque is",
  "0.75 N m", ["1.25 N m", "1 N m", "0.5 N m"],
  "τ = ΔL/Δt = (4 − 1)/4 = 0.75 N m."),
 ("MHT-CET 2020 · 15 Oct (M)", "A torque of 50 N m acts for 8 s on a body initially at rest. The change in its angular momentum is",
  "400 kg m²/s", ["6.25 kg m²/s", "58 kg m²/s", "200 kg m²/s"],
  "ΔL = τ × t = 50 × 8 = 400 kg m²/s."),
 ("MHT-CET 2023 · 11 May (M)", "A disc has mass m and radius R. The tangential force to be applied at its rim so that it reaches angular velocity ω in time t from rest is",
  "mRω/(2t)", ["mRω/t", "2mRω/t", "mR²ω/t"],
  "FR = Iα = (½mR²)(ω/t) ⇒ F = mRω/(2t)."),
 ("MHT-CET 2020 · 13 Oct (E)", "A disc of mass 10 kg and radius 0.1 m rotating at 120 rpm is stopped in 2 s by a tangential force at its rim. The force is",
  "π N", ["2π N", "π/2 N", "4π N"],
  "I = ½ × 10 × 0.01 = 0.05 kg m². ω = 4π rad/s ⇒ α = 2π rad/s². τ = 0.1π N m. F = τ/R = π N."),
 ("MHT-CET 2019 · 3 May (M)", "A couple of moment τ acts on a rod of length l (forces at the two ends, perpendicular to it). The force at each end is",
  "τ/l", ["l/(2τ)", "2τ/l", "2/τ"],
  "Moment of couple = F × l ⇒ F = τ/l."),
 ("MHT-CET 2019 · 2 May (M)", "The dimensions of torque are the same as those of",
  "work (energy)", ["angular momentum", "force", "power"],
  "τ = rF ⇒ [L][MLT⁻²] = [ML²T⁻²], the same as work. (But torque is a vector, work is a scalar.)"),
 ("MHT-CET 2022 · 10 Aug (E)", "A door is 1.2 m wide. A force of 5 N at its free edge produces a certain torque. The force needed at 0.2 m from the hinge for the same torque is",
  "30 N", ["6 N", "25 N", "1 N"],
  "5 × 1.2 = F × 0.2 ⇒ F = 30 N."),
 ("MHT-CET 2023 · 10 May (M)", "A particle of mass m moves in a circle of radius r with angular momentum L. The centripetal force on it is",
  "L²/(mr³)", ["L/(mr²)", "L²/(mr²)", "mL²/r³"],
  "L = mvr ⇒ v = L/(mr). F = mv²/r = m·L²/(m²r²)/r = L²/(mr³)."),
 ("MHT-CET 2023 · 14 May (E)", "A mass m moves with constant velocity parallel to the x-axis. Its angular momentum about the origin",
  "remains constant", ["increases", "decreases", "is zero"],
  "L = mv × (perpendicular distance of the line of motion from origin). Both stay the same, so L is constant."),
 ("MHT-CET 2024 · 3 May (M)", "In rotational dynamics, which relation is correct?",
  "τ⃗ = r⃗ × F⃗", ["τ⃗ = F⃗ × r⃗", "v⃗ = r⃗ × ω⃗", "L⃗ = p⃗ × r⃗"],
  "The correct orders are τ⃗ = r⃗ × F⃗, v⃗ = ω⃗ × r⃗ and L⃗ = r⃗ × p⃗. Reversing the order flips the sign."),
 ("MHT-CET 2024 · 3 May (E)", "Treating the Earth as a uniform sphere of mass M, radius R and rotation period T, its angular momentum about its axis is",
  "4πMR²/(5T)", ["2πMR²/(5T)", "MR²T/(2π)", "MR²T/(4π)"],
  "L = Iω = (⅖MR²)(2π/T) = 4πMR²/(5T)."),
 ("MHT-CET 2022 · 5 Aug (M)", "A mass on a string is whirled in a horizontal circle with angular momentum L. If the string is halved and the angular velocity kept the same, the new angular momentum is",
  "L/4", ["L/2", "2L", "4L"],
  "L = mr²ω. Halving r at the same ω makes L one-fourth."),
 ("MHT-CET 2025 · 19 Apr (M)", "A thin uniform rod of mass m and length L is pivoted at one end and can rotate in a vertical plane. When it makes angle θ with the vertical, its angular acceleration is",
  "3g sin θ/(2L)", ["3g cos θ/(2L)", "2g sin θ/(3L)", "2g cos θ/(3L)"],
  "τ = mg(L/2) sin θ and I = mL²/3. α = τ/I = 3g sin θ/(2L)."),
], tip="Every force-on-rim question is: F·R = Iα with α = ω/t. Convert rpm to rad/s first (×2π/60).")

# ───────────────────────── 8. Conservation of angular momentum ─────────────────────────
topic("conservation", "Conservation of Angular Momentum",
"""<p>If no external torque acts, the total angular momentum stays constant: <b>I₁ω₁ = I₂ω₂</b>. A dancer pulling her arms in decreases I, so she spins faster.</p>
<p>Angular momentum is conserved, but <b>kinetic energy usually is not</b> — when two discs or rings stick together, some energy is lost (like an inelastic collision). When a person pulls arms in, KE increases (they do work).</p>""",
[["Conservation", "I₁ω₁ = I₂ω₂ (no external torque)"], ["KE in terms of L", "E = L²/(2I) ⇒ at constant L, E ∝ 1/I"],
 ["Two bodies joined", "ω = I₁ω₁/(I₁ + I₂)"], ["Energy lost on joining", "ΔE = I₁I₂ω₁²/[2(I₁ + I₂)]"], ["Earth’s day", "T ∝ I ∝ R² (mass constant)"]],
[
 ("MHT-CET 2020 · 14 Oct (E)", "A ring of mass M and radius R rotates about its axis with angular velocity ω. Two particles, each of mass m, are gently attached at the ends of a diameter. The new angular velocity is",
  "Mω/(M + 2m)", ["Mω/(M + m)", "(M + 2m)ω/M", "Mω/(M − 2m)"],
  "MR²ω = (M + 2m)R²ω′ ⇒ ω′ = Mω/(M + 2m)."),
 ("MHT-CET 2026 · 11 Apr (E)", "A ring with M.I. I rotates with angular velocity ω. An identical ring is gently placed on it so that both rotate together about the same axis. The loss in kinetic energy is",
  "Iω²/4", ["Iω²/2", "Iω²", "Iω²/8"],
  "Iω = 2Iω′ ⇒ ω′ = ω/2. KE before = ½Iω², after = ½(2I)(ω/2)² = ¼Iω². Loss = ¼Iω²."),
 ("MHT-CET 2017", "A disc of M.I. I₁ rotates with angular velocity ω. A second disc of M.I. I₂, at rest, is placed coaxially on it and they rotate together. The energy lost is",
  "I₁I₂ω²/[2(I₁ + I₂)]", ["I₁I₂ω²/(I₁ + I₂)", "I₁ω²/2", "(I₁ − I₂)ω²/2"],
  "ω′ = I₁ω/(I₁ + I₂). Loss = ½I₁ω² − ½(I₁ + I₂)ω′² = I₁I₂ω²/[2(I₁ + I₂)]."),
 ("MHT-CET 2021 · 22 Sep (E)", "A child stands at the centre of a rotating platform with kinetic energy E. When the child stretches his arms, the M.I. doubles. The new kinetic energy is",
  "E/2", ["2E", "E/4", "E"],
  "L is conserved, and E = L²/(2I). Doubling I halves E."),
 ("MHT-CET 2025 · 26 Apr (E)", "A man standing on a rotating turntable folds his arms, which reduces the M.I. by 25%. His rotational kinetic energy",
  "increases by 33.3%", ["increases by 25%", "decreases by 25%", "stays the same"],
  "E = L²/(2I) with L constant. I′ = 0.75I ⇒ E′ = E/0.75 = 1.333E, an increase of 33.3%."),
 ("Practice (CET pattern)", "If the Earth suddenly shrank to half its radius with mass unchanged, the length of the day would become",
  "6 h", ["12 h", "48 h", "3 h"],
  "Iω constant and I ∝ R². R → R/2 makes I one-fourth, so ω becomes 4 times and the day is 24/4 = 6 h."),
 ("MHT-CET 2023 · 12 May (M)", "A disc rotates freely with angular velocity ω. An identical disc at rest is gently placed coaxially on it. The common angular velocity is",
  "ω/2", ["ω", "2ω", "ω/4"],
  "Iω = 2Iω′ ⇒ ω′ = ω/2."),
], tip="Angular momentum is conserved; kinetic energy is not. ‘Placed gently’ = energy is lost.")

# ───────────────────────── 9. Rotational KE ─────────────────────────
topic("rotational-ke", "Rotational Kinetic Energy & Work",
"""<p>A rotating body has kinetic energy <b>E = ½Iω²</b>, just like ½mv². The work done by a torque equals the change in rotational KE.</p>
<p>Useful link: E = L²/(2I) = ½Lω. For bodies with the <b>same KE</b>, L ∝ √I; for the <b>same L</b>, E ∝ 1/I.</p>""",
[["Rotational KE", "E = ½Iω² = L²/(2I) = ½Lω"], ["Work–energy", "W = ΔE = ½I(ω₂² − ω₁²)"], ["Work by constant torque", "W = τθ"], ["Power", "P = τω"],
 ["Rod falling from vertical (hinged at ground)", "ω = √(3g/L)"]],
[
 ("MHT-CET 2022 · 5 Aug (E)", "A body rotating about its axis has rotational kinetic energy E and angular momentum L. Its M.I. is",
  "L²/(2E)", ["2E/L²", "L/(2E)", "E²/(2L)"],
  "E = L²/(2I) ⇒ I = L²/(2E)."),
 ("MHT-CET 2023 · 11 May (E)", "Two bodies with M.I. I and 2I have equal rotational kinetic energies. The ratio of their angular momenta is",
  "1 : √2", ["√2 : 1", "1 : 2", "2 : 1"],
  "L = √(2IE). With equal E, L ∝ √I ⇒ 1 : √2."),
 ("MHT-CET 2009", "Two freely rotating bodies have equal angular momenta and M.I. I₁ > I₂. Their kinetic energies E₁ and E₂ satisfy",
  "E₁ < E₂", ["E₁ > E₂", "E₁ = E₂", "E₁ = 2E₂"],
  "E = L²/(2I). Same L ⇒ larger I has smaller KE, so E₁ < E₂."),
 ("MHT-CET 2019 · 2 May (E)", "12000 J of work increases the frequency of a flywheel from 10 Hz to 20 Hz. Its M.I. is",
  "20/π² kg m²", ["10/π² kg m²", "40/π² kg m²", "2π² kg m²"],
  "W = ½I(ω₂² − ω₁²) = ½I·4π²(400 − 100) = 600π² I. I = 12000/(600π²) = 20/π² kg m²."),
 ("MHT-CET 2020 · 13 Oct (E)", "A rotating body has angular momentum L. If its frequency is halved and its kinetic energy doubled, its angular momentum becomes",
  "4L", ["2L", "L", "L/4"],
  "L = 2E/ω. E → 2E and ω → ω/2 ⇒ L → 4L."),
 ("MHT-CET 2022 · 7 Aug (M)", "A solid sphere and a solid cylinder of the same mass and radius rotate about their symmetry axes; the cylinder rotates twice as fast. The ratio of KE (sphere : cylinder) is",
  "1 : 5", ["5 : 1", "2 : 5", "1 : 10"],
  "Sphere: ½(⅖MR²)ω² = MR²ω²/5. Cylinder: ½(½MR²)(2ω)² = MR²ω². Ratio = 1 : 5."),
 ("MHT-CET 2024 · 15 May (M)", "If the angular velocity of a rotating body increases by 20%, its rotational kinetic energy increases by",
  "44%", ["20%", "40%", "22%"],
  "E ∝ ω². (1.2)² = 1.44 ⇒ 44% increase."),
 ("MHT-CET 2023 · 13 May (E)", "A thin uniform rod of length L stands vertically with its lower end hinged on the ground. It falls freely. Its angular velocity when it strikes the ground is",
  "√(3g/L)", ["√(g/L)", "√(6g/L)", "√(2g/L)"],
  "Centre of mass falls L/2: mg(L/2) = ½(mL²/3)ω² ⇒ ω² = 3g/L."),
], tip="When only ‘E’ and ‘L’ are given, use E = L²/2I — it solves most ratio questions in one line.")

# ───────────────────────── 10. Rolling motion ─────────────────────────
topic("rolling", "Rolling Motion",
"""<p>Rolling without slipping = translation of the centre + rotation about the centre, with <b>v = Rω</b>. The point touching the ground is momentarily at rest; the top point moves at 2v.</p>
<p>Total KE = ½mv²(1 + K²/R²). On an incline, bodies with <b>smaller K²/R²</b> roll down faster: solid sphere (⅖) &gt; disc/cylinder (½) &gt; hollow sphere (⅔) &gt; ring (1).</p>""",
[["Total KE", "E = ½mv²(1 + K²/R²)"], ["Speed at bottom of incline (height h)", "v = √[2gh/(1 + K²/R²)]"],
 ["Acceleration on incline", "a = g sin θ/(1 + K²/R²)"], ["Rotational share of KE", "E<sub>rot</sub>/E = (K²/R²)/(1 + K²/R²)"],
 ["K²/R² values", "ring 1, disc/cylinder ½, solid sphere ⅖, hollow sphere ⅔"]],
[
 ("MHT-CET 2023 · 13 May (M)", "A body rolls without slipping such that its rotational KE equals its translational KE. The body is a",
  "ring", ["disc", "solid sphere", "hollow sphere"],
  "E<sub>rot</sub> = E<sub>trans</sub> ⇒ K²/R² = 1, which is a ring."),
 ("MHT-CET 2023 · 9 May (M)", "For a solid sphere rolling without slipping, the ratio of total KE to rotational KE is",
  "7 : 2", ["2 : 7", "7 : 5", "5 : 2"],
  "Total = ½mv²(1 + ⅖) = (7/10)mv². Rotational = ½(⅖mR²)(v/R)² = (1/5)mv². Ratio = 7 : 2."),
 ("MHT-CET 2024 · 2 May (E)", "A solid sphere rolls without slipping down an incline of 30°. Its linear acceleration is",
  "5g/14", ["5g/7", "g/2", "2g/7"],
  "a = g sin θ/(1 + ⅖) = (5/7)(g/2) = 5g/14."),
 ("MHT-CET 2023 · 14 May (E)", "A solid cylinder and a solid sphere roll down the same incline without slipping. The ratio of their accelerations (cylinder : sphere) is",
  "14 : 15", ["15 : 14", "5 : 7", "2 : 3"],
  "a ∝ 1/(1 + K²/R²). Cylinder: 2/3; sphere: 5/7. (2/3) ÷ (5/7) = 14/15."),
 ("MHT-CET 2019 · 3 May (M)", "A solid sphere rolls down from the top of an incline of height 7 m without slipping. Its linear speed at the bottom is (g = 10 m/s²)",
  "√100 m/s", ["√(140/3) m/s", "√(280/3) m/s", "√70 m/s"],
  "v² = 2gh/(1 + ⅖) = 10gh/7 = 10 × 10 × 7/7 = 100. v = 10 m/s."),
 ("MHT-CET 2026 · 15 May (E)", "A ring and a solid sphere roll down the same incline from the same height. The ratio of their speeds at the bottom (ring : sphere) is",
  "√7 : √10", ["√10 : √7", "5 : 7", "1 : √2"],
  "v ∝ 1/√(1 + K²/R²). Ring: 1/√2; sphere: √(5/7). Ratio = √(1/2) ÷ √(5/7) = √(7/10)."),
 ("MHT-CET 2016", "A ring and a disc of equal mass roll with the same linear velocity. If the total KE of the ring is 4 J, the total KE of the disc is",
  "3 J", ["2 J", "4 J", "1 J"],
  "Ring: ½mv²(1 + 1) = mv² = 4 J. Disc: ½mv²(1 + ½) = ¾mv² = 3 J."),
 ("MHT-CET 2020 · 16 Oct (M)", "A solid cylinder of mass M rolls down an incline of height h without slipping. Its rotational KE at the bottom is",
  "Mgh/3", ["Mgh/2", "Mgh", "2Mgh/3"],
  "Total KE = Mgh. Rotational share = (½)/(1 + ½) = ⅓. So E<sub>rot</sub> = Mgh/3."),
 ("MHT-CET 2024 · 3 May (E)", "A wheel of radius 1 m rolls forward through half a rotation (180°) without slipping. The displacement of the point that was initially in contact with the ground is",
  "√(π² + 4) m", ["π m", "2 m", "2π m"],
  "The point moves πR = π m forward and rises to the top, 2R = 2 m up. Displacement = √(π² + 2²) m."),
], tip="Rolling race order (fastest first): solid sphere → disc/cylinder → hollow sphere → ring. It does not depend on mass or radius.")

# ───────────────────────── build JSON ─────────────────────────
rng = random.Random(20261206)
total = 0
for t in T:
    out = []
    for tag, q, right, wrong, exp in t["qs"]:
        opts = [right] + wrong
        assert len(opts) == 4 and len(set(opts)) == 4, q
        order = list(range(4)); rng.shuffle(order)
        shuffled = [opts[i] for i in order]
        out.append({"tag": tag, "q": q, "o": shuffled, "a": shuffled.index(right), "exp": exp})
    t["qs"] = out
    total += len(out)

data = {"chapter": "Rotational Dynamics", "total": total, "topics": T}
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "practice", "hsc-12-physics-ch1-rotational-dynamics.json")
json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("questions:", total, "topics:", len(T))
from collections import Counter
print("answer positions:", Counter(q["a"] for t in T for q in t["qs"]))
