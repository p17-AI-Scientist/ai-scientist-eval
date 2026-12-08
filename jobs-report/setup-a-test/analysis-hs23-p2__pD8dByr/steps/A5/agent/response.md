

# Lösung zu Aufgabe A5

## 1. Wahl der Koordinaten
Der Integrationsbereich $U = \{(x, y, z) \in \mathbb{R}^3 \mid 1 \leq x^2 + y^2 + z^2 \leq 2\}$ ist eine Kugelschale um den Ursprung. Da der Integrand $f(x, y, z) = \frac{1}{x^2 + y^2 + z^2}$ kugelsymmetris ist (er hängt nur vom Abstand $r$ zum Ursprung ab), bietet sich die Transformation zu Kugelkoordinaten an.

Wir verwenden die Standard-Kugelkoordinaten $(r, \theta, \phi)$:
$$
\begin{aligned}
x &= r \sin\theta \cos\phi \\
y &= r \sin\theta \sin\phi \\
z &= r \cos\theta
\end{aligned}
$$
mit $r \geq 0$, $0 \leq \theta \leq \pi$ und $0 \leq \phi < 2\pi$.

Die Jacobi-Determinante dieser Transformation ist $J = r^2 \sin\theta$, sodass das Volumenelement lautet:
$$ dx \, dy \, dz = r^2 \sin\theta \, dr \, d\theta \, d\phi $$

## 2. Festlegung der Integrationsgrenzen
Die Bedingung $1 \leq x^2 + y^2 + z^2 \leq 2$ wird in Kugelkoordinaten zu $1 \leq r^2 \leq 2$. Da $r \geq 0$ ist, gilt für den radialen Bereich:
$$ 1 \leq r \leq \sqrt{2} $$
Da die Schale die gesamte Raumwinkelabdeckung besitzt, sind die Grenzwerte für die Winkel:
$$ 0 \leq \theta \leq \pi, \quad 0 \leq \phi \leq 2\pi $$

## 3. Aufstellen und Auswerten des Integrals
Einsetzen der Transformation und der Grenzen in das Integral $I$:
$$
I = \int_{0}^{2\pi} \int_{0}^{\pi} \int_{1}^{\sqrt{2}} \frac{1}{r^2} \cdot (r^2 \sin\theta) \, dr \, d\theta \, d\phi
$$
Der Term $\frac{1}{r^2}$ kürzt sich mit $r^2$ aus (für $r \geq 1$):
$$
I = \int_{0}^{2\pi} \int_{0}^{\pi} \int_{1}^{\sqrt{2}} \sin\theta \, dr \, d\theta \, d\phi
$$
Da die Integrationsgrenzen konstant sind und der Integrand als Produkt von Funktionen einzelner Variablen dargestellt werden kann, können die Integrale getrennt berechnet werden:
$$
I = \left( \int_{0}^{2\pi} d\phi \right) \cdot \left( \int_{0}^{\pi} \sin\theta \, d\theta \right) \cdot \left( \int_{1}^{\sqrt{2}} dr \right)
$$

**Berechnung der Teilintegrale:**

1.  **Integral über $\phi$:**
    $$ \int_{0}^{2\pi} d\phi = [\phi]_{0}^{2\pi} = 2\pi $$

2.  **Integral über $\theta$:**
    $$ \int_{0}^{\pi} \sin\theta \, d\theta = [-\cos\theta]_{0}^{\pi} = (-\cos\pi) - (-\cos 0) = -(-1) - (-1) = 2 $$

3.  **Integral über $r$:**
    $$ \int_{1}^{\sqrt{2}} dr = [r]_{1}^{\sqrt{2}} = \sqrt{2} - 1 $$

## 4. Endergebnis
Durch Multiplikation der Ergebnisse der Teilintegrale erhalten wir:
$$ I = 2\pi \cdot 2 \cdot (\sqrt{2} - 1) = 4\pi(\sqrt{2} - 1) $$

\boxed{4\pi(\sqrt{2} - 1)}