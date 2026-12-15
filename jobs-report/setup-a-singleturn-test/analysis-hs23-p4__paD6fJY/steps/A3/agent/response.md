

Um ein Potential $g$ für das Vektorfeld $H$ zu finden, verwenden wir das in A2 bestimmte Ergebnis $\lambda = 3$. Das konservative Vektorfeld $H = F + 3G$ lautet damit:

$$
H(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad (x+3)z, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right).
$$

Ein Potential $g$ muss die Bedingung $\nabla g = H$ erfüllen, was sich in folgendem Gleichungssystem für die partiellen Ableitungen ausdrückt:

1. $\frac{\partial g}{\partial x} = yz - \log(z^2 + 1)\sin(x)$
2. $\frac{\partial g}{\partial y} = xz + 3z$
3. $\frac{\partial g}{\partial z} = xy + 3y + \frac{2z\cos(x)}{z^2 + 1}$

**Schritt 1: Integration nach $x$**
Wir integrieren die erste Gleichung bezüglich $x$ und erhalten eine Integrationsfunktion, die von $y$ und $z$ abhängen kann:
$$
g(x, y, z) = xyz + \log(z^2 + 1)\cos(x) + C_1(y, z).
$$

**Schritt 2: Bestimmung von $C_1(y, z)$**
Wir leiten das Ergebnis nach $y$ ab und vergleichen mit der zweiten Gleichung:
$$
\frac{\partial g}{\partial y} = xz + \frac{\partial C_1}{\partial y}(y, z) \overset{!}{=} xz + 3z.
$$
Daraus folgt $\frac{\partial C_1}{\partial y}(y, z) = 3z$. Integration nach $y$ liefert:
$$
C_1(y, z) = 3yz + C_2(z).
$$
Somit lautet $g$ bisher:
$$
g(x, y, z) = xyz + 3yz + \log(z^2 + 1)\cos(x) + C_2(z).
$$

**Schritt 3: Bestimmung von $C_2(z)$**
Wir leiten jetzt nach $z$ ab und vergleichen mit der dritten Gleichung:
$$
\frac{\partial g}{\partial z} = xy + 3y + \frac{2z}{z^2 + 1}\cos(x) + C_2'(z) \overset{!}{=} xy + 3y + \frac{2z\cos(x)}{z^2 + 1}.
$$
Dies impliziert $C_2'(z) = 0$, woraus $C_2(z) = c$ für eine Konstante $c \in \mathbb{R}$ folgt.

**Ergebnis**
Für $c=0$ erhalten wir ein Potential für $H$:
$$
g(x, y, z) = xyz + 3yz + \log(z^2 + 1)\cos(x).
$$