Um ein \(\lambda \in \mathbb{R}\) zu finden, sodass das Vektorfeld \( H = F + \lambda G \) konservativ ist, müssen wir sicherstellen, dass die Rotation von \( H \) null ist. Gegeben sind die Vektorfelder:

\[
F(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right),
\]

\[
G(x, y, z) = (0, z, 0).
\]

Berechnen wir zunächst das Vektorfeld \( H \):

\[
H(x, y, z) = F(x, y, z) + \lambda G(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz + \lambda z, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right).
\]

Die Rotation von \( H \) ist gegeben durch:

\[
\nabla \times H = \left( \frac{\partial H_3}{\partial y} - \frac{\partial H_2}{\partial z}, \quad \frac{\partial H_1}{\partial z} - \frac{\partial H_3}{\partial x}, \quad \frac{\partial H_2}{\partial x} - \frac{\partial H_1}{\partial y} \right).
\]

Berechnen wir die einzelnen Komponenten:

1. **Erste Komponente:**

\[
\frac{\partial H_3}{\partial y} = \frac{\partial}{\partial y} \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = x + 3,
\]

\[
\frac{\partial H_2}{\partial z} = \frac{\partial}{\partial z} (xz + \lambda z) = x + \lambda.
\]

Somit ist die erste Komponente der Rotation:

\[
\frac{\partial H_3}{\partial y} - \frac{\partial H_2}{\partial z} = (x + 3) - (x + \lambda) = 3 - \lambda.
\]

2. **Zweite Komponente:**

\[
\frac{\partial H_1}{\partial z} = \frac{\partial}{\partial z} \left( yz - \log(z^2 + 1)\sin(x) \right) = y - \frac{2z\sin(x)}{z^2 + 1},
\]

\[
\frac{\partial H_3}{\partial x} = \frac{\partial}{\partial x} \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = y - \frac{2z\sin(x)}{z^2 + 1}.
\]

Somit ist die zweite Komponente der Rotation:

\[
\frac{\partial H_1}{\partial z} - \frac{\partial H_3}{\partial x} = \left( y - \frac{2z\sin(x)}{z^2 + 1} \right) - \left( y - \frac{2z\sin(x)}{z^2 + 1} \right) = 0.
\]

3. **Dritte Komponente:**

\[
\frac{\partial H_2}{\partial x} = \frac{\partial}{\partial x} (xz + \lambda z) = z,
\]

\[
\frac{\partial H_1}{\partial y} = \frac{\partial}{\partial y} \left( yz - \log(z^2 + 1)\sin(x) \right) = z.
\]

Somit ist die dritte Komponente der Rotation:

\[
\frac{\partial H_2}{\partial x} - \frac{\partial H_1}{\partial y} = z - z = 0.
\]

Damit die Rotation von \( H \) null ist, muss gelten:

\[
3 - \lambda = 0.
\]

Somit ist \(\lambda = 3\).

\[
\boxed{\lambda = 3}
\]
