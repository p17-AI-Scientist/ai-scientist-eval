

# Lösung zu Frage A2

Um zu bestimmen, für welche $\alpha \in \mathbb{R}$ eine beschränkte nicht-triviale Lösung existiert, leiten wir zunächst die allgemeine Lösung der Differentialgleichung $y' + x^\alpha y = 0$ auf $(0, \infty)$ her.

Die Gleichung ist linear und homogen. Wir trennen die Variablen:
$$ \frac{y'(x)}{y(x)} = -x^\alpha \quad (y(x) \neq 0) $$

**Allgemeine Lösung:**

1. **Fall $\alpha \neq -1$:**
   Integration nach $x$ liefert:
   $$ \ln|y(x)| = -\frac{x^{\alpha+1}}{\alpha+1} + C $$
   $$ \implies y(x) = A \exp\left( -\frac{x^{\alpha+1}}{\alpha+1} \right), \quad A \in \mathbb{R} $$

2. **Fall $\alpha = -1$:**
   Die Integration ergibt:
   $$ \ln|y(x)| = -\ln x + C $$
   $$ \implies y(x) = \frac{A}{x}, \quad A \in \mathbb{R} $$

Eine nicht-triviale Lösung liegt genau dann vor, wenn der Parameter $A \neq 0$ ist. Nun untersuchen wir die Beschränktheit auf $(0, \infty)$ für die verschiedenen Werte von $\alpha$:

* **Wenn $\alpha > -1$:**
  Dann ist $\alpha + 1 > 0$. 
  Für $x \to 0^+$ gilt $\lim_{x \to 0^+} \frac{x^{\alpha+1}}{\alpha+1} = 0$, also $\lim_{x \to 0^+} y(x) = A$.
  Für $x \to \infty$ gilt $\lim_{x \to \infty} \frac{x^{\alpha+1}}{\alpha+1} = \infty$, also $\lim_{x \to \infty} y(x) = 0$.
  Da die Exponentialfunktion stetig ist und die Grenzwerte an den Rändern des Intervalls endlich sind, ist $y$ auf $(0, \infty)$ beschränkt. Es existieren also beschränkte nicht-triviale Lösungen.

* **Wenn $\alpha = -1$:**
  Die Lösung ist $y(x) = A/x$. Für $A \neq 0$ gilt $\lim_{x \to 0^+} |y(x)| = \infty$.
  Die Lösungen sind auf $(0, \infty)$ nicht beschränkt.

* **Wenn $\alpha < -1$:**
  Dann ist $\alpha + 1 < 0$. Sei $\beta := -(\alpha + 1) > 0$. Die Lösung lässt sich umschreiben als:
  $$ y(x) = A \exp\left( \frac{1}{\beta x^\beta} \right) $$
  Für $x \to 0^+$ geht $x^\beta \to 0$, somit geht der Exponent gegen $+\infty$ und $\lim_{x \to 0^+} |y(x)| = \infty$ (für $A \neq 0$).
  Die Lösungen sind auf $(0, \infty)$ nicht beschränkt.

**Fazit:**
Es gibt genau dann eine beschränkte nicht-triviale Lösung $y: (0, \infty) \to \mathbb{R}$ der gegebenen Differentialgleichung, wenn $\alpha > -1$ gilt.