

Um die Jacobimatrix der Funktion $f: \mathbb{R}^2 \to \mathbb{R}$ mit $f(x, y) = e^{\sin(x) + y^2}$ zu bestimmen, berechnen wir die partiellen Ableitungen nach $x$ und $y$. 

Für eine skalare Funktion $f: \mathbb{R}^2 \to \mathbb{R}$ ist die Jacobimatrix $J_f$ eine $1 \times 2$-Matrix (ein Zeilenvektor), die die Gradientenkomponenten enthält:

$$ J_f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x}(x, y) & \frac{\partial f}{\partial y}(x, y) \end{pmatrix} $$

Wir verwenden die Kettenregel zur Differentiation. Wir betrachten den Exponenten als innere Funktion $u(x, y) = \sin(x) + y^2$ und die Exponentialfunktion als äußere Funktion.

**1. Partielle Ableitung nach $x$:**
Wir leiten $f$ nach $x$ ab, wobei $y$ als konstant betrachtet wird:
$$ \frac{\partial f}{\partial x}(x, y) = \frac{\partial}{\partial x} \left( e^{\sin(x) + y^2} \right) = e^{\sin(x) + y^2} \cdot \frac{\partial}{\partial x}(\sin(x) + y^2) $$
Da $\frac{\partial}{\partial x}(\sin(x)) = \cos(x)$ und $\frac{\partial}{\partial x}(y^2) = 0$, erhalten wir:
$$ \frac{\partial f}{\partial x}(x, y) = e^{\sin(x) + y^2} \cos(x) $$

**2. Partielle Ableitung nach $y$:**
Wir leiten $f$ nach $y$ ab, wobei $x$ als konstant betrachtet wird:
$$ \frac{\partial f}{\partial y}(x, y) = \frac{\partial}{\partial y} \left( e^{\sin(x) + y^2} \right) = e^{\sin(x) + y^2} \cdot \frac{\partial}{\partial y}(\sin(x) + y^2) $$
Da $\frac{\partial}{\partial y}(\sin(x)) = 0$ und $\frac{\partial}{\partial y}(y^2) = 2y$, erhalten wir:
$$ \frac{\partial f}{\partial y}(x, y) = e^{\sin(x) + y^2} \cdot 2y = 2y e^{\sin(x) + y^2} $$

**Ergebnis:**
Zusammengesetzt ergibt sich die Jacobimatrix:

$$ J_f(x, y) = \begin{pmatrix} e^{\sin(x) + y^2} \cos(x) & 2y e^{\sin(x) + y^2} \end{pmatrix} $$

Oder unter Ausklammern des Exponentialterms:
$$ J_f(x, y) = e^{\sin(x) + y^2} \begin{pmatrix} \cos(x) & 2y \end{pmatrix} $$