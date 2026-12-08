

Um zu bestimmen, für welche $\alpha \in \mathbb{R}$ es eine beschränkte nicht-triviale Lösung $y: (0, \infty) \to \mathbb{R}$ der Differentialgleichung gibt, analysieren wir die im Teil A1 gefundenen allgemeinen Lösungen auf ihre Beschränktheit. Eine Lösung ist nicht-trivial, wenn die Integrationskonstante $C \neq 0$ ist.

**Fall 1: $\alpha = -1$**
Die allgemeine Lösung lautet $y(x) = \frac{C}{x}$.
Für $C \neq 0$ gilt:
$$ \lim_{x \to 0^+} |y(x)| = \lim_{x \to 0^+} \left| \frac{C}{x} \right| = \infty. $$
Die Lösung ist somit auf dem Intervall $(0, \infty)$ unbeschränkt.

**Fall 2: $\alpha \neq -1$**
Die allgemeine Lösung lautet $y(x) = C \exp\left( -\frac{x^{\alpha+1}}{\alpha+1} \right)$.
Da die Exponentialfunktion stetig und positiv ist, ist $y(x)$ genau dann beschränkt, wenn der Exponent $f(x) = -\frac{x^{\alpha+1}}{\alpha+1}$ nach oben beschränkt ist.
Wir betrachten die Ableitung von $f$:
$$ f'(x) = - \frac{(\alpha+1)x^\alpha}{\alpha+1} = -x^\alpha. $$
Da $x \in (0, \infty)$ und $x > 0$, ist $x^\alpha > 0$ für alle $\alpha \in \mathbb{R}$. Folglich ist $f'(x) < 0$, und $f$ ist auf $(0, \infty)$ streng monoton fallend. Wir untersuchen die Grenzwerte für die beiden verbleibenden Fälle:

*   **Unterkfall $\alpha > -1$:**
    Hier ist $\alpha+1 > 0$. Es gilt:
    $$ \lim_{x \to 0^+} f(x) = 0 \quad \text{und} \quad \lim_{x \to \infty} f(x) = -\infty. $$
    Der Bildbereich von $f$ ist $(-\infty, 0)$. Daraus folgt:
    $$ \exp(f(x)) \in (0, 1). $$
    Die Lösung $y(x)$ ist also beschränkt (durch $|C|$).

*   **Unterkfall $\alpha < -1$:**
    Hier ist $\alpha+1 < 0$. Es gilt:
    $$ \lim_{x \to 0^+} f(x) = \infty \quad \text{und} \quad \lim_{x \to \infty} f(x) = 0. $$
    Der Bildbereich von $f$ ist $(0, \infty)$. Da $f(x)$ beliebig große Werte annimmt, gilt:
    $$ \lim_{x \to 0^+} \exp(f(x)) = \infty. $$
    Die Lösung $y(x)$ ist somit unbeschränkt.

**Ergebnis**
Eine beschränkte nicht-triviale Lösung existiert genau dann, wenn $\alpha > -1$.