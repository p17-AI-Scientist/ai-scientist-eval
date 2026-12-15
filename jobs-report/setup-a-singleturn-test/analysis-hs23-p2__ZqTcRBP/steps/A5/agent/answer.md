To compute the integral
$$\int_U \frac{1}{x^2 + y^2 + z^2} \, dx \, dy \, dz,$$
where \( U = \{(x, y, z) \in \mathbb{R}^3 \mid 1 \leq x^2 + y^2 + z^2 \leq 2\} \), we proceed with the following steps:

1. **Convert to Spherical Coordinates:**
   The integral is naturally suited to spherical coordinates. Let:
   \[
   x = r \sin \theta \cos \phi, \quad y = r \sin \theta \sin \phi, \quad z = r \cos \theta.
   \]
   The Jacobian determinant for this transformation is \( r^2 \sin \theta \). The integral becomes:
   \[
   \int_{r=1}^{2} \int_{\theta=0}^{\pi} \int_{\phi=0}^{2\pi} \frac{1}{r^2} \cdot r^2 \sin \theta \, dr \, d\theta \, d\phi.
   \]
   Simplifying, we get:
   \[
   \int_{r=1}^{2} \int_{\theta=0}^{\pi} \int_{\phi=0}^{2\pi} \sin \theta \, dr \, d\theta \, d\phi.
   \]

2. **Separate the Integrals:**
   The integral can be separated into three independent integrals:
   \[
   \left( \int_{r=1}^{2} dr \right) \left( \int_{\theta=0}^{\pi} \sin \theta \, d\theta \right) \left( \int_{\phi=0}^{2\pi} d\phi \right).
   \]

3. **Evaluate Each Integral:**
   - The integral with respect to \( r \):
     \[
     \int_{r=1}^{2} dr = 2 - 1 = 1.
     \]
   - The integral with respect to \( \theta \):
     \[
     \int_{\theta=0}^{\pi} \sin \theta \, d\theta = [-\cos \theta]_{0}^{\pi} = -\cos \pi + \cos 0 = 2.
     \]
   - The integral with respect to \( \phi \):
     \[
     \int_{\phi=0}^{2\pi} d\phi = 2\pi.
     \]

4. **Combine the Results:**
   Multiplying the results of the three integrals together:
   \[
   1 \cdot 2 \cdot 2\pi = 4\pi.
   \]

Therefore, the value of the integral is:

\[
\boxed{4\pi}
\]
