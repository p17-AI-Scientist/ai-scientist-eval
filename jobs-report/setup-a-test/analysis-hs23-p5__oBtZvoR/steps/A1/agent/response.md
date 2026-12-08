

Wir betrachten die lineare homogene Differentialgleichung erster Ordnung
$$
y'(x) + x^\alpha y(x) = 0, \quad x \in (0, \infty),
$$
mit einem reellen Parameter $\alpha$. Da die Koeffizientenfunktion $x^\alpha$ auf dem offenen Intervall $(0, \infty)$ für jedes $\alpha \in \mathbb{R}$ stetig ist, garantiert der Existenz- und Eindeutigkeitssatz für lineare DGLn, dass die Lösung durch einen Anfangswert eindeutig bestimmt ist und sich auf ganz $(0, \infty)$ glatt fortsetzen lässt. Wir bestimmen die allgemeine Lösung systematisch mittels eines Integrationsfaktors.

**Fall 1: $\alpha = -1$**
Die DGL lautet
$$
y'(x) + \frac{1}{x} y(x) = 0.
$$
Ein passender Integrationsfaktor ist
$$
\mu(x) = \exp\left( \int \frac{1}{x} \, dx \right) = \exp(\ln x) = x.
$$
Multiplikation der DGL mit $\mu(x)$ liefert
$$
x y'(x) + y(x) = (x y(x))' = 0.
$$
Integration nach $x$ ergibt $x y(x) = C$, also
$$
y(x) = \frac{C}{x}, \quad C \in \mathbb{R}.
$$

**Fall 2: $\alpha \neq -1$**
Wir wählen den Integrationsfaktor
$$
\mu(x) = \exp\left( \int x^\alpha \, dx \right) = \exp\left( \frac{x^{\alpha+1}}{\alpha+1} \right).
$$
Die Multiplikation der DGL mit $\mu(x)$ führt auf
$$
\mu(x) y'(x) + \mu(x) x^\alpha y(x) = \frac{d}{dx} \Big( \mu(x) y(x) \Big) = 0,
$$
da nach der Kettenregel $\mu'(x) = \mu(x) x^\alpha$ gilt. Daraus folgt
$$
\mu(x) y(x) = C \implies y(x) = C \exp\left( -\frac{x^{\alpha+1}}{\alpha+1} \right), \quad C \in \mathbb{R}.
$$

**Zusammenfassung der Lösungen**
Die allgemeinen reellwertigen Lösungen $y: (0, \infty) \to \mathbb{R}$ sind:
$$
y(x) = 
\begin{cases} 
C x^{-1} & \text{für } \alpha = -1, \\
C \exp\left( -\dfrac{x^{\alpha+1}}{\alpha+1} \right) & \text{für } \alpha \neq -1,
\end{cases}
$$
wobei $C \in \mathbb{R}$ eine beliebige Integrationskonstante ist. (Der Fall $y \equiv 0$ ist jeweils durch $C=0$ abgedeckt.)