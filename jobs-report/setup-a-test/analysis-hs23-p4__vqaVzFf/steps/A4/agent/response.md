

Um das Wegintegral $\int_\gamma F(s) \cdot d\vec{s}$ effizient zu berechnen, nutzen wir die Zerlegung aus den vorherigen Teilen. Nach Aufgabe A2 gilt für $\lambda = 3$, dass $H = F + 3G$ ein konservatives Vektorfeld ist. Damit lässt sich $F$ schreiben als $F = H - 3G$. Aufgrund der Linearität des Wegintegrals folgt:
$$
\int_\gamma F \cdot d\vec{s} = \int_\gamma H \cdot d\vec{s} - 3 \int_\gamma G \cdot d\vec{s}.
$$

**1. Berechnung von $\int_\gamma H \cdot d\vec{s}$**
Da $H$ konservativ ist und nach Aufgabe A3 das Potential
$$g(x,y,z) = xyz + 3yz + \cos(x)\log(z^2 + 1)$$
besitzt, können wir den Hauptsatz der Integralrechnung für Kurvenintegrale anwenden:
$$
\int_\gamma H \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)).
$$
Die Endpunkte der Parametrisierung $\gamma(t) = \left(\frac{\pi}{2}\cos(100\pi t), e^{-t^2}, e^{t^2}\right)$ sind:
$$
\gamma(0) = \left(\frac{\pi}{2}\cos(0), e^0, e^0\right) = \left(\frac{\pi}{2}, 1, 1\right),
$$
$$
\gamma(1) = \left(\frac{\pi}{2}\cos(100\pi), e^{-1}, e^1\right) = \left(\frac{\pi}{2}, e^{-1}, e\right).
$$
Wir setzen diese in $g$ ein. Beachten Sie, dass $\cos(\frac{\pi}{2}) = 0$ ist:
$$
g(\gamma(0)) = \frac{\pi}{2}\cdot 1\cdot 1 + 3\cdot 1\cdot 1 + \cos\left(\frac{\pi}{2}\right)\log(1^2+1) = \frac{\pi}{2} + 3 + 0 = \frac{\pi}{2} + 3,
$$
$$
g(\gamma(1)) = \frac{\pi}{2}\cdot e^{-1}\cdot e + 3\cdot e^{-1}\cdot e + \cos\left(\frac{\pi}{2}\right)\log(e^2+1) = \frac{\pi}{2} + 3 + 0 = \frac{\pi}{2} + 3.
$$
Damit ist:
$$
\int_\gamma H \cdot d\vec{s} = \left(\frac{\pi}{2} + 3\right) - \left(\frac{\pi}{2} + 3\right) = 0.
$$

**2. Berechnung von $\int_\gamma G \cdot d\vec{s}$**
Das Vektorfeld ist $G(x,y,z) = (0, z, 0)$. Wir berechnen das Integral durch direkte Parameterisierung. Zuerst bestimmen wir die Ableitung $\gamma'(t)$:
$$
\gamma'(t) = \left(-50\pi \sin(100\pi t), -2t e^{-t^2}, 2t e^{t^2}\right).
$$
Einsetzen in $G$ liefert $G(\gamma(t)) = (0, e^{t^2}, 0)$. Das Skalarprodukt ist:
$$
G(\gamma(t)) \cdot \gamma'(t) = 0 \cdot (\dots) + e^{t^2} \cdot (-2t e^{-t^2}) + 0 \cdot (\dots) = -2t.
$$
Das Wegintegral ergibt sich somit zu:
$$
\int_\gamma G \cdot d\vec{s} = \int_0^1 -2t \, dt = \left[-t^2\right]_0^1 = -1.
$$

**3. Zusammenfassung**
Einsetzen der Ergebnisse in die Zerlegung von $F$ liefert:
$$
\int_\gamma F \cdot d\vec{s} = 0 - 3 \cdot (-1) = 3.
$$

Das gesuchte Wegintegral hat den Wert $\mathbf{3}$.