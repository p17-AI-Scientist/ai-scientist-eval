```markdown
### Beschränkte nicht-triviale Lösungen der Differentialgleichung \( y' + x^\alpha y = 0 \)

Wir suchen die Werte von \( \alpha \), für die es eine beschränkte nicht-triviale Lösung \( y: (0, \infty) \to \mathbb{R} \) der Differentialgleichung gibt.

#### Analyse der Lösung

Die allgemeine Lösung der Differentialgleichung ist:

- Für \( \alpha \neq -1 \):

  \[ y(x) = C \cdot e^{-\frac{x^{\alpha + 1}}{\alpha + 1}} \]

- Für \( \alpha = -1 \):

  \[ y(x) = C \cdot x \]

#### Fall \( \alpha = -1 \)

Für \( \alpha = -1 \) ist die Lösung \( y(x) = C \cdot x \). Diese Lösung ist nicht beschränkt auf \( (0, \infty) \), da \( y(x) \to \infty \) für \( x \to \infty \).

#### Fall \( \alpha \neq -1 \)

Die Lösung \( y(x) = C \cdot e^{-\frac{x^{\alpha + 1}}{\alpha + 1}} \) ist beschränkt, wenn der Exponent \( -\frac{x^{\alpha + 1}}{\alpha + 1} \) beschränkt ist.

Betrachten wir das Verhalten von \( y(x) \) für \( x \to \infty \):

1. **Fall \( \alpha + 1 > 0 \) (d.h. \( \alpha > -1 \)):**

   Der Exponent \( -\frac{x^{\alpha + 1}}{\alpha + 1} \to -\infty \) für \( x \to \infty \). Daher geht \( y(x) \to 0 \), und die Lösung ist beschränkt.

2. **Fall \( \alpha + 1 < 0 \) (d.h. \( \alpha < -1 \)):**

   Der Exponent \( -\frac{x^{\alpha + 1}}{\alpha + 1} \to +\infty \) für \( x \to \infty \), da \( x^{\alpha + 1} \to 0 \) und \( \alpha + 1 \) negativ ist. Daher geht \( y(x) \to \infty \), und die Lösung ist nicht beschränkt.

3. **Fall \( \alpha + 1 = 0 \) (d.h. \( \alpha = -1 \)):**

   Dieser Fall wurde bereits behandelt und führt zu einer unbeschränkten Lösung.

#### Fazit

Die einzige Lösung, die beschränkt ist, ist die triviale Lösung \( y(x) = 0 \). Für \( \alpha > -1 \) gibt es keine nicht-triviale beschränkte Lösung, da die Lösung gegen 0 geht, aber nicht konstant ist. Für \( \alpha \leq -1 \) gibt es keine beschränkten Lösungen.

Es gibt also keine reellen Werte von \( \alpha \), für die es eine beschränkte nicht-triviale Lösung gibt.
```
