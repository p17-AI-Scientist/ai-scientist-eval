

Um das Wegintegral $\int_\gamma F(s) \cdot d\vec{s}$ zu berechnen, nutzen wir die in Aufgabe A2 gefundene Beziehung zwischen dem Vektorfeld $F$, einem konservativen Vektorfeld $H$ und einem einfachen Vektorfeld $G$.

**1. Zerlegung des Integrals**

Aus Aufgabe A2 wissen wir, dass das Vektorfeld $H = F + \lambda G$ konservativ ist, wenn $\lambda = 3$. Das bedeutet:
$$ F = H - 3G $$
Wegen der Linearität des Wegintegrals folgt:
$$ \int_\gamma F(s) \cdot d\vec{s} = \int_\gamma H(s) \cdot d\vec{s} - 3 \int_\gamma G(s) \cdot d\vec{s} $$

**2. Berechnung des Integrals über $H$**

Da $H$ auf dem einfach zusammenhängenden Gebiet $\mathbb{R}^3$ konservativ ist, ist das Wegintegral wegunabhängig und kann mit einem Potential berechnet werden. Aus Aufgabe A3 kennen wir das Potential $g$ für $H$:
$$ g(x, y, z) = xyz + 3yz + \log(z^2 + 1)\cos(x) $$
Es gilt:
$$ \int_\gamma H(s) \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)) $$

Wir berechnen zunächst die Start- und Endpunkte der Kurve $\gamma(t) = \left(\frac{\pi}{2}\cos(100\pi t), e^{-t^2}, e^{t^2}\right)$:

*   **Startpunkt bei $t=0$:**
    $$ x(0) = \frac{\pi}{2}\cos(0) = \frac{\pi}{2} $$
    $$ y(0) = e^0 = 1, \quad z(0) = e^0 = 1 $$
    $$ \gamma(0) = \left(\frac{\pi}{2}, 1, 1\right) $$

*   **Endpunkt bei $t=1$:**
    $$ x(1) = \frac{\pi}{2}\cos(100\pi) = \frac{\pi}{2} \cdot 1 = \frac{\pi}{2} \quad (\text{da } 100\pi \text{ ein Vielfaches von } 2\pi) $$
    $$ y(1) = e^{-1} = \frac{1}{e}, \quad z(1) = e^1 = e $$
    $$ \gamma(1) = \left(\frac{\pi}{2}, \frac{1}{e}, e\right) $$

Nun setzen wir diese Punkte in das Potential $g$ ein:

*   Für $\gamma(0) = (\frac{\pi}{2}, 1, 1)$:
    $$ g(\gamma(0)) = \left(\frac{\pi}{2}\right)(1)(1) + 3(1)(1) + \log(1^2+1)\cos\left(\frac{\pi}{2}\right) = \frac{\pi}{2} + 3 + 0 = \frac{\pi}{2} + 3 $$

*   Für $\gamma(1) = (\frac{\pi}{2}, \frac{1}{e}, e)$:
    $$ g(\gamma(1)) = \left(\frac{\pi}{2}\right)\left(\frac{1}{e}\right)(e) + 3\left(\frac{1}{e}\right)(e) + \log(e^2+1)\cos\left(\frac{\pi}{2}\right) = \frac{\pi}{2} + 3 + 0 = \frac{\pi}{2} + 3 $$

Das Integral über $H$ ist somit:
$$ \int_\gamma H(s) \cdot d\vec{s} = \left(\frac{\pi}{2} + 3\right) - \left(\frac{\pi}{2} + 3\right) = 0 $$

**3. Berechnung des Integrals über $G$**

Das Vektorfeld ist $G(x, y, z) = (0, z, 0)$. Wir berechnen das Integral direkt über die Parameterdarstellung von $\gamma$:
$$ \int_\gamma G(s) \cdot d\vec{s} = \int_0^1 G(\gamma(t)) \cdot \gamma'(t) \, dt $$

Es ist $\gamma(t) = (x(t), y(t), z(t))$ mit $y(t) = e^{-t^2}$ und $z(t) = e^{t^2}$.
Daraus folgt für die Ableitungen:
$$ y'(t) = -2t e^{-t^2} $$
Das Vektorfeld entlang der Kurve ist $G(\gamma(t)) = (0, z(t), 0) = (0, e^{t^2}, 0)$.

Das Skalarprodukt im Integranden lautet:
$$ G(\gamma(t)) \cdot \gamma'(t) = 0 \cdot x'(t) + z(t) \cdot y'(t) + 0 \cdot z'(t) = e^{t^2} \cdot (-2t e^{-t^2}) = -2t $$

Das Integral berechnet sich zu:
$$ \int_0^1 -2t \, dt = \left[ -t^2 \right]_0^1 = -1 - 0 = -1 $$

**4. Gesamtergebnis**

Setzen wir die Ergebnisse in die Zerlegung ein:
$$ \int_\gamma F(s) \cdot d\vec{s} = 0 - 3 \cdot (-1) = 3 $$

Der Wert des Wegintegrals ist **3**.