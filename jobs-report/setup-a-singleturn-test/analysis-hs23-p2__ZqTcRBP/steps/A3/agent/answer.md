To find the maximum value of the function \( f(x, y) = x + y \) on the ellipse \( x^2 + \frac{1}{3}y^2 = 1 \), we can use the method of Lagrange multipliers.

1. **Define the Lagrangian:**
   \[
   \mathcal{L}(x, y, \lambda) = x + y - \lambda \left( x^2 + \frac{1}{3}y^2 - 1 \right)
   \]

2. **Compute the partial derivatives and set them to zero:**
   \[
   \frac{\partial \mathcal{L}}{\partial x} = 1 - 2\lambda x = 0 \quad \Rightarrow \quad \lambda = \frac{1}{2x}
   \]
   \[
   \frac{\partial \mathcal{L}}{\partial y} = 1 - \frac{2}{3}\lambda y = 0 \quad \Rightarrow \quad \lambda = \frac{3}{2y}
   \]
   \[
   \frac{\partial \mathcal{L}}{\partial \lambda} = -\left( x^2 + \frac{1}{3}y^2 - 1 \right) = 0 \quad \Rightarrow \quad x^2 + \frac{1}{3}y^2 = 1
   \]

3. **Equate the expressions for \( \lambda \):**
   \[
   \frac{1}{2x} = \frac{3}{2y} \quad \Rightarrow \quad y = 3x
   \]

4. **Substitute \( y = 3x \) into the ellipse equation:**
   \[
   x^2 + \frac{1}{3}(3x)^2 = 1 \quad \Rightarrow \quad x^2 + 3x^2 = 1 \quad \Rightarrow \quad 4x^2 = 1 \quad \Rightarrow \quad x = \pm \frac{1}{2}
   \]
   \[
   y = 3x \quad \Rightarrow \quad y = \pm \frac{3}{2}
   \]

5. **Evaluate \( f(x, y) \) at the critical points:**
   \[
   f\left( \frac{1}{2}, \frac{3}{2} \right) = \frac{1}{2} + \frac{3}{2} = 2
   \]
   \[
   f\left( -\frac{1}{2}, -\frac{3}{2} \right) = -\frac{1}{2} - \frac{3}{2} = -2
   \]

6. **Conclusion:**
   The maximum value of \( f(x, y) \) on the given ellipse is \( 2 \).

```markdown
Der maximale Wert der Funktion \( f(x, y) = x + y \) auf der Ellipse \( x^2 + \frac{1}{3}y^2 = 1 \) ist \( 2 \).
```
