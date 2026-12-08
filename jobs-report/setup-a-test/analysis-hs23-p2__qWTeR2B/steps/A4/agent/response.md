

# Lösung zu A4

## Flächeninhalt
Der Flächeninhalt der Schnittmenge $A \cap B$ beträgt:
$$ e^2 + 3 $$

## Herleitung und Begründung

### 1. Beschreibung der Schnittmenge
Gegeben ist das Rechteck $B = [0, e] \times [-e, e]$ sowie die durch die Ungleichung $xy \leq 1$ definierte Menge $A$. Die Schnittmenge lautet:
$$ A \cap B = \left\{ (x, y) \in \mathbb{R}^2 \mid 0 \leq x \leq e, \ -e \leq y \leq e, \ xy \leq 1 \right\} $$
Da im Rechteck $B$ stets $x \geq 0$ gilt, lässt sich die Bedingung $xy \leq 1$ je nach Vorzeichen von $y$ aufschlüsseln:
- **Für $y \leq 0$** ist $xy \leq 0 \leq 1$ automatisch erfüllt. Der zulässige $x$-Bereich ist somit das gesamte Intervall $[0, e]$.
- **Für $y > 0$** folgt aus $xy \leq 1$ die Bedingung $x \leq \frac{1}{y}$. Zusammen mit der Rechtecksbedingung $x \leq e$ ergibt sich $0 \leq x \leq \min\left(e, \frac{1}{y}\right)$.

### 2. Aufstellung des Flächenintegrals
Der Flächeninhalt $\mathcal{A}$ wird durch Integration der maximalen $x$-Ausdehnung über das $y$-Intervall berechnet:
$$ \mathcal{A} = \int_{-e}^{0} e \, dy + \int_{0}^{e} \min\left(e, \frac{1}{y}\right) \, dy $$
Die Funktion $\min\left(e, \frac{1}{y}\right)$ wechselt ihr Verhalten an der Stelle, an der $e = \frac{1}{y}$ gilt, also bei $y = \frac{1}{e}$. Damit zerfällt der zweite Integral in zwei Teile:
$$ \mathcal{A} = \underbrace{\int_{-e}^{0} e \, dy}_{\mathcal{A}_1} + \underbrace{\int_{0}^{1/e} e \, dy}_{\mathcal{A}_2} + \underbrace{\int_{1/e}^{e} \frac{1}{y} \, dy}_{\mathcal{A}_3} $$

### 3. Berechnung der Teilflächen
- **Teil $\mathcal{A}_1$** (Rechteckiger Anteil für $y \leq 0$):
  $$ \mathcal{A}_1 = e \cdot (0 - (-e)) = e^2 $$
- **Teil $\mathcal{A}_2$** (Rechteckiger Anteil im ersten Quadranten, begrenzt durch $x=e$):
  $$ \mathcal{A}_2 = e \cdot \left(\frac{1}{e} - 0\right) = 1 $$
- **Teil $\mathcal{A}_3$** (Fläche unter der Hyperbel $x = \frac{1}{y}$):
  $$ \mathcal{A}_3 = \left[ \ln y \right]_{1/e}^{e} = \ln e - \ln(1/e) = 1 - (-1) = 2 $$

### 4. Gesamtfläche
Durch Addition der berechneten Teilflächen erhalten wir den gesuchten Flächeninhalt:
$$ \mathcal{A} = \mathcal{A}_1 + \mathcal{A}_2 + \mathcal{A}_3 = e^2 + 1 + 2 = e^2 + 3 $$

Der Flächeninhalt der Schnittmenge $A \cap B$ beträgt somit $\boxed{e^2 + 3}$.