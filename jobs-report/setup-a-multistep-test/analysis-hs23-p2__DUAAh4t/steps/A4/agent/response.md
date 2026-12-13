

### Berechnung des Flächeninhalts der Schnittmenge $A \cap B$

Die Menge $B$ ist das Rechteck $[0, e] \times [-e, e]$. Die Schnittmenge $A \cap B$ besteht aus allen Punkten $(x, y) \in B$, die zusätzlich die Bedingung $xy \leq 1$ erfüllen. Da für $(x, y) \in B$ stets $x \geq 0$ gilt, betrachten wir zwei Fälle:

1.  **Fall $x = 0$**: Die Bedingung $0 \cdot y \leq 1$ ist für alle $y \in [-e, e]$ erfüllt. Der Beitrag zur Fläche an der Linie $x = 0$ ist 0.
2.  **Fall $x > 0$**: Die Ungleichung $xy \leq 1$ ist äquivalent zu $y \leq \frac{1}{x}$. Kombiniert mit der Nebenbedingung $y \in [-e, e]$ aus der Menge $B$ bedeutet dies für die $y$-Koordinate:
    $$ -e \leq y \leq \min\left(e, \frac{1}{x}\right). $$

Der Flächeninhalt $Fl(A \cap B)$ lässt sich somit durch ein Integral über die Länge der vertikalen Strecken in $A \cap B$ berechnen:
$$ Fl(A \cap B) = \int_0^e \left( \min\left(e, \frac{1}{x}\right) - (-e) \right) \, dx = \int_0^e \left( e + \min\left(e, \frac{1}{x}\right) \right) \, dx. $$

Um das Integral auszuwerten, teilen wir den Integrationsbereich $[0, e]$ an der Stelle auf, an der sich $\min(e, 1/x)$ ändert, also dort, wo $1/x = e \iff x = 1/e$. Wir erhalten:
$$ Fl(A \cap B) = \int_0^{1/e} (e + e) \, dx + \int_{1/e}^e \left(e + \frac{1}{x}\right) \, dx. $$

Nun berechnen wir die beiden Integrale einzeln:

**Erstes Integral ($0 \leq x \leq 1/e$):**
Hier ist $\frac{1}{x} \geq e$, somit ist $\min(e, 1/x) = e$.
$$ \int_0^{1/e} 2e \, dx = 2e \cdot [x]_0^{1/e} = 2e \cdot \frac{1}{e} = 2. $$

**Zweites Integral ($1/e \leq x \leq e$):**
Hier ist $\frac{1}{x} \leq e$, somit ist $\min(e, 1/x) = 1/x$.
$$ \int_{1/e}^e \left(e + \frac{1}{x}\right) \, dx = \left[ ex + \ln(x) \right]_{1/e}^e. $$
Einsetzen der Integrationsgrenzen ergibt:
$$ \left( e \cdot e + \ln(e) \right) - \left( e \cdot \frac{1}{e} + \ln\left(\frac{1}{e}\right) \right) = (e^2 + 1) - (1 - 1) = e^2 + 1. $$

**Gesamtfläche:**
Addieren wir die Ergebnisse der beiden Teile, erhalten wir den gesamten Flächeninhalt:
$$ Fl(A \cap B) = 2 + (e^2 + 1) = e^2 + 3. $$

Der Flächeninhalt der Schnittmenge $A \cap B$ beträgt somit $e^2 + 3$.