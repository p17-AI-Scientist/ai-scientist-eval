

Wir betrachten die lineare Differentialgleichung erster Ordnung
$$ y'(x) + \frac{1}{x} y(x) = \sin(x). $$

**1. Bestimmung der allgemeinen Lösung**

Wir lösen die Gleichung mittels eines Integrationsfaktors $\mu(x)$. Es gilt:
$$ \mu(x) = \exp\left( \int \frac{1}{x} \, dx \right) = \exp(\ln x) = x. $$

Multiplikation der Differentialgleichung mit $\mu(x) = x$ führt auf:
$$ x y'(x) + y(x) = x \sin(x) \iff \frac{d}{dx} \big( x y(x) \big) = x \sin(x). $$

Integration nach $x$ liefert:
$$ x y(x) = \int x \sin(x) \, dx + C, \quad C \in \mathbb{R}. $$

Das Integral berechnen wir mittels partieller Integration. Wir wählen $u = x$ und $dv = \sin(x) \, dx$, woraus $du = dx$ und $v = -\cos(x)$ folgt:
$$ \begin{aligned} \int x \sin(x) \, dx &= -x \cos(x) - \int (-\cos(x)) \, dx \\ &= -x \cos(x) + \int \cos(x) \, dx \\ &= -x \cos(x) + \sin(x). \end{aligned} $$

Einsetzen in die Gleichung für $xy(x)$ ergibt:
$$ x y(x) = \sin(x) - x \cos(x) + C. $$

Durch Division durch $x$ (da $x \in (0, \infty)$) erhalten wir die allgemeine Lösung:
$$ y(x) = \frac{C}{x} + \frac{\sin(x)}{x} - \cos(x). $$

**2. Untersuchung der Beschränktheit**

Wir prüfen nun, für welche Parameter $C$ die Lösung $y$ auf dem Intervall $(0, \infty)$ beschränkt ist. Dazu analysieren wir das Verhalten der einzelnen Terme der Lösung an den Randpunkten $0$ und $\infty$.

*   **Verhalten für $x \to \infty$:**
    *   $|\cos(x)| \le 1$, also ist der Term $-\cos(x)$ beschränkt.
    *   $\lim_{x \to \infty} \frac{\sin(x)}{x} = 0$, also ist der Term $\frac{\sin(x)}{x}$ beschränkt.
    *   $\lim_{x \to \infty} \frac{C}{x} = 0$, also ist der Term $\frac{C}{x}$ beschränkt.
    
    Alle Lösungen sind für große $x$ beschränkt.

*   **Verhalten für $x \to 0^+$:**
    *   $\lim_{x \to 0^+} \cos(x) = 1$, also ist der Term $-\cos(x)$ beschränkt.
    *   Es gilt $\lim_{x \to 0^+} \frac{\sin(x)}{x} = 1$, also ist der Term $\frac{\sin(x)}{x}$ beschränkt.
    *   Für den Term $\frac{C}{x}$ gilt:
        *   Falls $C \neq 0$, divergiert $\lim_{x \to 0^+} \left| \frac{C}{x} \right| = \infty$. Die Lösung ist dann unbeschränkt.
        *   Falls $C = 0$, ist der Term identisch Null und somit beschränkt.

Da die Terme $\frac{\sin(x)}{x}$ und $-\cos(x)$ im Intervall $(0, \infty)$ beschränkt sind, ist die gesamte Funktion $y(x)$ genau dann beschränkt, wenn der Term $\frac{C}{x}$ keine Divergenz verursacht. Dies ist genau dann der Fall, wenn $C = 0$.

**Ergebnis**

Die allgemeine Lösung lautet:
$$ y(x) = \frac{C}{x} + \frac{\sin(x)}{x} - \cos(x), \quad C \in \mathbb{R}. $$

Die einzige beschränkte Lösung ist die für $C=0$:
$$ y(x) = \frac{\sin(x)}{x} - \cos(x). $$