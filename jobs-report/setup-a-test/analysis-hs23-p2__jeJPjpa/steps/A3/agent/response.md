

# Lösung zu Aufgabe A3

Gesucht ist das Maximum der Funktion $f(x, y) = x + y$ auf der Ellipse $x^2 + \frac{1}{3}y^2 = 1$.

Wir lösen das Problem mit der Methode der Lagrange-Multiplikatoren. Wir definieren die Zielfunktion $f(x, y) = x + y$ und die Nebenbedingung $g(x, y) = x^2 + \frac{1}{3}y^2 - 1 = 0$.

Die notwendigen Bedingungen für ein Extremum lauten $\nabla f(x, y) = \lambda \nabla g(x, y)$:
$$
\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \lambda \begin{pmatrix} 2x \\ \frac{2}{3}y \end{pmatrix}
$$
Dies entspricht dem Gleichungssystem:
1. $1 = 2\lambda x \implies x = \frac{1}{2\lambda}$
2. $1 = \frac{2}{3}\lambda y \implies y = \frac{3}{2\lambda}$

Einsetzen von $x$ und $y$ in die Nebenbedingung $x^2 + \frac{1}{3}y^2 = 1$ ergibt:
$$
\left(\frac{1}{2\lambda}\right)^2 + \frac{1}{3}\left(\frac{3}{2\lambda}\right)^2 = 1
$$
$$
\frac{1}{4\lambda^2} + \frac{1}{3} \cdot \frac{9}{4\lambda^2} = 1
$$
$$
\frac{1}{4\lambda^2} + \frac{3}{4\lambda^2} = 1 \implies \frac{4}{4\lambda^2} = 1 \implies \lambda^2 = 1 \implies \lambda = \pm 1
$$

Für $\lambda = 1$ ergibt sich $x = \frac{1}{2}$ und $y = \frac{3}{2}$. Der Funktionswert ist:
$$f\left(\frac{1}{2}, \frac{3}{2}\right) = \frac{1}{2} + \frac{3}{2} = 2$$

Für $\lambda = -1$ ergibt sich $x = -\frac{1}{2}$ und $y = -\frac{3}{2}$. Der Funktionswert ist:
$$f\left(-\frac{1}{2}, -\frac{3}{2}\right) = -\frac{1}{2} - \frac{3}{2} = -2$$

Da die Ellipse eine kompakte Menge ist und $f$ stetig, muss das Maximum an einer dieser Stellen angenommen werden. Der maximale Wert ist somit 2.

\textbf{Maximaler Wert: } 2