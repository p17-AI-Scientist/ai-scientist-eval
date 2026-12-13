```markdown
### Lösung der Differentialgleichung \( y' + \frac{y}{x} = \sin(x) \)

Die gegebene Differentialgleichung ist eine lineare inhomogene Differentialgleichung erster Ordnung. Wir können sie in der Form

\[ y' + p(x) y = q(x) \]

schreiben, wobei \( p(x) = \frac{1}{x} \) und \( q(x) = \sin(x) \).

#### Integrationsfaktor

Der Integrationsfaktor \( \mu(x) \) ist gegeben durch:

\[ \mu(x) = e^{\int p(x) \, dx} = e^{\int \frac{1}{x} \, dx} = e^{\ln x} = x \]

#### Lösung der Differentialgleichung

Die allgemeine Lösung der Differentialgleichung \( y' + p(x) y = q(x) \) ist gegeben durch:

\[ y(x) = \frac{1}{\mu(x)} \left( \int \mu(x) q(x) \, dx + C \right) \]

Einsetzen von \( \mu(x) = x \) und \( q(x) = \sin(x) \):

\[ y(x) = \frac{1}{x} \left( \int x \sin(x) \, dx + C \right) \]

#### Berechnung des Integrals \( \int x \sin(x) \, dx \)

Wir verwenden partielle Integration:

\[ \int x \sin(x) \, dx = -x \cos(x) + \int \cos(x) \, dx = -x \cos(x) + \sin(x) + C \]

#### Allgemeine Lösung

Einsetzen des Integrals in die allgemeine Lösung:

\[ y(x) = \frac{1}{x} \left( -x \cos(x) + \sin(x) + C \right) = -\cos(x) + \frac{\sin(x)}{x} + \frac{C}{x} \]

#### Beschränkte Lösungen

Wir betrachten das Verhalten der Lösung für \( x \to \infty \):

1. **Term \( -\cos(x) \):**
   Dieser Term ist beschränkt, da \( \cos(x) \) beschränkt ist.

2. **Term \( \frac{\sin(x)}{x} \):**
   Dieser Term geht gegen 0, da \( \sin(x) \) beschränkt ist und \( x \to \infty \).

3. **Term \( \frac{C}{x} \):**
   Dieser Term geht gegen 0 für \( x \to \infty \), unabhängig vom Wert von \( C \).

Die Lösung \( y(x) = -\cos(x) + \frac{\sin(x)}{x} + \frac{C}{x} \) ist also beschränkt, da alle Terme beschränkt sind.

#### Fazit

Die Lösungen der Differentialgleichung \( y' + \frac{y}{x} = \sin(x) \) auf dem Intervall \( (0, \infty) \) sind gegeben durch:

\[ y(x) = -\cos(x) + \frac{\sin(x)}{x} + \frac{C}{x} \]

wobei \( C \) eine beliebige reelle Konstante ist. Alle diese Lösungen sind beschränkt.
```
