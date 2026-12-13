

Die gegebene Differentialgleichung ist
$$y' + x^\alpha y = 0, \quad x \in (0, \infty).$$
Dies ist eine lineare homogene Differentialgleichung erster Ordnung. Die Koeffizientenfunktion $x \mapsto x^\alpha$ ist auf dem Intervall $(0, \infty)$ stetig. Nach dem Satz von Picard-Lindelöf ist das Anfangswertproblem zu jedem $(x_0, y_0) \in (0, \infty) \times \mathbb{R}$ eindeutig lösbar. Dies impliziert insbesondere, dass die triviale Lösung $y \equiv 0$ die einzige Lösung ist, die die Nullfunktion schneidet. Für alle nicht-trivialen Lösungen gilt daher $y(x) \neq 0$ für alle $x \in (0, \infty)$, sodass wir die Methode der Trennung der Variablen anwenden können.

Wir unterscheiden zwei Fälle abhängig vom Parameter $\alpha$.

**Fall 1: $\alpha \neq -1$**
Für $y \not\equiv 0$ können wir die Gleichung umformen zu
$$\frac{y'(x)}{y(x)} = -x^\alpha.$$
Integration beider Seiten nach $x$ liefert
$$\int \frac{y'(x)}{y(x)} \, dx = -\int x^\alpha \, dx \implies \ln |y(x)| = -\frac{x^{\alpha+1}}{\alpha+1} + C_1,$$
wobei $C_1 \in \mathbb{R}$ eine Integrationskonstante ist. Durch Exponentiation erhalten wir
$$|y(x)| = e^{C_1} \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right).$$
Da die rechte Seite strikt positiv ist, hat $y(x)$ auf dem zusammenhängenden Intervall $(0, \infty)$ ein konstantes Vorzeichen. Wir können das Vorzeichen und den Faktor $e^{C_1}$ in einen beliebigen reellen Parameter $K$ zusammenfassen (wobei $K=0$ den Grenzfall der trivialen Lösung $y \equiv 0$ abdeckt). Damit ergibt sich die allgemeine Lösung
$$y(x) = K \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right), \quad K \in \mathbb{R}.$$

**Fall 2: $\alpha = -1$**
Hier lautet die Differentialgleichung $y' + \frac{1}{x} y = 0$. Die Trennung der Variablen ergibt
$$\frac{y'(x)}{y(x)} = -\frac{1}{x}.$$
Integration nach $x$ unter Ausnutzung von $x > 0$ ergibt
$$\ln |y(x)| = -\ln x + C_1 = \ln(x^{-1}) + C_1.$$
Exponentiation liefert
$$|y(x)| = e^{C_1} \frac{1}{x}.$$
Wieder definieren wir $K = \pm e^{C_1}$ (inklusive $K=0$) und erhalten
$$y(x) = \frac{K}{x}, \quad K \in \mathbb{R}.$$

**Zusammenfassung**
Die Menge aller reellwertigen Lösungen $y: (0, \infty) \to \mathbb{R}$ der Differentialgleichung ist gegeben durch
$$y(x) = \begin{cases} K \exp\left(-\dfrac{x^{\alpha+1}}{\alpha+1}\right) & \text{für } \alpha \neq -1, \\ \dfrac{K}{x} & \text{für } \alpha = -1, \end{cases}$$
wobei $K \in \mathbb{R}$ ein beliebiger reeller Parameter ist.