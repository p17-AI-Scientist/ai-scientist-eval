

Um den maximalen Wert der Funktion $f(x, y) = x + y$ auf der Ellipse $E = \{(x, y) \in \mathbb{R}^2 \mid x^2 + \frac{1}{3}y^2 = 1\}$ zu bestimmen, wenden wir die Methode der Lagrange-Multiplikatoren an. Da $E$ kompakt und $f$ stetig ist, nimmt $f$ auf $E$ ein Maximum an.

Definiere die Lagrange-Funktion
$$
\mathcal{L}(x, y, \lambda) = x + y - \lambda \left( x^2 + \frac{1}{3}y^2 - 1 \right).
$$
Die notwendigen Bedingungen für ein Extremum lauten:
$$
\begin{aligned}
\frac{\partial \mathcal{L}}{\partial x} &= 1 - 2\lambda x = 0, \\
\frac{\partial \mathcal{L}}{\partial y} &= 1 - \frac{2}{3}\lambda y = 0, \\
\frac{\partial \mathcal{L}}{\partial \lambda} &= -\left( x^2 + \frac{1}{3}y^2 - 1 \right) = 0.
\end{aligned}
$$
Aus den ersten beiden Gleichungen folgt $x = \frac{1}{2\lambda}$ und $y = \frac{3}{2\lambda}$. Einsetzen in die Nebenbedingung ergibt:
$$
\left( \frac{1}{2\lambda} \right)^2 + \frac{1}{3} \left( \frac{3}{2\lambda} \right)^2 = 1
\implies \frac{1}{4\lambda^2} + \frac{3}{4\lambda^2} = 1
\implies \frac{1}{\lambda^2} = 1
\implies \lambda = \pm 1.
$$
Für $\lambda = 1$ erhalten wir den Kandidaten $(x, y) = \left(\frac{1}{2}, \frac{3}{2}\right)$ mit Funktionswert $f\left(\frac{1}{2}, \frac{3}{2}\right) = 2$.
Für $\lambda = -1$ erhalten wir den Kandidaten $(x, y) = \left(-\frac{1}{2}, -\frac{3}{2}\right)$ mit Funktionswert $f\left(-\frac{1}{2}, -\frac{3}{2}\right) = -2$.

Der maximale Wert, den $f$ auf der Ellipse annimmt, ist somit $\boxed{2}$.