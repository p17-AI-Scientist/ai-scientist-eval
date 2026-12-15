```markdown
### Lösung der Differentialgleichung \( y' + x^\alpha y = 0 \)

Wir betrachten die Differentialgleichung
\[ y' + x^\alpha y = 0 \]
mit \( x \in (0, \infty) \) und \( \alpha \in \mathbb{R} \).

#### Schritt 1: Umformung in eine separable Differentialgleichung
Die gegebene Differentialgleichung kann durch Trennung der Variablen gelöst werden. Wir schreiben die Gleichung um zu:
\[ \frac{dy}{dx} = -x^\alpha y \]
\[ \frac{dy}{y} = -x^\alpha \, dx \]

#### Schritt 2: Integration
Integrieren wir beide Seiten:
\[ \int \frac{1}{y} \, dy = -\int x^\alpha \, dx \]
\[ \ln|y| = -\frac{x^{\alpha + 1}}{\alpha + 1} + C \]
wobei \( C \) die Integrationskonstante ist.

#### Schritt 3: Auflösen nach \( y \)
Exponentiieren wir beide Seiten, um \( y \) zu isolieren:
\[ |y| = e^{-\frac{x^{\alpha + 1}}{\alpha + 1} + C} = e^C \cdot e^{-\frac{x^{\alpha + 1}}{\alpha + 1}} \]
\[ y = \pm e^C \cdot e^{-\frac{x^{\alpha + 1}}{\alpha + 1}} \]

Wir definieren \( C' = \pm e^C \), was eine beliebige reelle Konstante ist. Somit erhalten wir:
\[ y = C' \cdot e^{-\frac{x^{\alpha + 1}}{\alpha + 1}} \]

#### Schritt 4: Spezialfall \( \alpha = -1 \)
Für \( \alpha = -1 \) ist die Integration nicht direkt anwendbar, da der Exponent im Nenner null wird. Wir betrachten daher diesen Fall separat:
\[ y' - \frac{1}{x} y = 0 \]
\[ \frac{dy}{dx} = \frac{1}{x} y \]
\[ \frac{dy}{y} = \frac{1}{x} \, dx \]
\[ \int \frac{1}{y} \, dy = \int \frac{1}{x} \, dx \]
\[ \ln|y| = \ln|x| + C \]
\[ y = C'' \cdot x \]
wobei \( C'' = \pm e^C \) eine beliebige reelle Konstante ist.

#### Zusammenfassung der Lösungen
- Für \( \alpha \neq -1 \):
  \[ y(x) = C \cdot e^{-\frac{x^{\alpha + 1}}{\alpha + 1}} \]
  wobei \( C \in \mathbb{R} \) eine beliebige Konstante ist.

- Für \( \alpha = -1 \):
  \[ y(x) = C \cdot x \]
  wobei \( C \in \mathbb{R} \) eine beliebige Konstante ist.
```
