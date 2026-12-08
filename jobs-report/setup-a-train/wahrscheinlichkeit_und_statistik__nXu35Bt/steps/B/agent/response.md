

Zur Berechnung der gemeinsamen Wahrscheinlichkeitsdichtefunktion (WDF) $f_{L,M}(u,v)$ bestimmen wir zunächst die gemeinsame kumulative Verteilungsfunktion (KVF) $F_{L,M}(u,v) = P(L \le u, M \le v)$.

Für $0 \le u < v \le 1$ lässt sich das Ereignis $\{L \le u, M \le v\}$ durch eine disjunkte Zerlegung des Ereignisses $\{M \le v\}$ darstellen:
$$
\{M \le v\} = \{L \le u, M \le v\} \cup \{L > u, M \le v\}.
$$
Da $L = \min(U_1,U_2,U_3)$ und $M = \max(U_1,U_2,U_3)$ stets $L \le M$ erfüllen, ist die Bedingung $L \le u$ für $u \ge v$ automatisch erfüllt, sobald $M \le v$ gilt. Folglich ist die WDF außerhalb des Bereichs $u < v$ gleich $0$. Wir berechnen die KVF im relevanten Bereich $0 \le u < v \le 1$:
$$
F_{L,M}(u,v) = P(L \le u, M \le v) = P(M \le v) - P(L > u, M \le v).
$$

Mit der Unabhängigkeit der i.i.d. Zufallsvariablen $U_i \sim \text{Uniform}([0,1])$ gilt:
$$
P(M \le v) = P(U_1 \le v, U_2 \le v, U_3 \le v) = v^3.
$$
Ebenso bedeutet $\{L > u, M \le v\}$, dass alle $U_i$ strikt größer als $u$ und kleiner oder gleich $v$ sind:
$$
P(L > u, M \le v) = P(u < U_1 \le v, \, u < U_2 \le v, \, u < U_3 \le v) = (P(u < U_1 \le v))^3 = (v-u)^3.
$$

Damit lautet die gemeinsame KVF für $0 \le u < v \le 1$:
$$
F_{L,M}(u,v) = v^3 - (v-u)^3.
$$

Die gemeinsame WDF erhält man durch partielle Differentiation der KVF nach $u$ und $v$ (fast überall):
$$
f_{L,M}(u,v) = \frac{\partial^2}{\partial u \, \partial v} F_{L,M}(u,v).
$$
Zuerst leiten wir nach $v$ ab:
$$
\frac{\partial}{\partial v} F_{L,M}(u,v) = 3v^2 - 3(v-u)^2.
$$
Anschließend leiten wir das Ergebnis nach $u$ ab:
$$
\frac{\partial}{\partial u} \left( 3v^2 - 3(v-u)^2 \right) = 0 - 3 \cdot 2(v-u) \cdot (-1) = 6(v-u).
$$

Für $u \ge v$ ist $F_{L,M}(u,v) = P(M \le v) = v^3$, da $L \le M \le v \le u$ stets gilt. Die Ableitung nach $u$ und $v$ liefert hier $0$, was konsistent mit der Bedingung $u < v$ ist. Außerhalb des Einheitsquadrats ist die Dichte definitionsgemäß $0$.

Zusammengefasst lautet die gemeinsame Wahrscheinlichkeitsdichtefunktion von $L$ und $M$:
$$
f_{L,M}(u,v) = \begin{cases}
6(v-u) & \text{für } 0 \le u \le v \le 1, \\
0 & \text{sonst}.
\end{cases}
$$