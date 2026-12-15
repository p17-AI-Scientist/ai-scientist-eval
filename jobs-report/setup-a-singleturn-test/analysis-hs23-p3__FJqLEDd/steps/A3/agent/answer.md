Um die kritischen Punkte der Funktion \( f(x, y) = \sin(x) \cos(y) \) zu finden, müssen wir die partiellen Ableitungen von \( f \) berechnen und diese gleich Null setzen.

1. **Partielle Ableitungen berechnen:**

   Die partiellen Ableitungen von \( f \) nach \( x \) und \( y \) sind:
   \[
   \frac{\partial f}{\partial x} = \cos(x) \cos(y)
   \]
   \[
   \frac{\partial f}{\partial y} = -\sin(x) \sin(y)
   \]

2. **Kritische Punkte finden:**

   Ein kritischer Punkt liegt vor, wenn beide partiellen Ableitungen gleich Null sind. Daher lösen wir das folgende Gleichungssystem:
   \[
   \cos(x) \cos(y) = 0
   \]
   \[
   -\sin(x) \sin(y) = 0
   \]

   - Aus der ersten Gleichung \( \cos(x) \cos(y) = 0 \) folgt, dass entweder \( \cos(x) = 0 \) oder \( \cos(y) = 0 \).
   - Aus der zweiten Gleichung \( -\sin(x) \sin(y) = 0 \) folgt, dass entweder \( \sin(x) = 0 \) oder \( \sin(y) = 0 \).

   Wir betrachten die möglichen Fälle:

   - **Fall 1:** \( \cos(x) = 0 \) und \( \sin(x) = 0 \)
     \[
     \cos(x) = 0 \Rightarrow x = \frac{\pi}{2} + k\pi, \quad k \in \mathbb{Z}
     \]
     \[
     \sin(x) = 0 \Rightarrow x = k\pi, \quad k \in \mathbb{Z}
     \]
     Die einzige Lösung, die beide Bedingungen erfüllt, ist \( x = k\pi \), aber \( \cos(k\pi) = (-1)^k \neq 0 \) für \( k \in \mathbb{Z} \). Daher gibt es in diesem Fall keine Lösungen.

   - **Fall 2:** \( \cos(y) = 0 \) und \( \sin(y) = 0 \)
     \[
     \cos(y) = 0 \Rightarrow y = \frac{\pi}{2} + l\pi, \quad l \in \mathbb{Z}
     \]
     \[
     \sin(y) = 0 \Rightarrow y = l\pi, \quad l \in \mathbb{Z}
     \]
     Die einzige Lösung, die beide Bedingungen erfüllt, ist \( y = l\pi \), aber \( \cos(l\pi) = (-1)^l \neq 0 \) für \( l \in \mathbb{Z} \). Daher gibt es in diesem Fall keine Lösungen.

   - **Fall 3:** \( \cos(x) = 0 \) und \( \sin(y) = 0 \)
     \[
     \cos(x) = 0 \Rightarrow x = \frac{\pi}{2} + k\pi, \quad k \in \mathbb{Z}
     \]
     \[
     \sin(y) = 0 \Rightarrow y = l\pi, \quad l \in \mathbb{Z}
     \]
     Diese Bedingungen sind unabhängig voneinander, daher sind die kritischen Punkte:
     \[
     \left( \frac{\pi}{2} + k\pi, l\pi \right), \quad k, l \in \mathbb{Z}
     \]

   - **Fall 4:** \( \cos(y) = 0 \) und \( \sin(x) = 0 \)
     \[
     \cos(y) = 0 \Rightarrow y = \frac{\pi}{2} + l\pi, \quad l \in \mathbb{Z}
     \]
     \[
     \sin(x) = 0 \Rightarrow x = k\pi, \quad k \in \mathbb{Z}
     \]
     Diese Bedingungen sind unabhängig voneinander, daher sind die kritischen Punkte:
     \[
     \left( k\pi, \frac{\pi}{2} + l\pi \right), \quad k, l \in \mathbb{Z}
     \]

3. **Zusammenfassung der kritischen Punkte:**

   Die kritischen Punkte von \( f \) sind alle Punkte der Form:
   \[
   \left( \frac{\pi}{2} + k\pi, l\pi \right) \quad \text{und} \quad \left( k\pi, \frac{\pi}{2} + l\pi \right), \quad k, l \in \mathbb{Z}
   \]
   innerhalb des Definitionsbereichs \( (-3, 3) \times (-3, 3) \).

   Da \( \pi \approx 3.1416 \), sind die möglichen Werte für \( k \) und \( l \) in \( \mathbb{Z} \) so, dass die Punkte innerhalb des Intervalls \( (-3, 3) \) liegen. Für \( k \) und \( l \) gilt:
   \[
   k, l \in \{-1, 0, 1\}
   \]

   Daher sind die kritischen Punkte:
   \[
   \left( \frac{\pi}{2} + k\pi, l\pi \right) \quad \text{und} \quad \left( k\pi, \frac{\pi}{2} + l\pi \right), \quad k, l \in \{-1, 0, 1\}
   \]

   Explizit sind die kritischen Punkte:
   \[
   \left( \frac{\pi}{2} - \pi, -\pi \right) = \left( -\frac{\pi}{2}, -\pi \right)
   \]
   \[
   \left( \frac{\pi}{2} - \pi, 0 \right) = \left( -\frac{\pi}{2}, 0 \right)
   \]
   \[
   \left( \frac{\pi}{2} - \pi, \pi \right) = \left( -\frac{\pi}{2}, \pi \right)
   \]
   \[
   \left( \frac{\pi}{2}, -\pi \right)
   \]
   \[
   \left( \frac{\pi}{2}, 0 \right)
   \]
   \[
   \left( \frac{\pi}{2}, \pi \right)
   \]
   \[
   \left( \frac{\pi}{2} + \pi, -\pi \right) = \left( \frac{3\pi}{2}, -\pi \right)
   \]
   \[
   \left( \frac{\pi}{2} + \pi, 0 \right) = \left( \frac{3\pi}{2}, 0 \right)
   \]
   \[
   \left( \frac{\pi}{2} + \pi, \pi \right) = \left( \frac{3\pi}{2}, \pi \right)
   \]
   \[
   \left( -\pi, \frac{\pi}{2} - \pi \right) = \left( -\pi, -\frac{\pi}{2} \right)
   \]
   \[
   \left( -\pi, \frac{\pi}{2} \right)
   \]
   \[
   \left( -\pi, \frac{\pi}{2} + \pi \right) = \left( -\pi, \frac{3\pi}{2} \right)
   \]
   \[
   \left( 0, \frac{\pi}{2} - \pi \right) = \left( 0, -\frac{\pi}{2} \right)
   \]
   \[
   \left( 0, \frac{\pi}{2} \right)
   \]
   \[
   \left( 0, \frac{\pi}{2} + \pi \right) = \left( 0, \frac{3\pi}{2} \right)
   \]
   \[
   \left( \pi, \frac{\pi}{2} - \pi \right) = \left( \pi, -\frac{\pi}{2} \right)
   \]
   \[
   \left( \pi, \frac{\pi}{2} \right)
   \]
   \[
   \left( \pi, \frac{\pi}{2} + \pi \right) = \left( \pi, \frac{3\pi}{2} \right)
   \]

   Allerdings müssen wir sicherstellen, dass diese Punkte innerhalb des Definitionsbereichs \( (-3, 3) \times (-3, 3) \) liegen. Da \( \pi \approx 3.1416 \), sind einige dieser Punkte außerhalb des Intervalls. Die gültigen kritischen Punkte innerhalb des Definitionsbereichs sind:
   \[
   \left( -\frac{\pi}{2}, -\pi \right), \left( -\frac{\pi}{2}, 0 \right), \left( -\frac{\pi}{2}, \pi \right), \left( \frac{\pi}{2}, -\pi \right), \left( \frac{\pi}{2}, 0 \right), \left( \frac{\pi}{2}, \pi \right), \left( -\pi, -\frac{\pi}{2} \right), \left( -\pi, \frac{\pi}{2} \right), \left( 0, -\frac{\pi}{2} \right), \left( 0, \frac{\pi}{2} \right), \left( \pi, -\frac{\pi}{2} \right), \left( \pi, \frac{\pi}{2} \right)
   \]

   Nach Überprüfung der Werte innerhalb des Intervalls \( (-3, 3) \) sind die gültigen kritischen Punkte:
   \[
   \left( -\frac{\pi}{2}, 0 \right), \left( \frac{\pi}{2}, 0 \right), \left( 0, -\frac{\pi}{2} \right), \left( 0, \frac{\pi}{2} \right)
   \]

   Daher sind die kritischen Punkte von \( f \) innerhalb des Definitionsbereichs:
   \[
   \boxed{\left( -\frac{\pi}{2}, 0 \right), \left( \frac{\pi}{2}, 0 \right), \left( 0, -\frac{\pi}{2} \right), \left( 0, \frac{\pi}{2} \right)}
   \]
