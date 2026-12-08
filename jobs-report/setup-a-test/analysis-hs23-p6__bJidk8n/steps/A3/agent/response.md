

# Answer to A3

Die Tangentialebene an den Graphen von $f$ im Punkt $(x_0, y_0, f(x_0, y_0))$ ist genau dann horizontal, wenn der Gradient von $f$ an der Stelle $(x_0, y_0)$ der Nullvektor ist. Das bedeutet, dass beide partiellen Ableitungen an dieser Stelle verschwinden müssen:
$$ \frac{\partial f}{\partial x}(x_0, y_0) = 0 \quad \text{und} \quad \frac{\partial f}{\partial y}(x_0, y_0) = 0. $$

Aus der Lösung zu Frage A2 kennen wir die partiellen Ableitungen:
$$ \frac{\partial f}{\partial x}(x, y) = e^{\sin(x) + y^2} \cdot \cos(x) $$
$$ \frac{\partial f}{\partial y}(x, y) = e^{\sin(x) + y^2} \cdot 2y $$

Da die Exponentialfunktion $e^z$ für alle reellen Zahlen $z$ strikt positiv ist ($e^z > 0$), kann der Faktor $e^{\sin(x_0) + y_0^2}$ nicht null werden. Wir können ihn also aus den Gleichungen kürzen. Das zu lösende System reduziert sich auf:
1. $\cos(x_0) = 0$
2. $2y_0 = 0 \implies y_0 = 0$

Die Lösungen der ersten Gleichung sind $x_0 = \frac{\pi}{2} + k\pi$ für $k \in \mathbb{Z}$.
Die Lösung der zweiten Gleichung ist $y_0 = 0$.

Somit sind die gesuchten Punkte $(x_0, y_0) \in \mathbb{R}^2$:
$$ (x_0, y_0) = \left( \frac{\pi}{2} + k\pi, 0 \right) \quad \text{mit } k \in \mathbb{Z}. $$
\hfill $\square$