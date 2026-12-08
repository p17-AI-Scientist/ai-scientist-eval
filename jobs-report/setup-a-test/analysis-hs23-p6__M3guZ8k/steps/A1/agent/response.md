

Um das dritte Taylorpolynom von $f(x, y) = e^{\sin(x) + y^2}$ bei $(0, 0)$ zu bestimmen, nutzen wir die bekannten Taylorreihen der Exponential- und der Sinusfunktion:

$$
e^u = 1 + u + \frac{1}{2}u^2 + \frac{1}{6}u^3 + O(\|u\|^4), \quad \sin(x) = x - \frac{1}{6}x^3 + O(x^5).
$$

Setzen wir $u = \sin(x) + y^2$, so ergibt sich für $u$ bis zum Grad 3:
$$
u = \left(x - \frac{1}{6}x^3 + O(x^5)\right) + y^2 = x + y^2 - \frac{1}{6}x^3 + O(\|(x,y)\|^4).
$$

Nun setzen wir diesen Ausdruck in die Reihenentwicklung für $e^u$ ein. Da wir nur das Taylorpolynom bis zum Grad 3 benötigen, können wir bei der Ausmultiplikation alle Terme vom Grad 4 und höher vernachlässigen:

$$
\begin{aligned}
f(x, y) &= e^u \\
&= 1 + \left(x + y^2 - \frac{1}{6}x^3\right) + \frac{1}{2}\left(x + y^2\right)^2 + \frac{1}{6}x^3 + O(\|(x,y)\|^4) \\
&= 1 + x + y^2 - \frac{1}{6}x^3 + \frac{1}{2}\left(x^2 + 2xy^2 + y^4\right) + \frac{1}{6}x^3 + O(\|(x,y)\|^4).
\end{aligned}
$$

Beachten Sie, dass $y^4$ ein Term vierten Grades ist und daher in $O(\|(x,y)\|^4)$ aufgeht. Zudem heben sich die $x^3$-Terme exakt auf:

$$
\begin{aligned}
f(x, y) &= 1 + x + y^2 + \frac{1}{2}x^2 + xy^2 + \left(-\frac{1}{6}x^3 + \frac{1}{6}x^3\right) + O(\|(x,y)\|^4) \\
&= 1 + x + \frac{1}{2}x^2 + y^2 + xy^2 + O(\|(x,y)\|^4).
\end{aligned}
$$

Das dritte Taylorpolynom von $f$ bei $(0, 0)$ lautet somit:
$$
P_3(x, y) = 1 + x + \frac{1}{2}x^2 + y^2 + xy^2.
$$