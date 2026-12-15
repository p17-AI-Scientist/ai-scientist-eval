Um ein Potential \( g: \mathbb{R}^3 \to \mathbb{R} \) für das konservative Vektorfeld \( H \) zu finden, müssen wir eine Funktion \( g \) bestimmen, deren Gradient gleich \( H \) ist. Das heißt, wir suchen \( g \) derart, dass:

\[
\nabla g = H
\]

Gegeben ist \( H = F + \lambda G \), wobei \( F \) und \( G \) wie folgt definiert sind:

\[
F(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right)
\]

\[
G(x, y, z) = (0, z, 0)
\]

Aus Teilaufgabe A2 wissen wir, dass \( \lambda = 1 \) gewählt werden muss, damit \( H \) konservativ ist. Somit ist:

\[
H(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz + z, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right)
\]

Um \( g \) zu finden, integrieren wir die Komponenten von \( H \) schrittweise.

1. **Integriere die erste Komponente von \( H \) nach \( x \):**

\[
\frac{\partial g}{\partial x} = yz - \log(z^2 + 1)\sin(x)
\]

\[
g(x, y, z) = xyz + \log(z^2 + 1)\cos(x) + h(y, z)
\]

Hierbei ist \( h(y, z) \) eine unbekannte Funktion von \( y \) und \( z \).

2. **Integriere die zweite Komponente von \( H \) nach \( y \):**

\[
\frac{\partial g}{\partial y} = xz + z
\]

\[
g(x, y, z) = xyz + zy + k(x, z)
\]

Vergleichen wir dies mit dem vorherigen Ausdruck für \( g \), erhalten wir:

\[
xyz + \log(z^2 + 1)\cos(x) + h(y, z) = xyz + zy + k(x, z)
\]

Daraus folgt:

\[
h(y, z) = zy + k(x, z) - \log(z^2 + 1)\cos(x)
\]

Da \( h \) nur von \( y \) und \( z \) abhängen sollte, muss \( k(x, z) - \log(z^2 + 1)\cos(x) \) konstant sein. Wir wählen daher \( k(x, z) = \log(z^2 + 1)\cos(x) \), sodass:

\[
h(y, z) = zy
\]

3. **Integriere die dritte Komponente von \( H \) nach \( z \):**

\[
\frac{\partial g}{\partial z} = xy + 3y + \frac{2z\cos(x)}{z^2 + 1}
\]

\[
g(x, y, z) = xyz + \frac{3y}{2}z^2 + y \log(z^2 + 1) + \log(z^2 + 1)\cos(x) + C
\]

Vergleichen wir dies mit dem vorherigen Ausdruck für \( g \), erhalten wir:

\[
xyz + zy + \log(z^2 + 1)\cos(x) = xyz + \frac{3y}{2}z^2 + y \log(z^2 + 1) + \log(z^2 + 1)\cos(x) + C
\]

Daraus folgt:

\[
zy = \frac{3y}{2}z^2 + y \log(z^2 + 1) + C
\]

Da dies für alle \( y \) und \( z \) gelten muss, wählen wir \( C = 0 \), sodass:

\[
g(x, y, z) = xyz + \frac{3y}{2}z^2 + y \log(z^2 + 1) + \log(z^2 + 1)\cos(x)
\]

Zusammenfassend ist das Potential \( g \) gegeben durch:

\[
g(x, y, z) = xyz + \frac{3y}{2}z^2 + y \log(z^2 + 1) + \log(z^2 + 1)\cos(x)
\]

```markdown
Ein Potential \( g: \mathbb{R}^3 \to \mathbb{R} \) für \( H \) ist gegeben durch:

\[
g(x, y, z) = xyz + \frac{3y}{2}z^2 + y \log(z^2 + 1) + \log(z^2 + 1)\cos(x)
\]
```
