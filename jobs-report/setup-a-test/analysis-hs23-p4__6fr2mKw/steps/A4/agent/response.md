

Um das Wegintegral $\int_\gamma F(s) \cdot d\vec{s}$ zu berechnen, nutzen wir die Ergebnisse aus den vorangegangenen Teilaufgaben.

Es sei $G: \mathbb{R}^3 \to \mathbb{R}^3$ das Vektorfeld $G(x, y, z) = (0, z, 0)$. Wie in Aufgabe A2 hergeleitet, ist das Vektorfeld $H = F + 3G$ konservativ. Daraus folgt für das gesuchte Vektorfeld $F$:
$$F = H - 3G.$$

Aufgrund der Linearität des Wegintegrals lässt sich das Integral zerlegen in:
$$\int_\gamma F \cdot d\vec{s} = \int_\gamma H \cdot d\vec{s} - 3 \int_\gamma G \cdot d\vec{s}.$$

Wir berechnen nun die beiden Integrale getrennt.

### 1. Berechnung von $\int_\gamma H \cdot d\vec{s}$

Da $H$ konservativ ist, hängt das Integral nur von den Endpunkten des Weges $\gamma$ ab. Aus Aufgabe A3 kennen wir ein Potential $g: \mathbb{R}^3 \to \mathbb{R}$ für $H$:
$$g(x, y, z) = xyz + 3yz + \cos(x)\log(z^2 + 1).$$

Der Weg ist gegeben durch $\gamma(t) = \left(\frac{\pi}{2} \cos(100\pi t), \, e^{-t^2}, \, e^{t^2}\right)$ für $t \in [0, 1]$. Wir bestimmen die Anfangs- und Endpunkte:
*   **Startpunkt** ($t=0$):
    $$\gamma(0) = \left(\frac{\pi}{2} \cos(0), \, e^0, \, e^0\right) = \left(\frac{\pi}{2}, \, 1, \, 1\right).$$
*   **Endpunkt** ($t=1$):
    $$\gamma(1) = \left(\frac{\pi}{2} \cos(100\pi), \, e^{-1}, \, e^1\right) = \left(\frac{\pi}{2}, \, e^{-1}, \, e\right).$$

Nach dem Hauptsatz der Differential- und Integralrechnung für Kurvenintegrale gilt:
$$\int_\gamma H \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)).$$

Einsetzen der Punkte in das Potential $g$ (unter Verwendung von $\cos(\frac{\pi}{2}) = 0$):
$$g(\gamma(0)) = g\left(\frac{\pi}{2}, 1, 1\right) = \frac{\pi}{2} \cdot 1 \cdot 1 + 3 \cdot 1 \cdot 1 + 0 = \frac{\pi}{2} + 3.$$
$$g(\gamma(1)) = g\left(\frac{\pi}{2}, e^{-1}, e\right) = \frac{\pi}{2} \cdot e^{-1} \cdot e + 3 \cdot e^{-1} \cdot e + 0 = \frac{\pi}{2} + 3.$$

Damit ergibt sich:
$$\int_\gamma H \cdot d\vec{s} = \left(\frac{\pi}{2} + 3\right) - \left(\frac{\pi}{2} + 3\right) = 0.$$

### 2. Berechnung von $\int_\gamma G \cdot d\vec{s}$

Für das Vektorfeld $G(x, y, z) = (0, z, 0)$ berechnen wir das Integral direkt über die Definition:
$$\int_\gamma G \cdot d\vec{s} = \int_0^1 G(\gamma(t)) \cdot \gamma'(t) \, dt.$$

Wir bestimmen die Ableitung $\gamma'(t)$ und den Wert von $G$ entlang des Weges:
$$\gamma'(t) = \left(-50\pi \sin(100\pi t), \, -2t e^{-t^2}, \, 2t e^{t^2}\right).$$
$$G(\gamma(t)) = \left(0, \, e^{t^2}, \, 0\right).$$

Das Skalarprodukt im Integral ist:
$$G(\gamma(t)) \cdot \gamma'(t) = 0 \cdot (\dots) + e^{t^2} \cdot (-2t e^{-t^2}) + 0 \cdot (\dots) = -2t.$$

Die Integration liefert:
$$\int_\gamma G \cdot d\vec{s} = \int_0^1 -2t \, dt = \left[ -t^2 \right]_0^1 = -1.$$

### 3. Endergebnis

Zusammengefasst erhalten wir für das gesuchte Wegintegral:
$$\int_\gamma F \cdot d\vec{s} = 0 - 3(-1) = 3.$$

Das Ergebnis ist also:
$$3$$