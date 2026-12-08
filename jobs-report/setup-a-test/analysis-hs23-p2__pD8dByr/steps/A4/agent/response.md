

# Lösung zu Aufgabe A4

## 1. Analyse der Mengen

Gegeben sind die Menge $A$ und die Menge $B$:
$$ A = \{(x, y) \in \mathbb{R}^2 \mid xy \leq 1\} $$
$$ B = [0, e] \times [-e, e] = \{(x, y) \in \mathbb{R}^2 \mid 0 \leq x \leq e, -e \leq y \leq e\} $$

Gesucht ist der Flächeninhalt der Schnittmenge $A \cap B$. Die Punkte in der Schnittmenge müssen folgende Bedingungen erfüllen:
1. $0 \leq x \leq e$
2. $-e \leq y \leq e$
3. $xy \leq 1$

Da im Bereich $B$ stets $x \geq 0$ gilt, können wir den Bereich basierend auf dem Vorzeichen von $y$ zerlegen. Die Ungleichung $xy \leq 1$ verhält sich für $x \geq 0$ unterschiedlich, je nachdem ob $y$ positiv oder negativ ist.

## 2. Zerlegung des Integrationsbereichs

Wir teilen die Schnittmenge $S = A \cap B$ in zwei Teilbereiche $S_1$ und $S_2$ auf:

**Bereich $S_1$ (untere Hälfte des Rechtecks, $y < 0$):**
Für alle Punkte in $S$ gilt $x \geq 0$. Im Bereich $S_1$ gilt zusätzlich $y < 0$.
Das Produkt $xy$ ist somit immer $\leq 0$.
Die Bedingung $xy \leq 1$ ist damit für alle Punkte in diesem Bereich automatisch erfüllt, da $0 \leq 1$.
Somit ist $S_1$ identisch mit dem Teil des Rechtecks $B$, der im vierten Quadranten liegt:
$$ S_1 = \{(x, y) \mid 0 \leq x \leq e, -e \leq y < 0\} $$

**Bereich $S_2$ (obere Hälfte des Rechtecks, $y \geq 0$):**
Im Bereich $S_2$ gilt $x \geq 0$ und $y \geq 0$.
Die Bedingung $xy \leq 1$ ist äquivalent zu $y \leq \frac{1}{x}$ (für $x > 0$). Für $x=0$ ist die Bedingung $0 \leq 1$ trivialerweise erfüllt.
Somit ist:
$$ S_2 = \{(x, y) \mid 0 \leq x \leq e, 0 \leq y \leq e, y \leq \tfrac{1}{x}\} $$

## 3. Berechnung der Flächeninhalte

**Flächeninhalt von $S_1$:**
$S_1$ ist ein Rechteck mit der Breite $e$ (x-Richtung) und der Höhe $e$ (y-Richtung von $-e$ bis $0$).
$$ \text{Fl}(S_1) = e \cdot e = e^2 $$

**Flächeninhalt von $S_2$:**
Wir berechnen die Fläche von $S_2$ durch Integration der oberen Schranke für $y$ über das Intervall $x \in [0, e]$.
Die obere Schranke ist durch die Funktion $g(x) = \min\left(e, \frac{1}{x}\right)$ gegeben.
Wir bestimmen den Schnittpunkt der Begrenzungslinien $y = e$ und $y = \frac{1}{x}$:
$$ e = \frac{1}{x} \implies x = \frac{1}{e} $$
Da $e > 1$, liegt dieser Schnittpunkt im Intervall $[0, e]$.

*   Für $0 \leq x \leq \frac{1}{e}$ gilt $\frac{1}{x} \geq e$. Die Begrenzung ist also $y = e$.
*   Für $\frac{1}{e} \leq x \leq e$ gilt $\frac{1}{x} \leq e$. Die Begrenzung ist also $y = \frac{1}{x}$.

Das Integral für die Fläche $S_2$ lautet:
$$ \text{Fl}(S_2) = \int_{0}^{\frac{1}{e}} e \, dx + \int_{\frac{1}{e}}^{e} \frac{1}{x} \, dx $$

Berechnung des ersten Terms:
$$ \int_{0}^{\frac{1}{e}} e \, dx = e \cdot [x]_{0}^{\frac{1}{e}} = e \cdot \frac{1}{e} = 1 $$

Berechnung des zweiten Terms:
$$ \int_{\frac{1}{e}}^{e} \frac{1}{x} \, dx = [\ln(x)]_{\frac{1}{e}}^{e} = \ln(e) - \ln\left(\frac{1}{e}\right) $$
Unter Verwendung der Regeln $\ln(e) = 1$ und $\ln(1/e) = \ln(e^{-1}) = -1$ erhalten wir:
$$ 1 - (-1) = 2 $$

Gesamtfläche von $S_2$:
$$ \text{Fl}(S_2) = 1 + 2 = 3 $$

## 4. Endergebnis

Der Gesamtberechnete Flächeninhalt der Schnittmenge $A \cap B$ ist die Summe der Flächeninhalte der beiden disjunkten Teilbereiche:
$$ \text{Fl}(A \cap B) = \text{Fl}(S_1) + \text{Fl}(S_2) = e^2 + 3 $$

\boxed{e^2 + 3}