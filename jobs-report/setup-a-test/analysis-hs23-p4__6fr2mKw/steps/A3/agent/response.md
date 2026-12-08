

Mit $\lambda = 3$ aus Teil A2 ergibt sich das Vektorfeld $H = F + 3G$ zu:
$$
H(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz + 3z, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right).
$$

Wir suchen eine differenzierbare Funktion $g: \mathbb{R}^3 \to \mathbb{R}$ mit $\nabla g = H$. Dies führt auf das folgende System partieller Differentialgleichungen:
\begin{align}
\frac{\partial g}{\partial x} &= yz - \log(z^2 + 1)\sin(x) \tag{1} \\
\frac{\partial g}{\partial y} &= xz + 3z \tag{2} \\
\frac{\partial g}{\partial z} &= xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \tag{3}
\end{align}

**Schritt 1: Integration nach $y$**
Wir integrieren (2) nach $y$, wobei $x$ und $z$ als Parameter behandelt werden:
$$
g(x, y, z) = \int (xz + 3z) \, dy = yz(x + 3) + C_1(x, z) = xyz + 3yz + C_1(x, z).
$$
Hierbei ist $C_1(x, z)$ eine noch unbekannte Funktion, die nur von $x$ und $z$ abhängt.

**Schritt 2: Bestimmung von $C_1(x, z)$ durch Vergleich mit $\frac{\partial g}{\partial x}$**
Wir differenzieren den bisherigen Ausdruck für $g$ nach $x$ und vergleichen mit (1):
$$
\frac{\partial g}{\partial x} = yz + \frac{\partial C_1}{\partial x}.
$$
Setzt man dies gleich (1), so erhält man:
$$
yz + \frac{\partial C_1}{\partial x} = yz - \log(z^2 + 1)\sin(x) \implies \frac{\partial C_1}{\partial x} = -\log(z^2 + 1)\sin(x).
$$
Integration nach $x$ liefert:
$$
C_1(x, z) = \int -\log(z^2 + 1)\sin(x) \, dx = \log(z^2 + 1)\cos(x) + C_2(z),
$$
wobei $C_2(z)$ eine Integrationskonstante bezüglich $x$ ist. Somit folgt für $g$:
$$
g(x, y, z) = xyz + 3yz + \log(z^2 + 1)\cos(x) + C_2(z).
$$

**Schritt 3: Bestimmung von $C_2(z)$ durch Vergleich mit $\frac{\partial g}{\partial z}$**
Wir differenzieren den aktuellen Ausdruck für $g$ nach $z$ und vergleichen mit (3):
$$
\frac{\partial g}{\partial z} = xy + 3y + \frac{\partial}{\partial z}\left[\log(z^2 + 1)\cos(x)\right] + C_2'(z) = xy + 3y + \frac{2z\cos(x)}{z^2 + 1} + C_2'(z).
$$
Vergleicht man dies mit (3), so folgt zwingend:
$$
C_2'(z) = 0 \implies C_2(z) = c \quad \text{für ein } c \in \mathbb{R}.
$$

**Ergebnis**
Ein Potential für das Vektorfeld $H$ ist somit:
$$
g(x, y, z) = xyz + 3yz + \cos(x)\log(z^2 + 1) + c, \quad c \in \mathbb{R}.
$$
Wählt man $c = 0$, erhält man die spezielle Potentialfunktion
$$
g(x, y, z) = xyz + 3yz + \cos(x)\log(z^2 + 1).
$$