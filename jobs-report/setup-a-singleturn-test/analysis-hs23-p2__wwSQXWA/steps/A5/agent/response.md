

Um das Integral
$$ I = \int_U \frac{1}{x^2 + y^2 + z^2} \, dx \, dy \, dz $$
über den Bereich $U = \{(x, y, z) \in \mathbb{R}^3 \mid 1 \leq x^2 + y^2 + z^2 \leq 2\}$ zu berechnen, wechseln wir in Kugelkoordinaten.

Sei die Transformation gegeben durch:
$$ x = r \sin\varphi \cos\theta, \quad y = r \sin\varphi \sin\theta, \quad z = r \cos\varphi $$
mit den Variablenbereichen:
$$ r \in [1, \sqrt{2}], \quad \varphi \in [0, \pi], \quad \theta \in [0, 2\pi] $$
Da $x^2 + y^2 + z^2 = r^2$ ist, wird der Integrand zu $\frac{1}{r^2}$.
Der Jacobi-Faktor der Koordinatentransformation ist $J = r^2 \sin\varphi$.

Das Integral lässt sich nun als iteriertes Integral schreiben:
$$ I = \int_0^{2\pi} \int_0^{\pi} \int_1^{\sqrt{2}} \frac{1}{r^2} \cdot r^2 \sin\varphi \, dr \, d\varphi \, d\theta $$
Der Term $\frac{1}{r^2}$ und $r^2$ kürzen sich weg, sodass das Integral vereinfacht zu:
$$ I = \int_0^{2\pi} \int_0^{\pi} \int_1^{\sqrt{2}} \sin\varphi \, dr \, d\varphi \, d\theta $$
Da der Integrand und die Integrationsgrenzen separabel sind, können wir das Integral in ein Produkt von drei einfacheren Integralen zerlegen:
$$ I = \left( \int_0^{2\pi} d\theta \right) \cdot \left( \int_0^{\pi} \sin\varphi \, d\varphi \right) \cdot \left( \int_1^{\sqrt{2}} dr \right) $$

Wir berechnen die einzelnen Faktoren:
1. $\int_0^{2\pi} d\theta = [\theta]_0^{2\pi} = 2\pi$
2. $\int_0^{\pi} \sin\varphi \, d\varphi = [-\cos\varphi]_0^{\pi} = -\cos(\pi) - (-\cos(0)) = -(-1) - (-1) = 2$
3. $\int_1^{\sqrt{2}} dr = [r]_1^{\sqrt{2}} = \sqrt{2} - 1$

Multiplizieren wir die Ergebnisse, erhalten wir:
$$ I = 2\pi \cdot 2 \cdot (\sqrt{2} - 1) = 4\pi(\sqrt{2} - 1) $$

Der Wert des Integrals ist also $\boxed{4\pi(\sqrt{2} - 1)}$.