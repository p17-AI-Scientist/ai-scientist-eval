

Die gegebene Differentialgleichung lautet
$$
y'(x) + x^\alpha y(x) = 0, \quad x \in (0, \infty),
$$
wobei $\alpha \in \mathbb{R}$ ein fester Parameter ist. Da die Koeffizientenfunktion $x \mapsto x^\alpha$ auf dem offenen Intervall $(0,\infty)$ für jedes $\alpha \in \mathbb{R}$ stetig ist, sind nach dem Existenz- und Eindeutigkeitssatz für lineare DGLn erster Ordnung alle Lösungen global auf $(0,\infty)$ definiert.

Offensichtlich ist $y(x) \equiv 0$ eine Lösung. Um alle weiteren Lösungen zu finden, nutzen wir die Methode der Trennung der Variablen. Für $y \not\equiv 0$ gilt auf jedem Intervall, auf dem $y(x) \neq 0$, dass
$$
\frac{y'(x)}{y(x)} = -x^\alpha.
$$
Integration nach $x$ liefert
$$
\ln |y(x)| = -\int x^\alpha \, dx + C_1, \quad C_1 \in \mathbb{R}.
$$
Das Integral auf der rechten Seite hängt vom Parameter $\alpha$ ab. Wir unterscheiden zwei Fälle:

**Fall 1: $\alpha \neq -1$**  
Es gilt $\int x^\alpha \, dx = \frac{x^{\alpha+1}}{\alpha+1}$. Einsetzen ergibt
$$
\ln |y(x)| = -\frac{x^{\alpha+1}}{\alpha+1} + C_1.
$$
Exponenzieren liefert
$$
|y(x)| = e^{C_1} \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right).
$$
Da $e^{C_1} > 0$ ist, können wir die Betragsstriche auflösen und den Vorfaktor durch eine beliebige reelle Konstante $C$ ersetzen ($C = \pm e^{C_1}$). Der Fall $C=0$ enthält dabei die triviale Lösung $y \equiv 0$. Somit ergibt sich
$$
y(x) = C \exp\left(-\frac{x^{\alpha+1}}{\alpha+1}\right), \quad C \in \mathbb{R}.
$$

**Fall 2: $\alpha = -1$**  
Da auf dem Definitionsbereich $(0,\infty)$ stets $x > 0$ gilt, ist $\int x^{-1} \, dx = \ln x$. Die Gleichung lautet nun
$$
\ln |y(x)| = -\ln x + C_1 = \ln(x^{-1}) + C_1.
$$
Exponenzieren ergibt
$$
|y(x)| = e^{C_1} \frac{1}{x}.
$$
Analog zum ersten Fall folgt mit einer beliebigen Konstanten $C \in \mathbb{R}$
$$
y(x) = \frac{C}{x}, \quad C \in \mathbb{R}.
$$

In beiden Fällen ist durch direktes Einsetzen in die ursprüngliche DGL leicht verifizierbar, dass die erhaltenen Ausdrücke für alle $C \in \mathbb{R}$ tatsächlich Lösungen sind. Da die Herleitung unter Verwendung einer notwendigen und hinreichenden Umformung (Trennung der Variablen kombiniert mit der Behandlung des Falls $y\equiv 0$) erfolgte, sind dies alle Lösungen.

**Ergebnis:**
Die Menge aller reellwertigen Lösungen auf $(0,\infty)$ ist gegeben durch
$$
y_C(x) = 
\begin{cases}
C \exp\left(-\dfrac{x^{\alpha+1}}{\alpha+1}\right), & \alpha \neq -1, \\[1.2em]
\dfrac{C}{x}, & \alpha = -1,
\end{cases}
\qquad C \in \mathbb{R}.
$$