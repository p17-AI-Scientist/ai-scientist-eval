

# Lösung zu Frage A

Wir bestimmen zunächst die kumulative Verteilungsfunktion (CDF) von $M = \max(U_1, U_2, U_3)$ und leiten daraus die Wahrscheinlichkeitsdichte (PDF) ab.

Für beliebiges $x \in \mathbb{R}$ gilt per Definition:
$$
F_M(x) = P(M \le x) = P\big(\max(U_1, U_2, U_3) \le x\big).
$$

Die Bedingung $\max(U_1, U_2, U_3) \le x$ ist äquivalent dazu, dass jede einzelne Zufallsvariable den Wert $x$ nicht überschreitet:
$$
P\big(\max(U_1, U_2, U_3) \le x\big) = P(U_1 \le x, \, U_2 \le x, \, U_3 \le x).
$$

Da $U_1, U_2, U_3$ unabhängig (und identisch verteilt) sind, faktorisiert die gemeinsame Wahrscheinlichkeit in das Produkt der Einzelwahrscheinlichkeiten:
$$
P(U_1 \le x, \, U_2 \le x, \, U_3 \le x) = P(U_1 \le x) \cdot P(U_2 \le x) \cdot P(U_3 \le x) = \big[F_U(x)\big]^3,
$$
wobei $F_U(x)$ die Verteilungsfunktion einer einzelnen $Uni([0,1])$-Zufallsvariablen ist.

Für $U \sim Uni([0,1])$ gilt bekanntlich:
$$
F_U(x) = 
\begin{cases} 
0 & x < 0, \\
x & 0 \le x \le 1, \\
1 & x > 1.
\end{cases}
$$

Einsetzen liefert die Verteilungsfunktion von $M$:
$$
F_M(x) = 
\begin{cases} 
0 & x < 0, \\
x^3 & 0 \le x \le 1, \\
1 & x > 1.
\end{cases}
$$

Die Wahrscheinlichkeitsdichte $f_M(x)$ erhält man durch Ableitung von $F_M(x)$ nach $x$ (fast überall gilt $\frac{d}{dx}F_M(x) = f_M(x)$):
$$
f_M(x) = \frac{d}{dx} F_M(x) = 
\begin{cases} 
3x^2 & 0 < x < 1, \\
0 & \text{sonst}.
\end{cases}
$$

**Ergebnis:** Die Wahrscheinlichkeitsdichte von $M$ ist gegeben durch
$$
f_M(x) = 3x^2 \cdot \mathbf{1}_{[0,1]}(x).
$$