#!/usr/bin/env python3
"""HSC Class 11 Maths Part 1 Ch 1 – Angle and its Measurement. Run this file to rebuild its JSON.
This chapter is not in the MHT-CET Std XI list, so its cards are CET-pattern practice questions."""
from _common import topic, write
T = []
P = "Practice (CET pattern)"

topic(T, "degree-radian", "Degree and Radian Measure",
r"""<h4>Two ways to measure an angle</h4>
<p>One full turn $=360^\circ=2\pi$ radians. So $180^\circ=\pi^{c}$ — this one line is all you need for every conversion.</p>
<ul><li><b>Degree → radian:</b> multiply by $\dfrac{\pi}{180}$. Example: $60^\circ=60\times\dfrac{\pi}{180}=\dfrac{\pi}{3}$.</li>
<li><b>Radian → degree:</b> multiply by $\dfrac{180}{\pi}$. Example: $\dfrac{5\pi}{6}=\dfrac{5\times180^\circ}{6}=150^\circ$.</li>
<li>$1^\circ=60'$ (minutes) and $1'=60''$ (seconds). So $1^\circ=3600''$.</li>
<li>$1^{c}=\dfrac{180^\circ}{\pi}\approx57^\circ17'45''$ and $1^\circ=\dfrac{\pi}{180}\approx0.01745^{c}$.</li></ul>
<h4>Angles of a polygon</h4>
<p>Sum of interior angles of an $n$-sided polygon $=(n-2)\pi$. Each interior angle of a <b>regular</b> polygon $=\dfrac{(n-2)\pi}{n}$; each exterior angle $=\dfrac{2\pi}{n}$.</p>""",
[["Basic relation", r"180^\circ=\pi^{c}"], ["Degree to radian", r"\theta^{c}=\theta^\circ\times\dfrac{\pi}{180}"], ["Radian to degree", r"\theta^\circ=\theta^{c}\times\dfrac{180}{\pi}"],
 ["Sub-units", r"1^\circ=60',\quad 1'=60''"], ["Interior angle of regular n-gon", r"\dfrac{(n-2)\pi}{n}"]],
[
 (P, r"The radian measure of $105^\circ$ is",
  r"$\dfrac{7\pi}{12}$", [r"$\dfrac{5\pi}{12}$", r"$\dfrac{7\pi}{6}$", r"$\dfrac{3\pi}{4}$"],
  [r"To change degrees to radians, multiply by $\dfrac{\pi}{180}$.",
   r"$105\times\dfrac{\pi}{180}=\dfrac{105\pi}{180}$.",
   r"Cancel by 15: $\dfrac{105}{180}=\dfrac{7}{12}$.",
   r"<b>Answer:</b> $\dfrac{7\pi}{12}$."]),
 (P, r"The degree measure of $\left(\dfrac{11\pi}{18}\right)^{c}$ is",
  r"$110^\circ$", [r"$120^\circ$", r"$100^\circ$", r"$115^\circ$"],
  [r"To change radians to degrees, put $\pi=180^\circ$.",
   r"$\dfrac{11\times180^\circ}{18}$.",
   r"$\dfrac{180}{18}=10$, so the value is $11\times10^\circ$.",
   r"<b>Answer:</b> $110^\circ$."]),
 (P, r"$40^\circ20'$ expressed in radians is",
  r"$\dfrac{121\pi}{540}$", [r"$\dfrac{121\pi}{180}$", r"$\dfrac{20\pi}{81}$", r"$\dfrac{11\pi}{54}$"],
  [r"First turn the minutes into degrees: $20'=\dfrac{20}{60}=\dfrac13$ degree.",
   r"So $40^\circ20'=40\dfrac13^\circ=\dfrac{121}{3}$ degrees.",
   r"Multiply by $\dfrac{\pi}{180}$: $\dfrac{121}{3}\times\dfrac{\pi}{180}=\dfrac{121\pi}{540}$.",
   r"<b>Answer:</b> $\dfrac{121\pi}{540}$."]),
 (P, r"Each interior angle of a regular octagon, in radians, is",
  r"$\dfrac{3\pi}{4}$", [r"$\dfrac{2\pi}{3}$", r"$\dfrac{5\pi}{6}$", r"$\dfrac{\pi}{4}$"],
  [r"For a regular $n$-gon, each interior angle $=\dfrac{(n-2)\pi}{n}$.",
   r"Octagon: $n=8$, so the angle $=\dfrac{6\pi}{8}$.",
   r"Simplify: $\dfrac{6\pi}{8}=\dfrac{3\pi}{4}$ (that is $135^\circ$).",
   r"<b>Answer:</b> $\dfrac{3\pi}{4}$."]),
 (P, r"The angles of a triangle are in the ratio $3:4:5$. The smallest angle in radians is",
  r"$\dfrac{\pi}{4}$", [r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{6}$", r"$\dfrac{5\pi}{12}$"],
  [r"Let the angles be $3k,4k,5k$. Angles of a triangle add to $\pi$.",
   r"$3k+4k+5k=12k=\pi\Rightarrow k=\dfrac{\pi}{12}$.",
   r"Smallest angle $=3k=\dfrac{3\pi}{12}$.",
   r"<b>Answer:</b> $\dfrac{\pi}{4}$ (that is $45^\circ$)."]),
], tip=r"Remember just one fact: $\pi=180^\circ$. Replace $\pi$ by $180^\circ$ to get degrees; multiply by $\dfrac{\pi}{180}$ to get radians.")

topic(T, "arc-sector", "Arc Length and Area of a Sector",
r"""<h4>Arc length</h4>
<p>In a circle of radius $r$, an angle of $\theta$ <b>radians</b> at the centre cuts an arc of length $\boxed{s=r\theta}$.</p>
<h4>Area of a sector</h4>
<p>Area $=\dfrac12r^2\theta=\dfrac12rs$ ($\theta$ in radians).</p>
<ul><li>Always change $\theta$ to <b>radians</b> before using $s=r\theta$.</li>
<li>Perimeter of a sector $=2r+s$.</li></ul>""",
[["Arc length", r"s=r\theta\quad(\theta\text{ in radians})"], ["Area of a sector", r"A=\dfrac12r^2\theta=\dfrac12rs"], ["Perimeter of a sector", r"P=2r+r\theta"]],
[
 (P, r"In a circle of radius $12\ \text{cm}$, the length of an arc that subtends $60^\circ$ at the centre is",
  r"$4\pi\ \text{cm}$", [r"$6\pi\ \text{cm}$", r"$2\pi\ \text{cm}$", r"$12\pi\ \text{cm}$"],
  [r"Change the angle to radians: $60^\circ=\dfrac{\pi}{3}$.",
   r"Use $s=r\theta$ with $r=12$.",
   r"$s=12\times\dfrac{\pi}{3}=4\pi$.",
   r"<b>Answer:</b> $4\pi\ \text{cm}$."]),
 (P, r"An arc of length $22\ \text{cm}$ subtends an angle of $\dfrac{\pi}{3}$ at the centre. The radius of the circle is ($\pi=\dfrac{22}{7}$)",
  r"$21\ \text{cm}$", [r"$14\ \text{cm}$", r"$7\ \text{cm}$", r"$28\ \text{cm}$"],
  [r"From $s=r\theta$: $r=\dfrac{s}{\theta}$.",
   r"$r=\dfrac{22}{\pi/3}=\dfrac{66}{\pi}$.",
   r"$r=66\times\dfrac{7}{22}=21$.",
   r"<b>Answer:</b> $21\ \text{cm}$."]),
 (P, r"The area of a sector of a circle of radius $6\ \text{cm}$ with central angle $\dfrac{\pi}{4}$ is",
  r"$\dfrac{9\pi}{2}\ \text{cm}^2$", [r"$9\pi\ \text{cm}^2$", r"$\dfrac{3\pi}{2}\ \text{cm}^2$", r"$18\pi\ \text{cm}^2$"],
  [r"Area of a sector $=\dfrac12r^2\theta$.",
   r"$=\dfrac12\times36\times\dfrac{\pi}{4}$.",
   r"$=\dfrac{36\pi}{8}=\dfrac{9\pi}{2}$.",
   r"<b>Answer:</b> $\dfrac{9\pi}{2}\ \text{cm}^2$."]),
 (P, r"A pendulum of length $50\ \text{cm}$ swings through an angle of $18^\circ$. The length of the arc described by its tip is",
  r"$5\pi\ \text{cm}$", [r"$9\pi\ \text{cm}$", r"$10\pi\ \text{cm}$", r"$2.5\pi\ \text{cm}$"],
  [r"Change to radians: $18^\circ=18\times\dfrac{\pi}{180}=\dfrac{\pi}{10}$.",
   r"The tip moves on a circle of radius $r=50\ \text{cm}$.",
   r"$s=r\theta=50\times\dfrac{\pi}{10}=5\pi$.",
   r"<b>Answer:</b> $5\pi\ \text{cm}$."]),
], tip=r"$s=r\theta$ works only when $\theta$ is in <b>radians</b>. Convert first, then multiply.")

topic(T, "clock", "Angle between the Hands of a Clock",
r"""<h4>How fast do the hands move?</h4>
<ul><li>Minute hand: $360^\circ$ in 60 min $\Rightarrow 6^\circ$ per minute.</li>
<li>Hour hand: $30^\circ$ in 60 min $\Rightarrow \dfrac12^\circ$ per minute.</li></ul>
<h4>Quick formula</h4>
<p>At $H$ hours $M$ minutes, the angle between the hands is $\boxed{\left|30H-\dfrac{11}{2}M\right|}$ degrees. If this is more than $180^\circ$, subtract it from $360^\circ$ to get the smaller angle.</p>""",
[["Minute hand speed", r"6^\circ\ \text{per minute}"], ["Hour hand speed", r"\dfrac12^\circ\ \text{per minute}"], ["Angle at H:M", r"\theta=\left|30H-\dfrac{11}{2}M\right|"]],
[
 (P, r"The angle between the hour hand and the minute hand of a clock at $3{:}40$ is",
  r"$130^\circ$", [r"$120^\circ$", r"$140^\circ$", r"$150^\circ$"],
  [r"Use $\theta=\left|30H-\dfrac{11}{2}M\right|$ with $H=3$, $M=40$.",
   r"$30H=90$ and $\dfrac{11}{2}M=\dfrac{11}{2}\times40=220$.",
   r"$\theta=|90-220|=130^\circ$, which is less than $180^\circ$.",
   r"<b>Answer:</b> $130^\circ$."]),
 (P, r"The angle (in radians) between the hands of a clock at $7{:}20$ is",
  r"$\dfrac{5\pi}{9}$", [r"$\dfrac{2\pi}{3}$", r"$\dfrac{4\pi}{9}$", r"$\dfrac{7\pi}{18}$"],
  [r"$\theta=\left|30(7)-\dfrac{11}{2}(20)\right|=|210-110|=100^\circ$.",
   r"Change to radians: $100\times\dfrac{\pi}{180}$.",
   r"$=\dfrac{100\pi}{180}=\dfrac{5\pi}{9}$.",
   r"<b>Answer:</b> $\dfrac{5\pi}{9}$."]),
 (P, r"Through what angle does the minute hand of a clock turn in $25$ minutes?",
  r"$\dfrac{5\pi}{6}$", [r"$\dfrac{2\pi}{3}$", r"$\dfrac{5\pi}{12}$", r"$\dfrac{3\pi}{4}$"],
  [r"The minute hand turns $6^\circ$ every minute.",
   r"In 25 minutes: $25\times6^\circ=150^\circ$.",
   r"In radians: $150\times\dfrac{\pi}{180}=\dfrac{5\pi}{6}$.",
   r"<b>Answer:</b> $\dfrac{5\pi}{6}$."]),
], tip=r"Clock formula: $\left|30H-\dfrac{11}{2}M\right|$. If the answer is above $180^\circ$, take $360^\circ$ minus it.")

write(T, "hsc-11-maths-1-ch1-angle-and-its-measurement", "Angle and its Measurement")
