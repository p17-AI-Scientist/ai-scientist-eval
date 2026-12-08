

Um die Wahrscheinlichkeitsdichtefunktion (WDF) von $M = \max(U_1, U_2, U_3)$ zu bestimmen, leiten wir zunächst die kumulative Verteilungsfunktion (KVF) $F_M(x)$ her.

Für beliebiges $x \in \mathbb{R}$ gilt per Definition:
$$F_M(x) = P(M \le x) = P(\max(U_1, U_2, U_3) \le x).$$

Das Ereignis $\{\max(U_1, U_2, U_3) \le x\}$ ist äquivalent dazu, dass alle einzelnen Zufallsvariablen kleiner oder gleich $x$ sind:
$$\{\max(U_1, U_2, U_3) \le x\} = \{U_1 \le x\} \cap \{U_2 \le x\} \cap \{U_3 \le x\}.$$

Da $U_1, U_2, U_3$ unabhängig und identisch verteilte (i.i.d.) Zufallsvariablen mit $U_i \sim \text{Uniform}([0,1])$ sind, folgt aus der Unabhängigkeit:
$$F_M(x) = P(U_1 \le x) \cdot P(U_2 \le x) \cdot P(U_3 \le x).$$

Für eine $\text{Uniform}([0,1])$-verteilte Zufallsvariable $U$ ist die KVF gegeben durch $F_U(x) = x$ für $x \in [0,1]$, $0$ für $x < 0$ und $1$ für $x > 1$. Somit erhalten wir für $x \in [0,1]$:
$$F_M(x) = x \cdot x \cdot x = x^3.$$

Zusammengefasst lautet die KVF von $M$:
$$
F_M(x) = \begin{cases}
0 & \text{für } x < 0, \\
x^3 & \text{für } 0 \le x \le 1, \\
1 & \text{für } x > 1.
\end{cases}
$$

Die Wahrscheinlichkeitsdichtefunktion $f_M(x)$ ergibt sich durch Ableiten der KVF nach $x$ (fast überall):
$$f_M(x) = \frac{d}{dx} F_M(x).$$

Für $x \in (0,1)$ gilt somit:
$$f_M(x) = \frac{d}{dx} (x^3) = 3x^2.$$

Außerhalb des Intervalls $[0,1]$ ist $F_M(x)$ konstant ($0$ oder $1$), daher ist die Ableitung dort $0$.

Die gesuchte Wahrscheinlichkeitsdichtefunktion von $M$ ist folglich:
$$
f_M(x) = \begin{cases}
3x^2 & \text{für } 0 \le x \le 1, \\
0 & \text{sonst}.
\end{cases}
$$