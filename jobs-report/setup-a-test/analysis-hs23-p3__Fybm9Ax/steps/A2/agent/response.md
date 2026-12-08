

Wir berechnen die partiellen Ableitungen von $f(x, y) = \sin(x) \cos(y)$, um Gradient und Hessische Matrix zu bestimmen.

### Partielle Ableitungen erster Ordnung

Zuerst differenzieren wir nach $x$ (unter Beachtung der Produktregel, wobei $\cos(y)$ als Konstante gilt):
$$ \frac{\partial f}{\partial x}(x, y) = \cos(x) \cos(y) $$

Anschließend differenzieren wir nach $y$:
$$ \frac{\partial f}{\partial y}(x, y) = \sin(x) (-\sin(y)) = -\sin(x) \sin(y) $$

Damit ergibt sich der Gradient:
$$ \nabla f(x, y) = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix} $$

### Partielle Ableitungen zweiter Ordnung

Für die Hessische Matrix benötigen wir die Ableitungen der ersten Ableitungen:

1.  Ableitung von $\frac{\partial f}{\partial x}$ nach $x$:
    $$ \frac{\partial^2 f}{\partial x^2}(x, y) = \frac{\partial}{\partial x}(\cos(x) \cos(y)) = -\sin(x) \cos(y) $$

2.  Ableitung von $\frac{\partial f}{\partial x}$ nach $y$:
    $$ \frac{\partial^2 f}{\partial x \partial y}(x, y) = \frac{\partial}{\partial y}(\cos(x) \cos(y)) = \cos(x) (-\sin(y)) = -\cos(x) \sin(y) $$

3.  Ableitung von $\frac{\partial f}{\partial y}$ nach $x$:
    $$ \frac{\partial^2 f}{\partial y \partial x}(x, y) = \frac{\partial}{\partial x}(-\sin(x) \sin(y)) = -\cos(x) \sin(y) $$

4.  Ableitung von $\frac{\partial f}{\partial y}$ nach $y$:
    $$ \frac{\partial^2 f}{\partial y^2}(x, y) = \frac{\partial}{\partial y}(-\sin(x) \sin(y)) = -\sin(x) \cos(y) $$

### Hessische Matrix

Die Hessische Matrix $H_f(x, y)$ setzt sich aus diesen Werten zusammen:
$$ H_f(x, y) = \begin{pmatrix} \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\ \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2} \end{pmatrix} = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$