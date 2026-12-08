

Based on the results of Aufgabe A1, the general solution for a non-trivial solution ($C \neq 0$) is given by:
$$
y(x) = 
\begin{cases} 
C \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right), & \alpha \neq -1, \\
\frac{C}{x}, & \alpha = -1.
\end{cases}
$$
Wir untersuchen für welche $\alpha$ diese Funktion auf $(0, \infty)$ beschränkt ist, d.h. wann ein $M > 0$ existiert mit $|y(x)| \le M$ für alle $x \in (0, \infty)$.

**Fall 1: $\alpha = -1$**
Hier ist $y(x) = \frac{C}{x}$. Da $\lim_{x \to 0^+} \frac{C}{x}$ für $C \neq 0$ nicht existiert (Betrag gegen $\infty$), ist die Lösung auf $(0, \infty)$ unbeschränkt.

**Fall 2: $\alpha > -1$**
Hier ist $\alpha + 1 > 0$. Wir betrachten das Verhalten an den Intervallgrenzen:
1.  Für $x \to 0^+$ gilt $x^{\alpha+1} \to 0$, also $\lim_{x \to 0^+} y(x) = C \exp(0) = C$.
2.  Für $x \to \infty$ gilt $x^{\alpha+1} \to \infty$. Da der Vorfaktor $-\frac{1}{\alpha+1}$ negativ ist, geht der Exponent gegen $-\infty$. Somit ist $\lim_{x \to \infty} y(x) = 0$.

Da die Funktion auf dem offenen Intervall stetig ist und an den Rändern endliche Grenzwerte besitzt, ist sie auf $(0, \infty)$ beschränkt (z.B. durch $|C|$).

**Fall 3: $\alpha < -1$**
Hier ist $\alpha + 1 < 0$. Wir schreiben $\alpha + 1 = -\beta$ mit $\beta > 0$. Die Lösung lautet:
$$
y(x) = C \exp\left(-\frac{x^{-\beta}}{-\beta}\right) = C \exp\left(\frac{1}{\beta x^\beta}\right).
$$
Betrachtet man den Limes für $x \to 0^+$, so gilt $x^\beta \to 0^+$ und damit $\frac{1}{\beta x^\beta} \to +\infty$. Daraus folgt:
$$
\lim_{x \to 0^+} |y(x)| = \infty \quad \text{für } C \neq 0.
$$
Die Lösung ist in der Nähe von 0 unbeschränkt.

**Ergebnis**
Es gibt genau dann eine beschränkte nicht-triviale Lösung, wenn $\alpha > -1$ gilt.

$$
\alpha \in (-1, \infty).
$$