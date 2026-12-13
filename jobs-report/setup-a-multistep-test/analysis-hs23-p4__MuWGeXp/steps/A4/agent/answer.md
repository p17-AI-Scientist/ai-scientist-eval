Um das Wegintegral \(\int_\gamma F(s) \cdot d\vec{s}\) zu berechnen, verwenden wir die Tatsache, dass \( F \) nicht konservativ ist, aber \( H = F + 3G \) konservativ ist. Das Potential von \( H \) ist:

\[
g(x, y, z) = yzx + \log(z^2 + 1)\cos(x) + 3yz.
\]

Da \( H \) konservativ ist, gilt:

\[
\int_\gamma H(s) \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)).
\]

Berechnen wir \( g(\gamma(1)) \) und \( g(\gamma(0)) \):

1. **Berechnung von \( \gamma(1) \):**

\[
\gamma(1) = \left( \frac{\pi \cos(100\pi \cdot 1)}{2}, e^{-1^2}, e^{1^2} \right) = \left( \frac{\pi \cos(100\pi)}{2}, e^{-1}, e^{1} \right) = \left( \frac{\pi}{2}, e^{-1}, e^{1} \right),
\]

da \( \cos(100\pi) = \cos(0) = 1 \).

2. **Berechnung von \( \gamma(0) \):**

\[
\gamma(0) = \left( \frac{\pi \cos(0)}{2}, e^{0}, e^{0} \right) = \left( \frac{\pi}{2}, 1, 1 \right).
\]

3. **Berechnung von \( g(\gamma(1)) \):**

\[
g\left( \frac{\pi}{2}, e^{-1}, e^{1} \right) = e^{-1} \cdot e^{1} \cdot \frac{\pi}{2} + \log((e^{1})^2 + 1)\cos\left( \frac{\pi}{2} \right) + 3 \cdot e^{-1} \cdot e^{1}.
\]

Vereinfacht:

\[
g\left( \frac{\pi}{2}, e^{-1}, e^{1} \right) = \frac{\pi}{2} + \log(e^2 + 1) \cdot 0 + 3 \cdot 1 = \frac{\pi}{2} + 3.
\]

4. **Berechnung von \( g(\gamma(0)) \):**

\[
g\left( \frac{\pi}{2}, 1, 1 \right) = 1 \cdot 1 \cdot \frac{\pi}{2} + \log(1^2 + 1)\cos\left( \frac{\pi}{2} \right) + 3 \cdot 1 \cdot 1.
\]

Vereinfacht:

\[
g\left( \frac{\pi}{2}, 1, 1 \right) = \frac{\pi}{2} + \log(2) \cdot 0 + 3 = \frac{\pi}{2} + 3.
\]

Somit ist:

\[
\int_\gamma H(s) \cdot d\vec{s} = g(\gamma(1)) - g(\gamma(0)) = \left( \frac{\pi}{2} + 3 \right) - \left( \frac{\pi}{2} + 3 \right) = 0.
\]

Da \( H = F + 3G \), haben wir:

\[
\int_\gamma F(s) \cdot d\vec{s} = \int_\gamma H(s) \cdot d\vec{s} - 3 \int_\gamma G(s) \cdot d\vec{s}.
\]

Berechnen wir \( \int_\gamma G(s) \cdot d\vec{s} \):

\[
G(x, y, z) = (0, z, 0).
\]

Das Wegintegral von \( G \) ist:

\[
\int_\gamma G(s) \cdot d\vec{s} = \int_0^1 G(\gamma(t)) \cdot \gamma'(t) \, dt.
\]

Berechnen wir \( \gamma'(t) \):

\[
\gamma(t) = \left( \frac{\pi \cos(100\pi t)}{2}, e^{-t^2}, e^{t^2} \right),
\]

\[
\gamma'(t) = \left( -\frac{100\pi^2 \sin(100\pi t)}{2}, -2t e^{-t^2}, 2t e^{t^2} \right).
\]

Somit ist:

\[
G(\gamma(t)) = \left( 0, e^{t^2}, 0 \right),
\]

\[
G(\gamma(t)) \cdot \gamma'(t) = 0 \cdot \left( -\frac{100\pi^2 \sin(100\pi t)}{2} \right) + e^{t^2} \cdot \left( -2t e^{-t^2} \right) + 0 \cdot \left( 2t e^{t^2} \right) = -2t.
\]

Somit ist:

\[
\int_\gamma G(s) \cdot d\vec{s} = \int_0^1 -2t \, dt = -t^2 \Big|_0^1 = -1.
\]

Zusammengefasst erhalten wir:

\[
\int_\gamma F(s) \cdot d\vec{s} = 0 - 3 \cdot (-1) = 3.
\]

\[
\boxed{3}
\]
