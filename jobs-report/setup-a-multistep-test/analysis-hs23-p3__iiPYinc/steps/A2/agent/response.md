

Um den Gradienten und die Hessische Matrix der Funktion $f(x, y) = \sin(x) \cos(y)$ zu berechnen, bestimmen wir die partiellen Ableitungen erster und zweiter Ordnung.

### 1. Der Gradient

Der Gradient $\nabla f(x, y)$ ist der Vektor der ersten partiellen Ableitungen:
$$ \nabla f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x}(x, y) \\ \frac{\partial f}{\partial y}(x, y) \end{pmatrix} $$

Berechnung der partiellen Ableitungen:
*   Die Ableitung nach $x$ (wobei $y$ als konstant behandelt wird):
    $$ \frac{\partial f}{\partial x}(x, y) = \frac{d}{dx}(\sin(x)) \cdot \cos(y) = \cos(x) \cos(y) $$
*   Die Ableitung nach $y$ (wobei $x$ als konstant behandelt wird):
    $$ \frac{\partial f}{\partial y}(x, y) = \sin(x) \cdot \frac{d}{dy}(\cos(y)) = -\sin(x) \sin(y) $$

Somit ist der Gradient:
$$ \nabla f(x, y) = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix} $$

### 2. Die Hessische Matrix

Die Hessische Matrix $H_f(x, y)$ (oder $D^2f(x, y)$) ist die Matrix der zweiten partiellen Ableitungen:
$$ H_f(x, y) = \begin{pmatrix} \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\ \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2} \end{pmatrix} $$

Da $f$ eine $C^\infty$-Funktion ist, gilt nach dem Satz von Schwarz $\frac{\partial^2 f}{\partial x \partial y} = \frac{\partial^2 f}{\partial y \partial x}$. Wir berechnen die einzelnen Komponenten durch Ableitung der ersten Ableitungen:

1.  Ableitung nach $x$ der Ableitung nach $x$:
    $$ \frac{\partial^2 f}{\partial x^2}(x, y) = \frac{\partial}{\partial x}(\cos(x) \cos(y)) = -\sin(x) \cos(y) $$

2.  Gemischte Ableitung (nach $y$ dann nach $x$):
    $$ \frac{\partial^2 f}{\partial x \partial y}(x, y) = \frac{\partial}{\partial y}(\cos(x) \cos(y)) = \cos(x) \cdot (-\sin(y)) = -\cos(x) \sin(y) $$

3.  Gemischte Ableitung (nach $x$ dann nach $y$):
    $$ \frac{\partial^2 f}{\partial y \partial x}(x, y) = \frac{\partial}{\partial x}(-\sin(x) \sin(y)) = -\cos(x) \sin(y) $$
    (Wie erwartet gleich der vorherigen Ableitung.)

4.  Ableitung nach $y$ der Ableitung nach $y$:
    $$ \frac{\partial^2 f}{\partial y^2}(x, y) = \frac{\partial}{\partial y}(-\sin(x) \sin(y)) = -\sin(x) \cos(y) $$

Einsetzen in die Matrixform ergibt:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$