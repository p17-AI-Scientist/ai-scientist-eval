

# Lösung zu A5

## Ergebnis
Der Wert des Integrals beträgt:
$$ 4\pi(\sqrt{2} - 1) $$

## Herleitung und Begründung

### 1. Wahl der Koordinaten
Da das Integrationsgebiet $U$ durch eine Ungleichung in $x^2 + y^2 + z^2$ beschrieben ist und der Integrand ausschließlich von diesem Ausdruck abhängt, bietet sich die Umstellung auf Kugelkoordinaten an. Wir definieren:
$$ x = r \sin\varphi \cos\theta, \quad y = r \sin\varphi \sin\theta, \quad z = r \cos\varphi $$
mit $r \geq 0$, $\varphi \in [0, \pi]$ und $\theta \in [0, 2\pi)$.

Die Jacobi-Determinante dieser Transformation beträgt $J = r^2 \sin\varphi$. Damit ersetzt sich das Volumenelement durch:
$$ dx \, dy \, dz = r^2 \sin\varphi \, dr \, d\varphi \, d\theta $$

### 2. Anpassung des Integrationsbereichs
Die Definitionsmenge $U = \{(x, y, z) \in \mathbb{R}^3 \mid 1 \leq x^2 + y^2 + z^2 \leq 2\}$ wird in Kugelkoordinaten zu:
$$ 1 \leq r^2 \leq 2 \quad \Longleftrightarrow \quad 1 \leq r \leq \sqrt{2} $$
Da $U$ einen vollständigen sphärischen Hohlraum beschreibt, laufen die Winkel über ihre kompletten Standardbereiche:
$$ 0 \leq \varphi \leq \pi, \quad 0 \leq \theta \leq 2\pi $$

### 3. Aufstellen und Berechnen des Integrals
Der Integrand wandelt sich zu:
$$ \frac{1}{x^2 + y^2 + z^2} = \frac{1}{r^2} $$
Einsetzen in das Integral ergibt:
$$ I = \int_{0}^{2\pi} \int_{0}^{\pi} \int_{1}^{\sqrt{2}} \frac{1}{r^2} \cdot r^2 \sin\varphi \, dr \, d\varphi \, d\theta $$
Die Faktoren $r^2$ kürzen sich, sodass das Integral vollständig faktorisiert:
$$ I = \left( \int_{0}^{2\pi} d\theta \right) \cdot \left( \int_{0}^{\pi} \sin\varphi \, d\varphi \right) \cdot \left( \int_{1}^{\sqrt{2}} 1 \, dr \right) $$

Wir berechnen die drei eindimensionalen Integrale separat:
1. $\displaystyle \int_{0}^{2\pi} d\theta = 2\pi$
2. $\displaystyle \int_{0}^{\pi} \sin\varphi \, d\varphi = \Big[ -\cos\varphi \Big]_0^\pi = -(-1) - (-1) = 2$
3. $\displaystyle \int_{1}^{\sqrt{2}} 1 \, dr = \Big[ r \Big]_1^{\sqrt{2}} = \sqrt{2} - 1$

Das Produkt der Ergebnisse liefert den Gesamtwert:
$$ I = 2\pi \cdot 2 \cdot (\sqrt{2} - 1) = 4\pi(\sqrt{2} - 1) $$

Somit ist der gesuchte Wert des Integrals $\boxed{4\pi(\sqrt{2} - 1)}$.