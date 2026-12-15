

Um das dritte Taylorpolynom von $f(x, y) = e^{\sin(x) + y^2}$ bei $(0, 0)$ zu bestimmen, nutzen wir die Komposition der bekannten Taylorreihen für die Exponentialfunktion und den Sinus.

Sei $g(x, y) = \sin(x) + y^2$. Die Taylorreihe von $\sin(x)$ um $0$ lautet
$$ \sin(x) = x - \frac{x^3}{6} + O(x^5). $$
Damit folgt für $g(x, y)$ bis zum Grad 3:
$$ g(x, y) = x + y^2 - \frac{x^3}{6} + O(\|(x, y)\|^4). $$

Die Exponentialfunktion hat die Entwicklung um $0$:
$$ e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + O(u^4). $$
Setzen wir $u = g(x, y)$ ein, so erhalten wir für die einzelnen Potenzen (unter Vernachlässigung von Termen mit Grad $\ge 4$):

1. **Lineares Glied ($u$):**
   $$ u = x + y^2 - \frac{x^3}{6} + O(\|(x, y)\|^4). $$

2. **Quadratisches Glied ($u^2$):**
   $$ u^2 = \left(x + y^2 - \frac{x^3}{6} + \dots\right)^2 = x^2 + 2xy^2 + y^4 + \dots = x^2 + 2xy^2 + O(\|(x, y)\|^4). $$

3. **Kubisches Glied ($u^3$):**
   $$ u^3 = \left(x + y^2 - \frac{x^3}{6} + \dots\right)^3 = x^3 + 3x^2y^2 + \dots = x^3 + O(\|(x, y)\|^4). $$

Setzen wir diese Ausdrücke in die Entwicklung für $e^u$ ein:
$$
\begin{aligned}
f(x, y) &= 1 + \left(x + y^2 - \frac{x^3}{6}\right) + \frac{1}{2}\left(x^2 + 2xy^2\right) + \frac{1}{6}\left(x^3\right) + O(\|(x, y)\|^4) \\
&= 1 + x + y^2 - \frac{1}{6}x^3 + \frac{1}{2}x^2 + xy^2 + \frac{1}{6}x^3 + O(\|(x, y)\|^4).
\end{aligned}
$$

Fassen wir die Terme zusammen, kürzt sich der Anteil in $x^3$ weg ($-\frac{1}{6}x^3 + \frac{1}{6}x^3 = 0$). Übrig bleibt das dritte Taylorpolynom $T_3(x, y)$:

$$ T_3(x, y) = 1 + x + \frac{1}{2}x^2 + y^2 + xy^2. $$