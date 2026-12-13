

Wir berechnen das Integral mittels Kugelkoordinaten. Die gegebene Region $U$ ist eine Kugelschale zwischen den Radien $r=1$ und $r=\sqrt{2}$, und der Integrand ist rein radial abhängig.

**1. Koordinatentransformation**
Wir führen Kugelkoordinaten $(r, \vartheta, \varphi)$ ein:
$$
\begin{aligned}
x &= r \sin\vartheta \cos\varphi, \\
y &= r \sin\vartheta \sin\varphi, \\
z &= r \cos\vartheta,
\end{aligned}
$$
mit $r \geq 0$, $\vartheta \in [0, \pi]$ (Polwinkel) und $\varphi \in [0, 2\pi)$ (Azimutwinkel). Die Jacobi-Matrix dieser Transformation hat die Determinante
$$ J = \frac{\partial(x,y,z)}{\partial(r,\vartheta,\varphi)} = r^2 \sin\vartheta. $$

**2. Transformierte Gebietsbeschreibungen und Integrand**
Die Ungleichung $1 \leq x^2 + y^2 + z^2 \leq 2$ wird in Kugelkoordinaten zu $1 \leq r^2 \leq 2$, also $1 \leq r \leq \sqrt{2}$. Der gesamte Winkelbereich bleibt unverändert. Somit gilt für die parametrisierte Region:
$$ D = \{ (r, \vartheta, \varphi) \mid 1 \leq r \leq \sqrt{2}, \, 0 \leq \vartheta \leq \pi, \, 0 \leq \varphi \leq 2\pi \}. $$
Der Integrand transformiert sich zu:
$$ \frac{1}{x^2 + y^2 + z^2} = \frac{1}{r^2}. $$

**3. Aufstellen und Auswerten des Integrals**
Nach dem Substitutionssatz für mehrfache Integrale ergibt sich:
$$
\begin{aligned}
I &= \int_U \frac{1}{x^2 + y^2 + z^2} \, dx \, dy \, dz \\
  &= \int_0^{2\pi} \int_0^\pi \int_1^{\sqrt{2}} \frac{1}{r^2} \cdot r^2 \sin\vartheta \, dr \, d\vartheta \, d\varphi \\
  &= \int_0^{2\pi} \int_0^\pi \int_1^{\sqrt{2}} \sin\vartheta \, dr \, d\vartheta \, d\varphi.
\end{aligned}
$$
Da der Integrand und die Grenzen separabel sind, können wir das Integral in ein Produkt von drei eindimensionalen Integralen zerlegen:
$$
I = \left( \int_0^{2\pi} d\varphi \right) \cdot \left( \int_0^\pi \sin\vartheta \, d\vartheta \right) \cdot \left( \int_1^{\sqrt{2}} dr \right).
$$
Berechnung der einzelnen Faktoren:
1. $\displaystyle \int_0^{2\pi} d\varphi = 2\pi.$
2. $\displaystyle \int_0^\pi \sin\vartheta \, d\vartheta = \Big[ -\cos\vartheta \Big]_0^\pi = (-\cos\pi) - (-\cos 0) = 1 + 1 = 2.$
3. $\displaystyle \int_1^{\sqrt{2}} dr = \Big[ r \Big]_1^{\sqrt{2}} = \sqrt{2} - 1.$

**4. Endergebnis**
Multiplikation der Teilresultate liefert:
$$
I = 2\pi \cdot 2 \cdot (\sqrt{2} - 1) = 4\pi(\sqrt{2} - 1).
$$

Der Wert des Integrals beträgt somit $\boxed{4\pi(\sqrt{2} - 1)}$.