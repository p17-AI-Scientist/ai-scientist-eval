

```markdown
Zunächst berechnen wir die partiellen Ableitungen erster Ordnung, um den Gradienten zu bestimmen. Die Funktion ist gegeben durch $f(x, y) = \sin(x) \cos(y)$.

Die Ableitung nach $x$ ist:
$$ \frac{\partial f}{\partial x} (x, y) = \cos(x) \cos(y) $$

Die Ableitung nach $y$ ist:
$$ \frac{\partial f}{\partial y} (x, y) = \sin(x) \cdot (-\sin(y)) = -\sin(x) \sin(y) $$

Der Gradient von $f$ ist demnach:
$$ \nabla f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x} \\ \frac{\partial f}{\partial y} \end{pmatrix} = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix} $$

Im Anschluss berechnen wir die partiellen Ableitungen zweiter Ordnung für die Hessische Matrix.

Ableitung von $\frac{\partial f}{\partial x}$ nach $x$:
$$ \frac{\partial^2 f}{\partial x^2} = \frac{\partial}{\partial x} (\cos(x) \cos(y)) = -\sin(x) \cos(y) $$

Ableitung von $\frac{\partial f}{\partial y}$ nach $y$:
$$ \frac{\partial^2 f}{\partial y^2} = \frac{\partial}{\partial y} (-\sin(x) \sin(y)) = -\sin(x) \cos(y) $$

Gemischte Ableitung von $\frac{\partial f}{\partial x}$ nach $y$:
$$ \frac{\partial^2 f}{\partial y \partial x} = \frac{\partial}{\partial y} (\cos(x) \cos(y)) = \cos(x) (-\sin(y)) = -\cos(x) \sin(y) $$

Gemischte Ableitung von $\frac{\partial f}{\partial y}$ nach $x$:
$$ \frac{\partial^2 f}{\partial x \partial y} = \frac{\partial}{\partial x} (-\sin(x) \sin(y)) = -\cos(x) \sin(y) $$

Die gemischten Ableitungen sind gleich, was mit dem Satz von Schwarz übereinstimmt. Die Hessische Matrix $H_f(x, y)$ ist somit:

$$ H_f(x, y) = \begin{pmatrix} \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\ \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2} \end{pmatrix} = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$
```