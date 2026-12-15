

Die Tangentialebene des Graphen von $f(x, y) = e^{\sin(x) + y^2}$ bei einem Punkt $(x_0, y_0)$ ist genau dann horizontal, wenn der Gradient $\nabla f$ an dieser Stelle der Nullvektor ist, also $\nabla f(x_0, y_0) = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$.

Zur Bestimmung des Gradienten berechnen wir die partiellen Ableitungen von $f$:
$$f_x(x, y) = \frac{\partial}{\partial x} e^{\sin(x) + y^2} = e^{\sin(x) + y^2} \cos(x)$$
$$f_y(x, y) = \frac{\partial}{\partial y} e^{\sin(x) + y^2} = e^{\sin(x) + y^2} \cdot 2y$$

Wir setzen beide partiellen Ableitungen gleich null, um die kritischen Punkte zu finden:
1. $e^{\sin(x_0) + y_0^2} \cos(x_0) = 0$
2. $2y_0 e^{\sin(x_0) + y_0^2} = 0$

Da die Exponentialfunktion $e^t$ für alle reellen $t$ strikt positiv ist (insbesondere gilt $e^{\sin(x_0) + y_0^2} > 0$), können wir in beiden Gleichungen durch diesen Faktor dividieren. Das System reduziert sich somit auf:
1. $\cos(x_0) = 0$
2. $2y_0 = 0 \implies y_0 = 0$

Die Gleichung $\cos(x_0) = 0$ ist genau dann erfüllt, wenn $x_0$ ein ungerades Vielfaches von $\frac{\pi}{2}$ ist, d. h. $x_0 = \frac{\pi}{2} + k\pi$ für ein beliebiges $k \in \mathbb{Z}$.

Zusammenfassend ist die Tangentialebene des Graphen von $f$ genau für die folgenden Punkte horizontal:
$$(x_0, y_0) = \left( \frac{\pi}{2} + k\pi, 0 \right), \quad k \in \mathbb{Z}$$