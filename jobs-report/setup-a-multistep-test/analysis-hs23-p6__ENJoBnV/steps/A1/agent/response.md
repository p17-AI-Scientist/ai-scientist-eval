

### Lösung für Frage A1

Um das dritte Taylorpolynom von $f(x, y) = e^{\sin(x) + y^2}$ bei $(0, 0)$ zu bestimmen, nutzen wir die Komposition der bekannten Taylorreihen von $\sin(x)$ und $e^u$. Wir arbeiten mit der Landau-Symbolik, um Terme vom Gesamtgrad $\ge 4$ systematisch zu vernachlässigen.

**Schritt 1: Entwicklung des Exponenten**
Die Taylorreihe von $\sin(x)$ bei $0$ bis zum Grad 3 lautet:
$$ \sin(x) = x - \frac{x^3}{6} + O(x^5). $$
Da $y^2$ bereits vom Grad 2 ist, erhalten wir für den Exponenten $u(x, y) = \sin(x) + y^2$:
$$ u(x, y) = x + y^2 - \frac{x^3}{6} + O(\|(x, y)\|^4). $$

**Schritt 2: Entwicklung der Exponentialfunktion**
Die Taylorreihe von $e^u$ bei $0$ bis zum Grad 3 ist:
$$ e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + O(u^4). $$
Da $u = O(\|(x, y)\|)$, entspricht der Restterm $O(u^4)$ exakt allen Termen vom Gesamtgrad $\ge 4$ in $x$ und $y$. Wir berechnen die Potenzen von $u$ und halten nur Terme bis Grad 3 fest:
\begin{align*}
u &= x + y^2 - \frac{x^3}{6} + O(\|(x, y)\|^4), \\
u^2 &= \left(x + y^2 - \frac{x^3}{6} + O(\|(x, y)\|^4)\right)^2 = x^2 + 2xy^2 + O(\|(x, y)\|^4), \\
u^3 &= \left(x + y^2 - \frac{x^3}{6} + O(\|(x, y)\|^4)\right)^3 = x^3 + O(\|(x, y)\|^4).
\end{align*}

**Schritt 3: Zusammensetzen und Vereinfachen**
Einsetzen in die Exponentialreihe liefert:
\begin{align*}
f(x, y) &= 1 + \left(x + y^2 - \frac{x^3}{6}\right) + \frac{1}{2}\left(x^2 + 2xy^2\right) + \frac{1}{6}\left(x^3\right) + O(\|(x, y)\|^4) \\
&= 1 + x + y^2 - \frac{x^3}{6} + \frac{1}{2}x^2 + xy^2 + \frac{1}{6}x^3 + O(\|(x, y)\|^4).
\end{align*}
Die kubischen Terme in $x^3$ heben sich exakt auf:
$$ -\frac{x^3}{6} + \frac{x^3}{6} = 0. $$
Sortieren nach den Potenzen von $x$ und $y$ ergibt das gesuchte Polynom dritten Grades.

**Ergebnis:**
Das dritte Taylorpolynom von $f$ bei $(0, 0)$ lautet:
$$ T_3(x, y) = 1 + x + \frac{1}{2}x^2 + y^2 + xy^2. $$