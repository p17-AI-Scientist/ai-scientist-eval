

Da das Vektorfeld $H$ nach Ergebnis aus Aufgabe A2 ein konservatives Vektorfeld auf der offenen und einfach zusammenhängenden Menge $\mathbb{R}^3$ ist, existiert ein Potential $g: \mathbb{R}^3 \to \mathbb{R}$, sodass $\nabla g = H$ gilt.

Das Vektorfeld $H$ hat die Komponenten:
$$
H(x,y,z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz + 3z, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right).
$$
Wir suchen also eine Funktion $g(x,y,z)$, die das folgende System von partiellen Differentialgleichungen erfüllt:
$$
\begin{aligned}
\frac{\partial g}{\partial x} &= yz - \log(z^2 + 1)\sin(x), \tag{1} \\
\frac{\partial g}{\partial y} &= xz + 3z, \tag{2} \\
\frac{\partial g}{\partial z} &= xy + 3y + \frac{2z\cos(x)}{z^2 + 1}. \tag{3}
\end{aligned}
$$

**Schritt 1: Integration nach $y$**
Wir integrieren Gleichung (2) nach $y$ und erhalten:
$$
g(x,y,z) = \int (xz + 3z) \, dy = xyz + 3yz + \phi(x,z),
$$
wobei $\phi(x,z)$ eine beliebige Funktion der Variablen $x$ und $z$ ist (die Integrationskonstante bezüglich $y$).

**Schritt 2: Bestimmung von $\phi(x,z)$**
Wir leiten den gefundenen Ansatz für $g$ nach $x$ ab und vergleichen mit Gleichung (1):
$$
\frac{\partial g}{\partial x} = yz + \frac{\partial \phi}{\partial x}.
$$
Dies muss gleich $yz - \log(z^2 + 1)\sin(x)$ sein. Daraus folgt für die Ableitung von $\phi$ nach $x$:
$$
\frac{\partial \phi}{\partial x} = -\log(z^2 + 1)\sin(x).
$$
Integration nach $x$ ergibt:
$$
\phi(x,z) = \int -\log(z^2 + 1)\sin(x) \, dx = \log(z^2 + 1)\cos(x) + \psi(z),
$$
wobei $\psi(z)$ eine beliebige Funktion von $z$ ist.

**Schritt 3: Bestimmung von $\psi(z)$**
Setzen wir $\phi(x,z)$ in den Ansatz für $g$ ein, so haben wir bisher:
$$
g(x,y,z) = xyz + 3yz + \cos(x)\log(z^2 + 1) + \psi(z).
$$
Nun leiten wir $g$ nach $z$ ab und vergleichen mit Gleichung (3):
$$
\frac{\partial g}{\partial z} = xy + 3y + \cos(x) \cdot \frac{2z}{z^2 + 1} + \psi'(z).
$$
Dies muss gleich $xy + 3y + \frac{2z\cos(x)}{z^2 + 1}$ sein. Daraus folgt:
$$
xy + 3y + \frac{2z\cos(x)}{z^2 + 1} + \psi'(z) = xy + 3y + \frac{2z\cos(x)}{z^2 + 1},
$$
was zu $\psi'(z) = 0$ führt. Somit ist $\psi(z)$ eine Konstante $C$.

**Ergebnis**
Da wir nur *ein* Potential suchen, können wir die Konstante $C$ willkürlich, z.B. $C=0$, wählen. Ein Potential für $H$ ist also:
$$
g(x,y,z) = xyz + 3yz + \cos(x)\log(z^2 + 1).
$$