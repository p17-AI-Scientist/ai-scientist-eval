

Um ein Potential $g: \mathbb{R}^3 \to \mathbb{R}$ für das Vektorfeld $H = F + \lambda G$ zu finden, nutzen wir das Ergebnis aus Aufgabe A2, dass $\lambda = 3$ ist. Das Vektorfeld $H$ setzt sich aus den Komponenten von $F$ und $3G$ zusammen.

Gegeben sind:
$$F(x, y, z) = \begin{pmatrix} yz - \log(z^2 + 1)\sin(x) \\ xz \\ xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \end{pmatrix}, \quad G(x, y, z) = \begin{pmatrix} 0 \\ z \\ 0 \end{pmatrix}$$

Damit lautet das Vektorfeld $H = F + 3G$:
$$H(x, y, z) = \begin{pmatrix} yz - \log(z^2 + 1)\sin(x) \\ xz + 3z \\ xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \end{pmatrix}$$

Ein Potential $g$ muss die Bedingung $\nabla g = H$ erfüllen. Dies entspricht dem System der partiellen Differentialgleichungen:
1. $\displaystyle \frac{\partial g}{\partial x} = yz - \log(z^2 + 1)\sin(x)$
2. $\displaystyle \frac{\partial g}{\partial y} = xz + 3z$
3. $\displaystyle \frac{\partial g}{\partial z} = xy + 3y + \frac{2z\cos(x)}{z^2 + 1}$

**Schritt 1: Integration nach $y$**
Da die zweite Komponente am einfachsten zu integrieren ist, beginnen wir damit, $g$ aus Gleichung (2) zu bestimmen. Wir integrieren nach $y$, wobei wir $x$ und $z$ als Konstanten behandeln:
$$g(x, y, z) = \int (xz + 3z) \, dy = xyz + 3yz + C(x, z)$$
Hierbei ist $C(x, z)$ eine noch zu bestimmende Integrationsfunktion, die von $x$ und $z$ abhängen kann.

**Schritt 2: Bestimmung von $C(x, z)$ durch Vergleich mit $x$-Ableitung**
Wir leiten den gefundenen Ansatz nach $x$ ab und vergleichen ihn mit Gleichung (1):
$$\frac{\partial g}{\partial x} = \frac{\partial}{\partial x} (xyz + 3yz + C(x, z)) = yz + \frac{\partial C}{\partial x}(x, z)$$
Gleichsetzen mit $\frac{\partial g}{\partial x}$ aus (1):
$$yz + \frac{\partial C}{\partial x}(x, z) = yz - \log(z^2 + 1)\sin(x)$$
Daraus folgt:
$$\frac{\partial C}{\partial x}(x, z) = -\log(z^2 + 1)\sin(x)$$
Integration nach $x$ liefert $C(x, z)$:
$$C(x, z) = \int -\log(z^2 + 1)\sin(x) \, dx = \log(z^2 + 1)\cos(x) + D(z)$$
wobei $D(z)$ eine Funktion von $z$ ist. Der Ansatz für das Potential ist nun:
$$g(x, y, z) = xyz + 3yz + \cos(x)\log(z^2 + 1) + D(z)$$

**Schritt 3: Bestimmung von $D(z)$ durch Vergleich mit $z$-Ableitung**
Wir leiten den aktuellen Ansatz nach $z$ ab und vergleichen ihn mit Gleichung (3):
$$\frac{\partial g}{\partial z} = xy + 3y + \cos(x) \cdot \frac{\partial}{\partial z}\log(z^2 + 1) + D'(z)$$
Mit der Kettenregel $\frac{d}{dz}\log(z^2+1) = \frac{2z}{z^2+1}$ erhalten wir:
$$\frac{\partial g}{\partial z} = xy + 3y + \frac{2z\cos(x)}{z^2 + 1} + D'(z)$$
Gleichsetzen mit $\frac{\partial g}{\partial z}$ aus (3):
$$xy + 3y + \frac{2z\cos(x)}{z^2 + 1} + D'(z) = xy + 3y + \frac{2z\cos(x)}{z^2 + 1}$$
Daraus folgt direkt $D'(z) = 0$, also ist $D(z)$ konstant. Da wir nur ein Potential suchen, können wir die Konstante auf $0$ setzen ($D(z) = 0$).

**Ergebnis**
Das gesuchte Potential ist:
$$g(x, y, z) = xyz + 3yz + \cos(x)\log(z^2 + 1)$$