

```markdown
Um alle reellwertigen Lösungen $y: (0, \infty) \to \mathbb{R}$ der Differentialgleichung
$$ y' + x^\alpha y = 0 $$
zu bestimmen, betrachten wir diese als eine lineare gewöhnliche Differentialgleichung erster Ordnung. Da die Koeffizientenfunktion $p(x) = x^\alpha$ auf dem offenen Intervall $(0, \infty)$ für jedes $\alpha \in \mathbb{R}$ stetig ist, garantiert der Existenz- und Eindeutigkeitssatz für lineare DGLn, dass die nachfolgend hergeleiteten allgemeinen Lösungen alle möglichen Lösungen auf diesem Intervall sind.

Wir lösen die Gleichung durch Trennung der Variablen (oder äquivalent durch Bestimmung des Integrationsfaktors) und unterscheiden dabei zwei Fälle für den Parameter $\alpha$.

### Fall 1: $\alpha \neq -1$

Wir schreiben die Differentialgleichung um als:
$$ \frac{dy}{dx} = -x^\alpha y $$
Für $y \not\equiv 0$ können wir die Variablen trennen:
$$ \frac{1}{y} \, dy = -x^\alpha \, dx $$
Integration beider Seiten liefert:
$$ \int \frac{1}{y} \, dy = \int -x^\alpha \, dx $$
$$ \ln|y| = -\frac{x^{\alpha+1}}{\alpha+1} + C_1, \quad C_1 \in \mathbb{R} $$
Durch Exponentiation erhalten wir:
$$ |y(x)| = e^{C_1} e^{-\frac{x^{\alpha+1}}{\alpha+1}} $$
$$ y(x) = \pm e^{C_1} e^{-\frac{x^{\alpha+1}}{\alpha+1}} $$
Setzen wir $C = \pm e^{C_1}$ und berücksichtigen zusätzlich die offensichtlich triviale Lösung $y(x) \equiv 0$ (welche durch $C=0$ abgedeckt wird), so ergibt sich die allgemeine Lösung:
$$ y(x) = C \exp\left( -\frac{x^{\alpha+1}}{\alpha+1} \right), \quad C \in \mathbb{R} $$

*(Alternativ lässt sich dies mit dem Integrationsfaktor $I(x) = \exp\left(\int x^\alpha \, dx\right) = \exp\left(\frac{x^{\alpha+1}}{\alpha+1}\right)$ herleiten, wodurch die DGL zu $(y \cdot I(x))' = 0$ wird und nach Integration sofort $y(x) = C \cdot I(x)^{-1}$ ergibt.)*

### Fall 2: $\alpha = -1$

Für $\alpha = -1$ lautet die Differentialgleichung:
$$ y' + \frac{1}{x} y = 0 $$
Trennung der Variablen ergibt:
$$ \frac{1}{y} \, dy = -\frac{1}{x} \, dx $$
Integration liefert (da auf dem Definitionsbereich $x > 0$ gilt, ist $\int \frac{1}{x} \, dx = \ln x$):
$$ \ln|y| = -\ln x + C_1 = \ln(x^{-1}) + C_1 $$
Exponentiation und Einführung der neuen Konstanten $C = \pm e^{C_1} \in \mathbb{R}$ ergibt:
$$ y(x) = \frac{C}{x}, \quad C \in \mathbb{R} $$
Auch hier deckt $C=0$ die triviale Lösung ab.

### Ergebnis

Die Menge aller reellwertigen Lösungen auf $(0, \infty)$ hängt wie folgt vom Parameter $\alpha$ ab:

- Für $\alpha \neq -1$:
  $$ y(x) = C e^{-\frac{x^{\alpha+1}}{\alpha+1}} \quad \text{mit } C \in \mathbb{R} $$
- Für $\alpha = -1$:
  $$ y(x) = \frac{C}{x} \quad \text{mit } C \in \mathbb{R} $$
```