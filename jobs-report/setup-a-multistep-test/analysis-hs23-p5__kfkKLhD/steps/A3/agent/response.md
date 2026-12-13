

Die gegebene Differentialgleichung ist
$$y' + \frac{1}{x}y = \sin(x)$$
auf dem Intervall $(0, \infty)$. Dies ist eine lineare gewöhnliche Differentialgleichung erster Ordnung der Form $y' + p(x)y = q(x)$ mit $p(x) = \frac{1}{x}$ und $q(x) = \sin(x)$.

**1. Bestimmung der allgemeinen Lösung**

Wir verwenden die Methode des integrierenden Faktors. Der integrierende Faktor $\mu(x)$ ist definiert durch
$$\mu(x) = \exp\left( \int p(x) \, dx \right) = \exp\left( \int \frac{1}{x} \, dx \right).$$
Da $x \in (0, \infty)$, ist $\int \frac{1}{x} \, dx = \ln(x)$ (bis auf eine additive Konstante, die im Exponenten als multiplikativer Faktor herausfällt). Somit gilt
$$\mu(x) = \exp(\ln(x)) = x.$$

Multiplikation der Differentialgleichung mit $\mu(x) = x$ ergibt
$$x y' + y = x \sin(x).$$
Die linke Seite entspricht der Ableitung des Produkts $x y$ (nach der Produktregel $(xy)' = xy' + y$):
$$(x y)' = x \sin(x).$$

Integration nach $x$ liefert
$$x y(x) = \int x \sin(x) \, dx.$$
Das Integral auf der rechten Seite wird mittels partieller Integration berechnet. Wir wählen $u = x$ und $dv = \sin(x) \, dx$. Dann folgt $du = dx$ und $v = -\cos(x)$. Es ergibt sich:
$$\int x \sin(x) \, dx = -x \cos(x) - \int (-\cos(x)) \, dx = -x \cos(x) + \int \cos(x) \, dx = -x \cos(x) + \sin(x) + C,$$
wobei $C \in \mathbb{R}$ eine Integrationskonstante ist.

Daraus folgt für die allgemeine Lösung $y(x)$ durch Division durch $x$:
$$y(x) = \frac{\sin(x) - x \cos(x) + C}{x} = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}.$$

**2. Analyse der Beschränktheit**

Wir untersuchen nun, für welche $C \in \mathbb{R}$ die Lösung $y(x)$ auf dem Intervall $(0, \infty)$ beschränkt ist. Eine Funktion ist auf $(0, \infty)$ beschränkt, wenn es eine Konstante $M > 0$ gibt, sodass $|y(x)| \le M$ für alle $x \in (0, \infty)$ gilt. Da die Funktionen stetig sind, genügt es, das Verhalten an den Rändern des Intervalls ($x \to 0^+$ und $x \to \infty$) zu prüfen.

Wir analysieren die drei Summanden der Lösung $y(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}$:

*   **Term $\frac{\sin(x)}{x}$:**
    Dieser Term ist stetig auf $(0, \infty)$. Es gilt der bekannte Grenzwert $\lim_{x \to 0^+} \frac{\sin(x)}{x} = 1$. Für $x \to \infty$ gilt $\lim_{x \to \infty} \frac{\sin(x)}{x} = 0$. Da die Funktion an beiden Rändern endliche Grenzwerte besitzt, ist sie auf ganz $(0, \infty)$ beschränkt.

*   **Term $-\cos(x)$:**
    Die Kosinus-Funktion ist auf ganz $\mathbb{R}$ beschränkt, da $|\cos(x)| \le 1$ für alle $x$ gilt.

*   **Term $\frac{C}{x}$:**
    *   Ist $C = 0$, so ist der Term identisch null und somit beschränkt.
    *   Ist $C \neq 0$, so gilt $\lim_{x \to 0^+} \left| \frac{C}{x} \right| = \infty$. Die Funktion besitzt also bei $x \to 0^+$ eine Polstelle und ist in der Nähe von 0 unbeschränkt.

Da die Summe beschränkter Funktionen beschränkt ist, ist die Gesamtlösung $y(x)$ genau dann beschränkt auf $(0, \infty)$, wenn der Term $\frac{C}{x}$ beschränkt ist. Dies ist nur für $C = 0$ der Fall. Für $C \neq 0$ führt der Term $\frac{C}{x}$ dazu, dass die Lösung gegen unendlich strebt.

**Ergebnis**

Die allgemeinen Lösungen der Differentialgleichung sind gegeben durch
$$y(x) = \frac{\sin(x)}{x} - \cos(x) + \frac{C}{x}, \quad C \in \mathbb{R}.$$
Die einzige beschränkte Lösung auf dem Intervall $(0, \infty)$ ist der Spezialfall $C = 0$:
$$y(x) = \frac{\sin(x)}{x} - \cos(x).$$