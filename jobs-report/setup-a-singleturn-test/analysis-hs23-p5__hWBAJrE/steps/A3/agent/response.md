

## Lösung zu A3

Gegeben ist die lineare Differentialgleichung erster Ordnung
$$ y' + \frac{1}{x} y = \sin(x), \quad x \in (0, \infty). $$

**1. Bestimmung der allgemeinen Lösung**
Wir lösen die DGL mit der Methode des integrierenden Faktors. Für $x > 0$ gilt:
$$ \mu(x) = \exp\left( \int \frac{1}{x} \,dx \right) = \exp(\ln x) = x. $$
Multiplikation der gesamten Gleichung mit $\mu(x) = x$ liefert:
$$ x y' + y = x \sin(x) \implies (x y)' = x \sin(x). $$
Integration nach $x$ ergibt:
$$ x y(x) = \int x \sin(x) \,dx. $$
Zur Berechnung des Integrals wenden wir partielle Integration an. Sei $u = x$ und $dv = \sin(x) \,dx$, dann folgt $du = dx$ und $v = -\cos(x)$. Es ergibt sich:
$$ \int x \sin(x) \,dx = -x \cos(x) - \int (-\cos(x)) \,dx = -x \cos(x) + \sin(x) + C, $$
wobei $C \in \mathbb{R}$ eine beliebige Integrationskonstante ist.
Somit gilt für $x y(x)$:
$$ x y(x) = \sin(x) - x \cos(x) + C. $$
Durch Division durch $x$ erhalten wir die allgemeine Lösung auf $(0, \infty)$:
$$ y_C(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}, \quad C \in \mathbb{R}. $$

**2. Analyse der Beschränktheit**
Wir prüfen, für welche $C \in \mathbb{R}$ die Lösung $y_C(x)$ auf ganz $(0, \infty)$ beschränkt ist, d. h. $\exists M > 0 \text{ mit } |y_C(x)| \le M \; \forall x > 0$.

*Verhalten für $x \to \infty$:*
Für jedes feste $C$ gilt $|\cos(x)| \le 1$ und $\left| \frac{\sin(x) + C}{x} \right| \le \frac{1 + |C|}{x}$. Für $x \ge 1$ ist die Lösung damit beschränkt.

*Verhalten für $x \to 0^+$:*
Wir nutzen die Standardgrenzwerte $\lim_{x \to 0^+} \frac{\sin(x)}{x} = 1$ und $\lim_{x \to 0^+} \cos(x) = 1$. Dann folgt:
$$ \lim_{x \to 0^+} y_C(x) = \lim_{x \to 0^+} \left( \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x} \right) = 1 - 1 + \lim_{x \to 0^+} \frac{C}{x} = \lim_{x \to 0^+} \frac{C}{x}. $$
Dieser Grenzwert ist genau dann endlich, wenn $C = 0$ (in diesem Fall ist der Grenzwert $0$). Für jedes $C \neq 0$ strebt $|y_C(x)|$ gegen unendlich, womit die Lösung auf $(0, \infty)$ unbeschränkt ist.

**Ergebnis**
Die Menge aller Lösungen ist $\left\{ y_C(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x} \;\big|\; C \in \mathbb{R} \right\}$.
Die einzige beschränkte Lösung entspricht dem Fall $C = 0$:
$$ y(x) = \frac{\sin(x)}{x} - \cos(x). $$