

# Lösung zu Aufgabe A3

## Problemstellung
Es ist der maximale Wert der Funktion
$$ f(x, y) = x + y $$
unter der Nebenbedingung
$$ x^2 + \frac{1}{3}y^2 = 1 $$
zu bestimmen.

## Lösungsweg (Lagrange-Multiplikatoren)
Wir definieren die Lagrange-Funktion $L(x, y, \lambda) = f(x, y) - \lambda (g(x, y) - 1)$, wobei $g(x, y) = x^2 + \frac{1}{3}y^2$.
Die notwendige Bedingung für ein Extremum lautet:
$$ \nabla f(x, y) = \lambda \nabla g(x, y) $$

**1. Berechnung der Gradienten:**
$$ \nabla f(x, y) = \begin{pmatrix} 1 \\ 1 \end{pmatrix}, \quad \nabla g(x, y) = \begin{pmatrix} 2x \\ \frac{2}{3}y \end{pmatrix} $$

**2. Aufstellen des Gleichungssystems:**
$$
\begin{cases}
1 = \lambda \cdot 2x & \implies x = \frac{1}{2\lambda} \\
1 = \lambda \cdot \frac{2}{3}y & \implies y = \frac{3}{2\lambda} \\
x^2 + \frac{1}{3}y^2 = 1 & \text{(Nebenbedingung)}
\end{cases}
$$
(Hinweis: $\lambda \neq 0$, da sonst $1=0$ folgen würde.)

**3. Lösen nach $\lambda$:**
Einsetzen von $x$ und $y$ in die Nebenbedingung:
$$ \left(\frac{1}{2\lambda}\right)^2 + \frac{1}{3}\left(\frac{3}{2\lambda}\right)^2 = 1 $$
$$ \frac{1}{4\lambda^2} + \frac{1}{3} \cdot \frac{9}{4\lambda^2} = 1 $$
$$ \frac{1}{4\lambda^2} + \frac{3}{4\lambda^2} = 1 $$
$$ \frac{4}{4\lambda^2} = 1 \implies \frac{1}{\lambda^2} = 1 \implies \lambda^2 = 1 $$
Daraus folgt $\lambda = 1$ oder $\lambda = -1$.

**4. Bestimmung der kritischen Punkte und Funktionswerte:**

*   **Fall $\lambda = 1$:**
    $$ x = \frac{1}{2}, \quad y = \frac{3}{2} $$
    Funktionswert:
    $$ f\left(\frac{1}{2}, \frac{3}{2}\right) = \frac{1}{2} + \frac{3}{2} = 2 $$

*   **Fall $\lambda = -1$:**
    $$ x = -\frac{1}{2}, \quad y = -\frac{3}{2} $$
    Funktionswert:
    $$ f\left(-\frac{1}{2}, -\frac{3}{2}\right) = -\frac{1}{2} - \frac{3}{2} = -2 $$

## Ergebnis
Da die Ellipse eine kompakte Menge ist und $f$ stetig ist, existiert ein globales Maximum. Der größere der berechneten Werte ist das Maximum.

Der maximale Wert ist **2**.