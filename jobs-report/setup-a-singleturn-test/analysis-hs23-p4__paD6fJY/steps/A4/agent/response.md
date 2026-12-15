

Zur Berechnung des Wegintegrals nutzen wir die Ergebnisse der vorherigen Teilaufgaben. Aus Aufgabe A2 wissen wir, dass das Vektorfeld $H = F + 3G$ konservativ ist. Daraus folgt für das Vektorfeld $F$ die Zerlegung:
$$F = H - 3G.$$
Aufgrund der Linearität des Wegintegrals lässt sich das gesuchte Integral aufspalten in:
$$\int_\gamma F \cdot d\vec{s} = \int_\gamma H \cdot d\vec{s} - 3 \int_\gamma G \cdot d\vec{s}.$$
Wir berechnen die beiden Terme separat.

**1. Berechnung von $\int_\gamma H \cdot d\vec{s}$**
Aus Aufgabe A3 kennen wir ein Potential $g: \mathbb{R}^3 \to \mathbb{R}$ für das konservative Feld $H$:
$$g(x, y, z) = xyz + 3yz + \log(z^2 + 1)\cos(x).$$
Nach dem Hauptsatz der Kurvenintegralrechnung für konservative Felder gilt:
$$\int_\gamma H \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)).$$
Wir bestimmen die Endpunkte des Weges $\gamma(t) = \left(\frac{\pi}{2}\cos(100\pi t), e^{-t^2}, e^{t^2}\right)$:
*   Für $t=0$: $\gamma(0) = \left(\frac{\pi}{2}, 1, 1\right)$.
*   Für $t=1$: Da $\cos(100\pi) = 1$, ist $\gamma(1) = \left(\frac{\pi}{2}, e^{-1}, e\right)$.

Nun werten wir das Potential an diesen Stellen aus:
$$g(\gamma(1)) = \left(\frac{\pi}{2}\right)(e^{-1})(e) + 3(e^{-1})(e) + \log(e^2 + 1)\cos\left(\frac{\pi}{2}\right) = \frac{\pi}{2} + 3 + 0 = \frac{\pi}{2} + 3,$$
$$g(\gamma(0)) = \left(\frac{\pi}{2}\right)(1)(1) + 3(1)(1) + \log(1^2 + 1)\cos\left(\frac{\pi}{2}\right) = \frac{\pi}{2} + 3 + 0 = \frac{\pi}{2} + 3.$$
Somit entfällt der Beitrag des konservativen Teils:
$$\int_\gamma H \cdot d\vec{s} = \left(\frac{\pi}{2} + 3\right) - \left(\frac{\pi}{2} + 3\right) = 0.$$

**2. Berechnung von $\int_\gamma G \cdot d\vec{s}$**
Für das zweite Integral nutzen wir die direkte Parametrisierung. Es gilt $G(x, y, z) = (0, z, 0)$. Entlang des Weges ist:
$$G(\gamma(t)) = (0, e^{t^2}, 0).$$
Die Ableitung des Weges ist:
$$\gamma'(t) = \left(-50\pi \sin(100\pi t), -2t e^{-t^2}, 2t e^{t^2}\right).$$
Der Integrand ergibt sich durch das Skalarprodukt:
$$G(\gamma(t)) \cdot \gamma'(t) = 0 \cdot (-50\pi \sin(100\pi t)) + e^{t^2} \cdot (-2t e^{-t^2}) + 0 \cdot (2t e^{t^2}) = -2t.$$
Das Integral berechnet sich zu:
$$\int_\gamma G \cdot d\vec{s} = \int_0^1 -2t \, dt = \left[ -t^2 \right]_0^1 = -1.$$

**3. Endergebnis**
Setzen wir die beiden Teile zusammen, erhalten wir:
$$\int_\gamma F \cdot d\vec{s} = 0 - 3(-1) = 3.$$

\boxed{3}