

Die Tangentialebene des Graphen von $f$ bei einer Stelle $(x_0, y_0)$ ist genau dann horizontal, wenn der Gradient von $f$ an dieser Stelle der Nullvektor ist. Das bedeutet, dass beide partiellen Ableitungen an der Stelle $(x_0, y_0)$ verschwinden müssen:
$$
\frac{\partial f}{\partial x}(x_0, y_0) = 0 \quad \text{und} \quad \frac{\partial f}{\partial y}(x_0, y_0) = 0.
$$

Mit den in Aufgabe A2 berechneten Ableitungen erhalten wir das folgende Gleichungssystem:
1.  $e^{\sin(x_0) + y_0^2} \cos(x_0) = 0$
2.  $2y_0 e^{\sin(x_0) + y_0^2} = 0$

Wir betrachten den Faktor $e^{\sin(x_0) + y_0^2}$. Da die Exponentialfunktion $e^z$ für alle reellen Zahlen $z$ strikt positiv ist (d.h. $e^z \neq 0$), kann dieser Faktor nicht null sein. Damit die Produkte in den Gleichungen 1 und 2 null werden, müssen die jeweiligen anderen Faktoren verschwinden.

Aus Gleichung 1 folgt:
$$
\cos(x_0) = 0
$$
Die allgemeinen Lösungen für $x_0$ sind:
$$
x_0 = \frac{\pi}{2} + k\pi, \quad k \in \mathbb{Z}
$$

Aus Gleichung 2 folgt:
$$
2y_0 = 0 \implies y_0 = 0
$$

Somit sind die Punkte $(x_0, y_0) \in \mathbb{R}^2$, an denen die Tangentialebene horizontal ist, gegeben durch:
$$
(x_0, y_0) = \left(\frac{\pi}{2} + k\pi, 0\right) \quad \text{für alle } k \in \mathbb{Z}.
$$