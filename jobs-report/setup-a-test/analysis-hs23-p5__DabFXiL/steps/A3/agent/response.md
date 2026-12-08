

## Lösung zu Frage A3

Die gegebene Differentialgleichung lautet
$$
y'(x) + \frac{1}{x}y(x) = \sin(x), \quad x \in (0, \infty).
$$
Dies ist eine lineare gewöhnliche Differentialgleichung erster Ordnung der Form $y' + p(x)y = q(x)$ mit $p(x) = \frac{1}{x}$ und $q(x) = \sin(x)$.

### 1. Bestimmung der allgemeinen Lösung

Wir lösen die DGL mittels des Integrationsfaktors $\mu(x)$. Dieser berechnet sich zu
$$
\mu(x) = \exp\left( \int p(x) \, dx \right) = \exp\left( \int \frac{1}{x} \, dx \right).
$$
Da $x > 0$ im Definitionsbereich ist, gilt $\int \frac{1}{x} \, dx = \ln(x)$, somit
$$
\mu(x) = \exp(\ln x) = x.
$$
Multiplikation der ursprünglichen Differentialgleichung mit $\mu(x) = x$ ergibt
$$
x y'(x) + y(x) = x \sin(x),
$$
wobei die linke Seite die Ableitung des Produkts $x y(x)$ darstellt:
$$
(x y(x))' = x \sin(x).
$$
Integration nach $x$ liefert
$$
x y(x) = \int x \sin(x) \, dx.
$$
Das Integral auf der rechten Seite berechnen wir mittels partieller Integration:
Sei $u = x$ und $dv = \sin(x) \, dx$. Dann ist $du = dx$ und $v = -\cos(x)$.
$$
\begin{aligned}
\int x \sin(x) \, dx &= -x \cos(x) - \int (-\cos(x)) \, dx \\
&= -x \cos(x) + \int \cos(x) \, dx \\
&= -x \cos(x) + \sin(x) + C,
\end{aligned}
$$
wobei $C \in \mathbb{R}$ eine beliebige Integrationskonstante ist.

Daraus folgt für $x y(x)$:
$$
x y(x) = \sin(x) - x \cos(x) + C.
$$
Durch Division durch $x$ (für $x \in (0, \infty)$) erhalten wir die allgemeine Lösung:
$$
y_C(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}, \quad C \in \mathbb{R}.
$$

### 2. Beschränkte Lösungen

Wir untersuchen nun, für welche Konstanten $C$ die Lösung $y_C(x)$ auf dem Intervall $(0, \infty)$ beschränkt ist, d.h. wann ein $M > 0$ existiert mit $|y_C(x)| \le M$.

Wir analysieren das Verhalten der Funktion für $x \to 0^+$:
1.  Es gilt $\lim_{x \to 0^+} \frac{\sin(x)}{x} = 1$.
2.  Es gilt $\lim_{x \to 0^+} \cos(x) = 1$.
3.  Der Term $\frac{C}{x}$ hat für $C \neq 0$ die Eigenschaft $\lim_{x \to 0^+} \left| \frac{C}{x} \right| = \infty$. Für $C = 0$ ist er identisch Null.

Folglich ist die Lösung für $C \neq 0$ in der Nähe von $x=0$ unbeschränkt.
Für den Fall $C = 0$ bleibt die Funktion $y_0(x) = \frac{\sin(x)}{x} - \cos(x)$.
Betrachtet man das Verhalten für $x \to \infty$, so ist $\frac{\sin(x)}{x}$ beschränkt (konvergiert gegen 0) und $\cos(x)$ ist beschränkt (Oszillation zwischen $-1$ und $1$). Die Differenz zweier beschränkter Funktionen ist ebenfalls beschränkt.

Somit ist die einzige beschränkte Lösung diejenige mit $C=0$.

**Ergebnis:**
Die allgemeine Lösung ist
$$
y(x) = \frac{\sin(x) - x \cos(x) + C}{x} \quad \text{mit } C \in \mathbb{R}.
$$
Die beschränkte Lösung ist
$$
y(x) = \frac{\sin(x)}{x} - \cos(x).
$$