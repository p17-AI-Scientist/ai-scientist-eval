

Die gegebene Differentialgleichung lautet
$$y' + \frac{1}{x} y = \sin(x), \quad x \in (0, \infty).$$

Dies ist eine lineare gewöhnliche Differentialgleichung erster Ordnung der Form $y' + p(x)y = q(x)$ mit $p(x) = \frac{1}{x}$ und $q(x) = \sin(x)$.

**1. Bestimmung der allgemeinen Lösung**

Wir lösen die Differentialgleichung mit der Methode des integrierenden Faktors. Der integrierende Faktor $\mu(x)$ ist gegeben durch
$$\mu(x) = \exp\left( \int p(x) \, dx \right) = \exp\left( \int \frac{1}{x} \, dx \right) = \exp(\ln x) = x \quad (\text{da } x > 0).$$

Multiplikation der Differentialgleichung mit $\mu(x) = x$ ergibt
$$x y'(x) + y(x) = x \sin(x).$$

Die linke Seite lässt sich als Ableitung eines Produkts schreiben:
$$\frac{d}{dx} (x y(x)) = x \sin(x).$$

Integration nach $x$ liefert
$$x y(x) = \int x \sin(x) \, dx + C, \quad C \in \mathbb{R}.$$

Das Integral auf der rechten Seite berechnen wir durch partielle Integration. Wir wählen $u = x$ und $dv = \sin(x) \, dx$, woraus $du = dx$ und $v = -\cos(x)$ folgt:
$$\int x \sin(x) \, dx = -x \cos(x) - \int (-\cos(x)) \, dx = -x \cos(x) + \sin(x).$$

Somit erhalten wir
$$x y(x) = \sin(x) - x \cos(x) + C.$$

Durch Division durch $x$ (da $x > 0$) ergibt sich die allgemeine Lösung:
$$y(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}, \quad C \in \mathbb{R}.$$

**2. Untersuchung der Beschränktheit**

Wir untersuchen das Verhalten der Lösungen $y(x)$ auf dem Intervall $(0, \infty)$ für $x \to \infty$ und $x \to 0^+$.

*   **Verhalten für $x \to \infty$:**
    Für $x \to \infty$ gilt $\lim_{x \to \infty} \frac{\sin(x)}{x} = 0$ und $\lim_{x \to \infty} \frac{C}{x} = 0$. Die Funktion $\cos(x)$ ist auf $\mathbb{R}$ beschränkt ($|\cos(x)| \le 1$). Somit ist der Ausdruck $\frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}$ für jedes $C \in \mathbb{R}$ für große $x$ beschränkt.

*   **Verhalten für $x \to 0^+$:**
    Wir verwenden die Taylor-Entwicklung der trigonometrischen Funktionen um 0:
    $$\sin(x) = x - \frac{x^3}{6} + O(x^5), \quad \cos(x) = 1 - \frac{x^2}{2} + O(x^4).$$
    Einsetzen in die allgemeine Lösung ergibt:
    $$y(x) = \frac{x - \frac{x^3}{6} + O(x^5)}{x} - \left(1 - \frac{x^2}{2} + O(x^4)\right) + \frac{C}{x}$$
    $$y(x) = \left(1 - \frac{x^2}{6} + O(x^4)\right) - 1 + \frac{x^2}{2} - O(x^4) + \frac{C}{x}$$
    $$y(x) = \frac{C}{x} + \frac{x^2}{3} + O(x^4).$$

    Daraus folgt:
    1.  Wenn $C \neq 0$, dann $\lim_{x \to 0^+} y(x) = \pm \infty$ (je nach Vorzeichen von $C$). Die Lösung ist also nicht beschränkt.
    2.  Wenn $C = 0$, dann ist $y(x) = \frac{\sin(x)}{x} - \cos(x)$. Da $\lim_{x \to 0^+} \frac{\sin(x)}{x} = 1$ und $\lim_{x \to 0^+} \cos(x) = 1$, ist die Lösung bei $x=0$ (im Sinne des Grenzwerts) regulär. Zudem ist $|y(x)| \le \left|\frac{\sin(x)}{x}\right| + |\cos(x)| \le 1 + 1 = 2$ für alle $x \in (0, \infty)$. Die Lösung ist also beschränkt.

**Ergebnis**

Die Lösungen der Differentialgleichung sind
$$y(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}, \quad C \in \mathbb{R}.$$
Unter diesen Lösungen ist genau die Lösung mit $C = 0$ beschränkt:
$$y(x) = \frac{\sin(x)}{x} - \cos(x).$$