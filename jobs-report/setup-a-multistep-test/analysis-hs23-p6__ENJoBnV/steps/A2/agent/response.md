

### Lösung für Frage A2

Um die Jacobimatrix der Funktion $f(x, y) = e^{\sin(x) + y^2}$ zu bestimmen, berechnen wir die partiellen Ableitungen erster Ordnung nach den Variablen $x$ und $y$.

Da $f: \mathbb{R}^2 \to \mathbb{R}$ eine skalare Funktion von zwei Variablen ist, ist die Jacobimatrix $J_f(x, y)$ eine $1 \times 2$-Matrix (ein Zeilenvektor), die wie folgt definiert ist:
$$ J_f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x}(x, y) & \frac{\partial f}{\partial y}(x, y) \end{pmatrix}. $$

Wir berechnen die Ableitungen unter Anwendung der Kettenregel. Sei $u(x, y) = \sin(x) + y^2$. Dann gilt $f(x, y) = e^{u(x, y)}$.

**1. Partielle Ableitung nach $x$:**
$$ \frac{\partial f}{\partial x} = \frac{d}{du}(e^u) \cdot \frac{\partial u}{\partial x} = e^u \cdot \cos(x) = e^{\sin(x) + y^2} \cos(x). $$

**2. Partielle Ableitung nach $y$:**
$$ \frac{\partial f}{\partial y} = \frac{d}{du}(e^u) \cdot \frac{\partial u}{\partial y} = e^u \cdot \frac{\partial}{\partial y}(\sin(x) + y^2) = e^{\sin(x) + y^2} \cdot 2y. $$

**Ergebnis:**
Die gesuchte Jacobimatrix ist:
$$ J_f(x, y) = \begin{pmatrix} e^{\sin(x) + y^2} \cos(x) & 2y e^{\sin(x) + y^2} \end{pmatrix}. $$