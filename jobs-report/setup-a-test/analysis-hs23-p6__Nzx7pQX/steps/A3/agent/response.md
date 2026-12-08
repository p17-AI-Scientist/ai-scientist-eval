

Die Tangentialebene des Graphen $z = f(x, y)$ bei einem Punkt $(x_0, y_0, f(x_0, y_0))$ ist genau dann horizontal, wenn der Gradient von $f$ an dieser Stelle verschwindet, d.h. wenn gilt:
$$ \nabla f(x_0, y_0) = \begin{pmatrix} f_x(x_0, y_0) \\ f_y(x_0, y_0) \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}. $$

Aus Aufgabe A2 kennen wir die partiellen Ableitungen von $f$:
$$ f_x(x, y) = e^{\sin(x) + y^2} \cos(x) \quad \text{und} \quad f_y(x, y) = 2y \, e^{\sin(x) + y^2}. $$

Die Bedingung $\nabla f(x_0, y_0) = (0, 0)$ ist äquivalent zu dem folgenden Gleichungssystem:
$$
\begin{cases}
e^{\sin(x_0) + y_0^2} \cos(x_0) = 0, \\
2y_0 \, e^{\sin(x_0) + y_0^2} = 0.
\end{cases}
$$

Da die Exponentialfunktion $u \mapsto e^u$ für alle $u \in \mathbb{R}$ strikt positiv ist, gilt insbesondere $e^{\sin(x_0) + y_0^2} > 0$. Wir können diese Faktoren in beiden Gleichungen sicher durch sie dividieren bzw. kürzen. Das System reduziert sich somit auf:
$$
\begin{cases}
\cos(x_0) = 0, \\
2y_0 = 0.
\end{cases}
$$

Die zweite Gleichung liefert unmittelbar $y_0 = 0$. Die erste Gleichung $\cos(x_0) = 0$ ist genau dann erfüllt, wenn $x_0$ eine Nullstelle der Kosinusfunktion ist, also genau dann, wenn
$$ x_0 = \frac{\pi}{2} + k\pi \quad \text{für ein } k \in \mathbb{Z}. $$

Folglich ist die Tangentialebene des Graphen von $f$ genau an den Stellen
$$ (x_0, y_0) = \left( \frac{\pi}{2} + k\pi, \, 0 \right), \quad k \in \mathbb{Z}, $$
horizontal.