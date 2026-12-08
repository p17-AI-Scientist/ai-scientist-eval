

Aus Aufgabe A1 kennen wir die allgemeine Form der Lösungen. Für eine nicht-triviale Lösung ($K \neq 0$) können wir o.B.d.A. $K=1$ setzen, da die Beschränktheit nicht von der Multiplikation mit einer von Null verschiedenen Konstanten abhängt.

Wir unterscheiden drei Fälle:

1. **Fall $\alpha = -1$**:
Die Lösung lautet $y(x) = \frac{1}{x}$. 
Für $x \to 0^+$ gilt $y(x) \to \infty$, die Funktion ist also auf $(0, \infty)$ nicht beschränkt.

2. **Fall $\alpha > -1$**:
Die Lösung lautet $y(x) = \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right)$.
Da $\alpha + 1 > 0$, ist der Exponent $-\frac{x^{\alpha+1}}{\alpha+1}$ für alle $x > 0$ strikt negativ. Es gilt somit $0 < y(x) < 1$ für alle $x \in (0, \infty)$. Die Lösung ist also beschränkt.

3. **Fall $\alpha < -1$**:
Hier ist $\alpha + 1 < 0$. Die Lösung lautet $y(x) = \exp\left(\frac{x^{\alpha+1}}{|\alpha+1|}\right) = \exp\left(\frac{1}{|\alpha+1| x^{|\alpha+1|}}\right)$.
Für $x \to 0^+$ gilt $x^{|\alpha+1|} \to 0^+$, womit der Exponent gegen $+\infty$ strebt. Folglich gilt $\lim_{x \to 0^+} y(x) = \infty$, die Lösung ist also nicht beschränkt.

**Ergebnis**:
Eine beschränkte nicht-triviale Lösung existiert genau dann, wenn $\alpha > -1$. 
Antwort: $\alpha \in (-1, \infty)$.