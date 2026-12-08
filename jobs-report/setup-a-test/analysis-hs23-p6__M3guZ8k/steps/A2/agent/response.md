

Um die Jacobimatrix der Funktion $f(x, y) = e^{\sin(x) + y^2}$ zu bestimmen, berechnen wir die partiellen Ableitungen von $f$ nach $x$ und nach $y$. Da $f$ eine skalare Funktion auf $\mathbb{R}^2$ ist, besteht die Jacobimatrix $J_f(x, y)$ aus den ersten partiellen Ableitungen, angeordnet in einer Zeile (dargestellt als $1 \times 2$-Matrix):

$$
J_f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x}(x, y) & \frac{\partial f}{\partial y}(x, y) \end{pmatrix}.
$$

Wir verwenden zur Berechnung die Kettenregel. Sei $u(x, y) = \sin(x) + y^2$, dann ist $f(x, y) = e^{u(x, y)}$. Die Ableitung von $e^u$ ist stets $e^u \cdot u'$.

1.  **Partielle Ableitung nach $x$:**
    Hier wird $y$ als Konstante behandelt.
    $$
    \frac{\partial f}{\partial x} = e^{\sin(x) + y^2} \cdot \frac{\partial}{\partial x}(\sin(x) + y^2) = e^{\sin(x) + y^2} \cdot \cos(x).
    $$

2.  **Partielle Ableitung nach $y$:**
    Hier wird $x$ als Konstante behandelt.
    $$
    \frac{\partial f}{\partial y} = e^{\sin(x) + y^2} \cdot \frac{\partial}{\partial y}(\sin(x) + y^2) = e^{\sin(x) + y^2} \cdot 2y.
    $$

Durch Einsetzen dieser Ausdrücke in die Matrixform erhalten wir das Ergebnis:

$$
J_f(x, y) = \begin{pmatrix} e^{\sin(x) + y^2} \cos(x) & 2y e^{\sin(x) + y^2} \end{pmatrix}.
$$