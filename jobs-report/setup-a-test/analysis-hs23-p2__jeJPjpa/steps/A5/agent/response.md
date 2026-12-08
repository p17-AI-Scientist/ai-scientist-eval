

# Lösung zu Aufgabe A5

Zur Berechnung des Integrals
$$ I = \int_U \frac{1}{x^2 + y^2 + z^2} \, \mathrm{d}x \, \mathrm{d}y \, \mathrm{d}z $$
mit dem Integrationsbereich $U = \{(x, y, z) \in \mathbb{R}^3 \mid 1 \leq x^2 + y^2 + z^2 \leq 2\}$, wenden wir die Transformation zu Kugelkoordinaten an.

## 1. Transformation zu Kugelkoordinaten
Wir verwenden die Substitution:
$$
\begin{aligned}
x &= \rho \sin \phi \cos \theta \\
y &= \rho \sin \phi \sin \theta \\
z &= \rho \cos \phi
\end{aligned}
$$
mit den Parametern $\rho \geq 0$, $\phi \in [0, \pi]$ und $\theta \in [0, 2\pi]$.
Die Jacobi-Determinante dieser Transformation beträgt $J = \rho^2 \sin \phi$. Damit transformiert sich das Volumenelement wie folgt:
$$ \mathrm{d}x \, \mathrm{d}y \, \mathrm{d}z = \rho^2 \sin \phi \, \mathrm{d}\rho \, \mathrm{d}\phi \, \mathrm{d}\theta $$

## 2. Integrand und Integrationsgrenzen
Der Integrand vereinfacht sich in Kugelkoordinaten zu:
$$ \frac{1}{x^2 + y^2 + z^2} = \frac{1}{\rho^2} $$
Der Bereich $U$ wird durch die Ungleichung $1 \leq x^2 + y^2 + z^2 \leq 2$ definiert, was äquivalent ist zu $1 \leq \rho^2 \leq 2$. Daraus ergeben sich die Grenzen für die radiale Koordinate:
$$ 1 \leq \rho \leq \sqrt{2} $$
Die Winkel durchlaufen den gesamten Raum:
$$ 0 \leq \phi \leq \pi, \quad 0 \leq \theta \leq 2\pi $$

## 3. Berechnung des Integrals
Einsetzen des Integranden, der Jacobi-Determinante und der Grenzen in das Integral liefert:
$$
\begin{aligned}
I &= \int_{0}^{2\pi} \int_{0}^{\pi} \int_{1}^{\sqrt{2}} \left( \frac{1}{\rho^2} \right) \cdot \left( \rho^2 \sin \phi \right) \, \mathrm{d}\rho \, \mathrm{d}\phi \, \mathrm{d}\theta \\
&= \int_{0}^{2\pi} \int_{0}^{\pi} \int_{1}^{\sqrt{2}} \sin \phi \, \mathrm{d}\rho \, \mathrm{d}\phi \, \mathrm{d}\theta
\end{aligned}
$$
Da die Integrationsgrenzen konstant sind und der Integrand separabel, können wir das Integral als Produkt von drei Einzelfaktoren berechnen:
$$ I = \left( \int_{0}^{2\pi} \mathrm{d}\theta \right) \cdot \left( \int_{0}^{\pi} \sin \phi \, \mathrm{d}\phi \right) \cdot \left( \int_{1}^{\sqrt{2}} \mathrm{d}\rho \right) $$

Wir bestimmen die Werte der einzelnen Integrale:
1.  $\int_{0}^{2\pi} \mathrm{d}\theta = 2\pi$
2.  $\int_{0}^{\pi} \sin \phi \, \mathrm{d}\phi = [-\cos \phi]_{0}^{\pi} = -(-1) - (-1) = 2$
3.  $\int_{1}^{\sqrt{2}} \mathrm{d}\rho = [\rho]_{1}^{\sqrt{2}} = \sqrt{2} - 1$

Das Endergebnis ist das Produkt dieser Werte:
$$ I = 2\pi \cdot 2 \cdot (\sqrt{2} - 1) = 4\pi(\sqrt{2} - 1) $$

\textbf{Ergebnis:}
$$ \int_U \frac{1}{x^2 + y^2 + z^2} \, \mathrm{d}x \, \mathrm{d}y \, \mathrm{d}z = 4\pi(\sqrt{2} - 1) $$