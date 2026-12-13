

Wir untersuchen die in Aufgabe A1 bestimmten Lösungen der Differentialgleichung
$$y' + x^\alpha y = 0, \quad x \in (0, \infty).$$
Die nicht-trivialen Lösungen ($K \neq 0$) sind gegeben durch:
$$y(x) = \begin{cases} \frac{K}{x} & \text{für } \alpha = -1, \\ K \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right) & \text{für } \alpha \neq -1. \end{cases}$$

**1. Fall $\alpha = -1$:**
Hier ist $y(x) = K/x$. Da $\lim_{x \to 0^+} |y(x)| = \lim_{x \to 0^+} \left| \frac{K}{x} \right| = \infty$, ist keine nicht-triviale Lösung für $\alpha = -1$ beschränkt.

**2. Fall $\alpha \neq -1$:**
Da die Koeffizientenfunktion $x^\alpha$ auf $(0, \infty)$ stetig ist, sind die Lösungen $y$ stetig. Eine stetige Funktion auf einem Intervall ist genau dann beschränkt, wenn sie an den Rändern des Intervalls beschränkt ist, d.h. die Grenzwerte für $x \to 0^+$ und $x \to \infty$ existieren und sind endlich.
Der Exponent der Lösung ist $g(x) = -\frac{x^{\alpha+1}}{\alpha+1}$.

*   **Unterfall $\alpha > -1$**:
    Dann ist $\alpha + 1 > 0$.
    Es gilt $\lim_{x \to \infty} x^{\alpha+1} = \infty$, also $\lim_{x \to \infty} g(x) = -\infty$. Daraus folgt $\lim_{x \to \infty} y(x) = 0$.
    Weiterhin gilt $\lim_{x \to 0^+} x^{\alpha+1} = 0$, also $\lim_{x \to 0^+} g(x) = 0$. Daraus folgt $\lim_{x \to 0^+} y(x) = K$.
    Da die Grenzwerte an den Rändern endlich sind, ist die Funktion $y$ auf ganz $(0, \infty)$ beschränkt.

*   **Unterfall $\alpha < -1$**:
    Dann ist $\alpha + 1 < 0$. Wir schreiben $\alpha + 1 = -p$ mit $p > 0$.
    Der Exponent ist $g(x) = \frac{x^{-p}}{p} = \frac{1}{p x^p}$.
    Für $x \to 0^+$ gilt $x^p \to 0$, also $g(x) \to \infty$.
    Daraus folgt $\lim_{x \to 0^+} |y(x)| = \infty$. Die Lösung ist also nicht beschränkt.

**Ergebnis:**
Es gibt genau dann eine beschränkte nicht-triviale Lösung, wenn $\alpha > -1$.