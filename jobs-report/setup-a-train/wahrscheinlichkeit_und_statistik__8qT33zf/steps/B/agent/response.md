

# Lösung zu Frage B

Wir bestimmen zunächst die gemeinsame kumulative Verteilungsfunktion (CDF) von $L$ und $M$ und leiten daraus die gemeinsame Dichte ab.

Für beliebige $l, m \in \mathbb{R}$ gilt per Definition:
$$
F_{L,M}(l,m) = P(L \le l,\, M \le m).
$$

Wir betrachten zunächst den Fall $0 \le l < m \le 1$. Mit dem Komplementärprinzip lässt sich die Ereignismenge zerlegen:
$$
P(L \le l,\, M \le m) = P(M \le m) - P(L > l,\, M \le m).
$$

Der erste Term ist bereits aus Aufgabe A bekannt:
$$
P(M \le m) = m^3 \quad \text{für } m \in [0,1].
$$

Der zweite Term beschreibt die Wahrscheinlichkeit, dass alle drei Zufallsvariablen strikt größer als $l$ und höchstens $m$ sind:
$$
P(L > l,\, M \le m) = P(l < U_1 \le m,\, l < U_2 \le m,\, l < U_3 \le m).
$$

Da $U_1, U_2, U_3$ unabhängig und identisch $Uni([0,1])$ verteilt sind, faktorisiert die gemeinsame Wahrscheinlichkeit:
$$
P(l < U_i \le m) = F_U(m) - F_U(l) = m - l.
$$
Somit folgt:
$$
P(L > l,\, M \le m) = (m - l)^3.
$$

Einsetzen in die CDF liefert für den relevanten Bereich $0 \le l < m \le 1$:
$$
F_{L,M}(l,m) = m^3 - (m - l)^3.
$$

Für $l \ge m$ gilt $P(L \le l, M \le m) = P(M \le m) = m^3$, da die Bedingung $L \le l$ automatisch erfüllt ist, wenn $M \le m \le l$. Für $l<0$ oder $m>1$ passt man die CDF entsprechend an. Die Dichte wird jedoch nur im inneren des Support $\{0 \le l < m \le 1\}$ von Null abweichen.

Die gemeinsame Wahrscheinlichkeitsdichte $f_{L,M}(l,m)$ erhält man durch zweimalige Differentiation der CDF:
$$
f_{L,M}(l,m) = \frac{\partial^2}{\partial l \, \partial m} F_{L,M}(l,m).
$$

Zuerst differenzieren wir nach $m$:
$$
\frac{\partial}{\partial m} F_{L,M}(l,m) = \frac{\partial}{\partial m} \big[ m^3 - (m - l)^3 \big] = 3m^2 - 3(m - l)^2.
$$

Anschließend differenzieren wir nach $l$:
$$
\frac{\partial}{\partial l} \big[ 3m^2 - 3(m - l)^2 \big] = 0 - 3 \cdot 2(m - l) \cdot (-1) = 6(m - l).
$$

Für $l \ge m$ ist die Dichte per Definition $0$, da das Minimum nicht größer als das Maximum sein kann. Damit lautet die gemeinsame Dichte:
$$
f_{L,M}(l,m) = 
\begin{cases} 
6(m - l) & 0 \le l < m \le 1, \\
0 & \text{sonst}.
\end{cases}
$$

Dies lässt sich kompakt mit der Indikatorfunktion schreiben als:
$$
f_{L,M}(l,m) = 6(m - l) \cdot \mathbf{1}_{\{0 \le l < m \le 1\}}(l,m).
$$