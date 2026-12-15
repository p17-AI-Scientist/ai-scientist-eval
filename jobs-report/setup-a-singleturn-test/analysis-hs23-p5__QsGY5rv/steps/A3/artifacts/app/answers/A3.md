## Lösung der Differentialgleichung \( y' + \frac{y}{x} = \sin(x) \)

Wir betrachten die lineare Differentialgleichung erster Ordnung:

\[ y' + \frac{y}{x} = \sin(x) \]

### 1. Bestimmung des Integralfaktors

Der Integralfaktor \( \mu(x) \) ist gegeben durch:

\[ \mu(x) = e^{\int \frac{1}{x} \, dx} = e^{\ln|x|} = x \]

### 2. Multiplikation mit dem Integralfaktor

Multiplikation der Differentialgleichung mit \( \mu(x) = x \) ergibt:

\[ x y' + y = x \sin(x) \]

Die linke Seite kann als Ableitung geschrieben werden:

\[ \frac{d}{dx}(x y) = x \sin(x) \]

### 3. Integration

Integration beider Seiten ergibt:

\[ x y = \int x \sin(x) \, dx \]

Die Integration von \( \int x \sin(x) \, dx \) erfolgt durch partielle Integration:

\[ \int x \sin(x) \, dx = -x \cos(x) + \int \cos(x) \, dx = -x \cos(x) + \sin(x) + C \]

Dabei ist \( C \) die Integrationskonstante.

### 4. Lösung der Differentialgleichung

Auflösen nach \( y \) ergibt:

\[ y = \frac{-x \cos(x) + \sin(x) + C}{x} = -\cos(x) + \frac{\sin(x)}{x} + \frac{C}{x} \]

### 5. Bestimmung der beschränkten Lösungen

Eine Lösung \( y \) ist genau dann beschränkt, wenn der Term \( \frac{C}{x} \) verschwindet, da \( \frac{\sin(x)}{x} \) und \( \cos(x) \) beschränkt sind. Dies ist der Fall, wenn \( C = 0 \).

### Endgültige Lösung

Die allgemeine Lösung der Differentialgleichung lautet:

\[ y(x) = -\cos(x) + \frac{\sin(x)}{x} + \frac{C}{x} \]

Die beschränkten Lösungen sind gegeben durch:

\[ y(x) = -\cos(x) + \frac{\sin(x)}{x} \]

### Zusammenfassung

- **Allgemeine Lösung:**
  \[
  y(x) = -\cos(x) + \frac{\sin(x)}{x} + \frac{C}{x}
  \]

- **Beschränkte Lösungen:**
  \[
  y(x) = -\cos(x) + \frac{\sin(x)}{x}
  \]
