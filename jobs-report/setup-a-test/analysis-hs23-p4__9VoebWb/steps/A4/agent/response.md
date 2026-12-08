

```markdown
Um das Wegintegral $\int_\gamma F(s) \cdot d\vec{s}$ zu berechnen, nutzen wir die Ergebnisse der vorherigen Teilaufgaben. Dort wurde gezeigt, dass das Vektorfeld $H = F + \lambda G$ mit $\lambda = 3$ konservativ ist. Es gilt also die Zerlegung
$$ F = H - 3G. $$
Wegen der Linearität des Wegintegrals erhalten wir
$$ \int_\gamma F \cdot d\vec{s} = \int_\gamma H \cdot d\vec{s} - 3 \int_\gamma G \cdot d\vec{s}. $$

**1. Berechnung von $\int_\gamma H \cdot d\vec{s}$:**
Da $H = \nabla g$ mit dem Potential $g(x, y, z) = xyz + 3yz + \cos(x)\log(z^2 + 1)$ konservativ ist, folgt nach dem Hauptsatz für Kurvenintegrale:
$$ \int_\gamma H \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)). $$
Die Randpunkte der gegebenen Kurve $\gamma(t) = \left(\frac{\pi}{2}\cos(100\pi t), e^{-t^2}, e^{t^2}\right)$ für $t \in [0, 1]$ sind:
$$ \gamma(0) = \left(\frac{\pi}{2}, 1, 1\right), \quad \gamma(1) = \left(\frac{\pi}{2}, e^{-1}, e\right). $$
Einsetzen in das Potential $g$ ergibt:
$$ g(\gamma(0)) = \frac{\pi}{2} \cdot 1 \cdot 1 + 3 \cdot 1 \cdot 1 + \cos\left(\frac{\pi}{2}\right)\log(1^2 + 1) = \frac{\pi}{2} + 3, $$
$$ g(\gamma(1)) = \frac{\pi}{2} \cdot e^{-1} \cdot e + 3 \cdot e^{-1} \cdot e + \cos\left(\frac{\pi}{2}\right)\log(e^2 + 1) = \frac{\pi}{2} + 3. $$
Damit ist $\int_\gamma H \cdot d\vec{s} = 0$.

**2. Berechnung von $\int_\gamma G \cdot d\vec{s}$:**
Das Vektorfeld ist $G(x, y, z) = (0, z, 0)^\top$. Es gilt:
$$ G(\gamma(t)) = \begin{pmatrix} 0 \\ e^{t^2} \\ 0 \end{pmatrix}, \quad \gamma'(t) = \begin{pmatrix} -25\pi^2\sin(100\pi t) \\ -2te^{-t^2} \\ 2te^{t^2} \end{pmatrix}. $$
Das Skalarprodukt entlang der Kurve vereinfacht sich zu:
$$ G(\gamma(t)) \cdot \gamma'(t) = e^{t^2} \cdot (-2te^{-t^2}) = -2t. $$
Das zugehörige Integral berechnet sich zu:
$$ \int_\gamma G \cdot d\vec{s} = \int_0^1 (-2t) \, dt = \left[ -t^2 \right]_0^1 = -1. $$

**3. Endergebnis:**
Zusammengesetzt ergibt sich für das gesuchte Integral:
$$ \int_\gamma F \cdot d\vec{s} = 0 - 3(-1) = 3. $$
```