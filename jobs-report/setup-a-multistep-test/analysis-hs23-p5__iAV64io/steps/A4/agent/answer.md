```markdown
### Lösung des Anfangswertproblems \( y' + y = x^3 \), \( y(1) = 1 \)

Die gegebene Differentialgleichung ist eine lineare inhomogene Differentialgleichung erster Ordnung. Wir können sie in der Form

\[ y' + p(x) y = q(x) \]

schreiben, wobei \( p(x) = 1 \) und \( q(x) = x^3 \).

#### Integrationsfaktor

Der Integrationsfaktor \( \mu(x) \) ist gegeben durch:

\[ \mu(x) = e^{\int p(x) \, dx} = e^{\int 1 \, dx} = e^{x} \]

#### Lösung der Differentialgleichung

Die allgemeine Lösung der Differentialgleichung \( y' + p(x) y = q(x) \) ist gegeben durch:

\[ y(x) = \frac{1}{\mu(x)} \left( \int \mu(x) q(x) \, dx + C \right) \]

Einsetzen von \( \mu(x) = e^{x} \) und \( q(x) = x^3 \):

\[ y(x) = e^{-x} \left( \int e^{x} x^3 \, dx + C \right) \]

#### Berechnung des Integrals \( \int e^{x} x^3 \, dx \)

Wir verwenden partielle Integration:

\[ \int e^{x} x^3 \, dx = e^{x} x^3 - \int e^{x} 3x^2 \, dx \]

Wiederholte partielle Integration führt zu:

\[ \int e^{x} x^3 \, dx = e^{x} x^3 - 3 e^{x} x^2 + 6 e^{x} x - 6 e^{x} + C \]

#### Allgemeine Lösung

Einsetzen des Integrals in die allgemeine Lösung:

\[ y(x) = e^{-x} \left( e^{x} x^3 - 3 e^{x} x^2 + 6 e^{x} x - 6 e^{x} + C \right) = x^3 - 3x^2 + 6x - 6 + C e^{-x} \]

#### Bestimmung der Konstante \( C \) mit der Anfangsbedingung

Die Anfangsbedingung ist \( y(1) = 1 \). Einsetzen von \( x = 1 \) in die allgemeine Lösung:

\[ 1 = 1^3 - 3 \cdot 1^2 + 6 \cdot 1 - 6 + C e^{-1} \]
\[ 1 = 1 - 3 + 6 - 6 + C e^{-1} \]
\[ 1 = -2 + C e^{-1} \]
\[ C e^{-1} = 3 \]
\[ C = 3 e \]

#### Spezielle Lösung

Einsetzen von \( C = 3 e \) in die allgemeine Lösung:

\[ y(x) = x^3 - 3x^2 + 6x - 6 + 3 e e^{-x} = x^3 - 3x^2 + 6x - 6 + 3 e^{1 - x} \]

#### Fazit

Die Lösung des Anfangswertproblems \( y' + y = x^3 \), \( y(1) = 1 \) auf dem Intervall \( (0, \infty) \) ist gegeben durch:

\[ y(x) = x^3 - 3x^2 + 6x - 6 + 3 e^{1 - x} \]
```
