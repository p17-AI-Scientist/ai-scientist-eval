```markdown
### Lösung der Differentialgleichung \( y' + x^\alpha y = 0 \)

Die gegebene Differentialgleichung ist eine lineare homogene Differentialgleichung erster Ordnung. Wir können sie in der Form

\[ y' + p(x) y = 0 \]

schreiben, wobei \( p(x) = x^\alpha \).

#### Integrationsfaktor

Der Integrationsfaktor \( \mu(x) \) ist gegeben durch:

\[ \mu(x) = e^{\int p(x) \, dx} = e^{\int x^\alpha \, dx} \]

Wir berechnen das Integral:

\[ \int x^\alpha \, dx = \frac{x^{\alpha + 1}}{\alpha + 1} + C \quad \text{für} \quad \alpha \neq -1 \]

Somit ist der Integrationsfaktor:

\[ \mu(x) = e^{\frac{x^{\alpha + 1}}{\alpha + 1}} \quad \text{für} \quad \alpha \neq -1 \]

Für \( \alpha = -1 \) wird die Differentialgleichung zu:

\[ y' - \frac{1}{x} y = 0 \]

Der Integrationsfaktor ist in diesem Fall:

\[ \mu(x) = e^{-\int \frac{1}{x} \, dx} = e^{-\ln x} = \frac{1}{x} \]

#### Lösung der Differentialgleichung

Die allgemeine Lösung der Differentialgleichung \( y' + p(x) y = 0 \) ist gegeben durch:

\[ y(x) = C \cdot e^{-\int p(x) \, dx} \]

Für \( \alpha \neq -1 \):

\[ y(x) = C \cdot e^{-\frac{x^{\alpha + 1}}{\alpha + 1}} \]

Für \( \alpha = -1 \):

\[ y(x) = C \cdot e^{\ln x} = C \cdot x \]

#### Zusammenfassung

Die reellwertigen Lösungen der Differentialgleichung \( y' + x^\alpha y = 0 \) auf dem Intervall \( (0, \infty) \) sind:

- Für \( \alpha \neq -1 \):

  \[ y(x) = C \cdot e^{-\frac{x^{\alpha + 1}}{\alpha + 1}} \]

- Für \( \alpha = -1 \):

  \[ y(x) = C \cdot x \]

wobei \( C \) eine beliebige reelle Konstante ist.
```
