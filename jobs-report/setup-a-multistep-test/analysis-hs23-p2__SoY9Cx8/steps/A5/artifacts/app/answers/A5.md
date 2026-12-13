```markdown
### Berechnung des Integrals über die Kugelzone

Wir berechnen das Integral:
\[
\int_U \frac{1}{x^2 + y^2 + z^2} \, dx \, dy \, dz,
\]
wobei \( U = \{(x, y, z) \in \mathbb{R}^3 \mid 1 \leq x^2 + y^2 + z^2 \leq 2\} \).

1. **Umstellung in Kugelkoordinaten:**

   In Kugelkoordinaten \((r, \theta, \phi)\) mit \( x = r \sin \theta \cos \phi \), \( y = r \sin \theta \sin \phi \), \( z = r \cos \theta \) ist das Integral gegeben durch:
   \[
   \int_{1}^{2} \int_{0}^{\pi} \int_{0}^{2\pi} \frac{1}{r^2} \cdot r^2 \sin \theta \, d\phi \, d\theta \, dr
   \]
   \[
   = \int_{1}^{2} \int_{0}^{\pi} \int_{0}^{2\pi} \sin \theta \, d\phi \, d\theta \, dr
   \]

2. **Integration über \(\phi\) und \(\theta\):**

   \[
   \int_{0}^{2\pi} d\phi = 2\pi
   \]
   \[
   \int_{0}^{\pi} \sin \theta \, d\theta = 2
   \]

3. **Integration über \(r\):**

   \[
   \int_{1}^{2} dr = 1
   \]

4. **Zusammenfassung:**

   Das Integral ergibt sich zu:
   \[
   2\pi \cdot 2 \cdot 1 = 4\pi
   \]

Das Integral über die Kugelzone \( U \) beträgt daher \( 4\pi \).
```
