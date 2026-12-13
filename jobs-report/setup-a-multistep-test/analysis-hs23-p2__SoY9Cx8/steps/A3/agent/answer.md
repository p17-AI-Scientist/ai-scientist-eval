```markdown
### Bestimmung des maximalen Werts von \( f(x, y) = x + y \) auf der Ellipse \( x^2 + \frac{1}{3}y^2 = 1 \)

Um den maximalen Wert der Funktion \( f(x, y) = x + y \) auf der Ellipse \( x^2 + \frac{1}{3}y^2 = 1 \) zu bestimmen, verwenden wir die Methode der Lagrange-Multiplikatoren.

1. **Lagrange-Funktion aufstellen:**

   Wir definieren die Lagrange-Funktion \( \mathcal{L}(x, y, \lambda) \) als:
   \[
   \mathcal{L}(x, y, \lambda) = x + y - \lambda \left( x^2 + \frac{1}{3}y^2 - 1 \right)
   \]

2. **Partielle Ableitungen bilden und Null setzen:**

   \[
   \frac{\partial \mathcal{L}}{\partial x} = 1 - 2 \lambda x = 0 \quad \Rightarrow \quad \lambda = \frac{1}{2x}
   \]

   \[
   \frac{\partial \mathcal{L}}{\partial y} = 1 - \frac{2}{3} \lambda y = 0 \quad \Rightarrow \quad \lambda = \frac{3}{2y}
   \]

   \[
   \frac{\partial \mathcal{L}}{\partial \lambda} = -\left( x^2 + \frac{1}{3}y^2 - 1 \right) = 0 \quad \Rightarrow \quad x^2 + \frac{1}{3}y^2 = 1
   \]

3. **Gleichungssystem lösen:**

   Aus den ersten beiden Gleichungen folgt:
   \[
   \frac{1}{2x} = \frac{3}{2y} \quad \Rightarrow \quad y = 3x
   \]

   Einsetzen in die Ellipsengleichung:
   \[
   x^2 + \frac{1}{3}(3x)^2 = 1 \quad \Rightarrow \quad x^2 + 3x^2 = 1 \quad \Rightarrow \quad 4x^2 = 1 \quad \Rightarrow \quad x = \pm \frac{1}{2}
   \]

   Entsprechend ergibt sich \( y = \pm \frac{3}{2} \).

4. **Maximalen Wert bestimmen:**

   Wir berechnen \( f(x, y) \) an den kritischen Punkten:
   \[
   f\left( \frac{1}{2}, \frac{3}{2} \right) = \frac{1}{2} + \frac{3}{2} = 2
   \]
   \[
   f\left( -\frac{1}{2}, -\frac{3}{2} \right) = -\frac{1}{2} - \frac{3}{2} = -2
   \]

   Der maximale Wert von \( f(x, y) \) auf der Ellipse ist somit \( 2 \).
```
