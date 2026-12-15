

# Lösung zu Frage A3

Um den maximalen Wert der Funktion $f(x, y) = x + y$ auf der Ellipse $E = \{(x, y) \in \mathbb{R}^2 \mid x^2 + \frac{1}{3}y^2 = 1\}$ zu bestimmen, verwenden wir die Methode der Lagrange-Multiplikatoren. 

Da die Menge $E$ kompakt und abgeschlossen ist und $f$ stetig, existiert nach dem Satz vom Minimum und Maximum ein globales Maximum auf $E$. Wir bilden die Lagrange-Funktion
$$\mathcal{L}(x, y, \lambda) = x + y - \lambda \left( x^2 + \frac{1}{3}y^2 - 1 \right).$$

Die notwendigen Bedingungen für ein Extremum erhalten wir durch Setzen der partiellen Ableitungen von $\mathcal{L}$ gleich null:

1. $\frac{\partial \mathcal{L}}{\partial x} = 1 - 2\lambda x = 0 \implies x = \frac{1}{2\lambda}$
2. $\frac{\partial \mathcal{L}}{\partial y} = 1 - \frac{2}{3}\lambda y = 0 \implies y = \frac{3}{2\lambda}$
3. $\frac{\partial \mathcal{L}}{\partial \lambda} = -\left( x^2 + \frac{1}{3}y^2 - 1 \right) = 0 \implies x^2 + \frac{1}{3}y^2 = 1$

Aus (1) folgt unmittelbar $\lambda \neq 0$. Wir setzen die Ausdrücke für $x$ und $y$ aus (1) und (2) in die Nebenbedingung (3) ein:
$$\left( \frac{1}{2\lambda} \right)^2 + \frac{1}{3} \left( \frac{3}{2\lambda} \right)^2 = 1$$
$$\frac{1}{4\lambda^2} + \frac{1}{3} \cdot \frac{9}{4\lambda^2} = 1$$
$$\frac{1}{4\lambda^2} + \frac{3}{4\lambda^2} = 1$$
$$\frac{4}{4\lambda^2} = 1 \implies \lambda^2 = 1 \implies \lambda = \pm 1$$

**Fall $\lambda = 1$:**
$$x = \frac{1}{2}, \quad y = \frac{3}{2}$$
Der Funktionswert ist $f\left(\frac{1}{2}, \frac{3}{2}\right) = \frac{1}{2} + \frac{3}{2} = 2$.

**Fall $\lambda = -1$:**
$$x = -\frac{1}{2}, \quad y = -\frac{3}{2}$$
Der Funktionswert ist $f\left(-\frac{1}{2}, -\frac{3}{2}\right) = -\frac{1}{2} - \frac{3}{2} = -2$.

Da die Ellipse abgeschlossen und beschränkt ist und $f$ stetig, muss das Maximum an einer der kritischen Stellen angenommen werden. Der Vergleich der Funktionswerte zeigt, dass der maximale Wert der Funktion $f$ auf der Ellipse gleich $2$ ist.