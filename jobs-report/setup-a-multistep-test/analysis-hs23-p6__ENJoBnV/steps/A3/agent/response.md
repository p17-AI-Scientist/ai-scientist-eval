

### Lösung für Frage A3

Eine Tangentialebene des Graphen der Funktion $f$ an der Stelle $(x_0, y_0)$ ist genau dann horizontal, wenn der Gradient von $f$ an dieser Stelle verschwindet, also der Nullvektor ist. Wir müssen also das folgende Gleichungssystem lösen:
$$ \frac{\partial f}{\partial x}(x_0, y_0) = 0 \quad \text{und} \quad \frac{\partial f}{\partial y}(x_0, y_0) = 0. $$

Aus der Berechnung in Aufgabe A2 sind die partiellen Ableitungen bekannt:
$$ \frac{\partial f}{\partial x}(x, y) = e^{\sin(x) + y^2} \cos(x) $$
$$ \frac{\partial f}{\partial y}(x, y) = 2y \, e^{\sin(x) + y^2} $$

Da die Exponentialfunktion $e^u$ für alle $u \in \mathbb{R}$ strikt positiv ist ($e^u > 0$), kann dieser Faktor in den Ableitungen nie Null werden. Wir können die Gleichungen daher auf die verbleibenden Faktoren reduzieren.

**1. Bedingung für $\frac{\partial f}{\partial y} = 0$:**
$$ 2y_0 \, e^{\sin(x_0) + y_0^2} = 0 \implies 2y_0 = 0 \implies y_0 = 0. $$

**2. Bedingung für $\frac{\partial f}{\partial x} = 0$:**
$$ e^{\sin(x_0) + y_0^2} \cos(x_0) = 0 \implies \cos(x_0) = 0. $$
Die Nullstellen des Kosinus sind gegeben durch:
$$ x_0 = \frac{\pi}{2} + k\pi, \quad k \in \mathbb{Z}. $$

**Ergebnis:**
Die Menge aller Punkte, an denen die Tangentialebene horizontal ist, lautet:
$$ (x_0, y_0) = \left( \frac{\pi}{2} + k\pi, \, 0 \right) \quad \text{für alle } k \in \mathbb{Z}. $$