

# Answer to A2

Die Jacobimatrix $J_f(x, y)$ einer differenzierbaren Funktion $f: \mathbb{R}^2 \to \mathbb{R}$ ist die $1 \times 2$-Matrix der partiellen Ableitungen erster Ordnung:
$$ J_f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x}(x, y) & \frac{\partial f}{\partial y}(x, y) \end{pmatrix}. $$

Gegeben ist $f(x, y) = e^{u(x, y)}$ mit $u(x, y) = \sin(x) + y^2$. Nach der Kettenregel gilt $\nabla f = e^{u} \cdot \nabla u$. Wir berechnen die beiden Komponentenfunktionen separat:

1. **Partielle Ableitung nach $x$:**
   Da $\frac{\partial}{\partial x}(\sin(x) + y^2) = \cos(x)$, folgt durch Anwendung der Kettenregel:
   $$ \frac{\partial f}{\partial x}(x, y) = e^{\sin(x) + y^2} \cdot \cos(x). $$

2. **Partielle Ableitung nach $y$:**
   Da $\frac{\partial}{\partial y}(\sin(x) + y^2) = 2y$, folgt analog:
   $$ \frac{\partial f}{\partial y}(x, y) = e^{\sin(x) + y^2} \cdot 2y. $$

Zusammengesetzt ergibt sich die Jacobimatrix für alle $(x, y) \in \mathbb{R}^2$:
$$ J_f(x, y) = \begin{pmatrix} \cos(x) e^{\sin(x) + y^2} & 2y e^{\sin(x) + y^2} \end{pmatrix}. $$
\hfill $\square$