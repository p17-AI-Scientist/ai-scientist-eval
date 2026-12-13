Um den Gradienten und die Hessische der Funktion \( f(x, y) = \sin(x) \cos(y) \) zu berechnen, gehen wir wie folgt vor:

### Gradient von \( f \)

Der Gradient von \( f \) ist ein Vektor, der die partiellen Ableitungen von \( f \) nach \( x \) und \( y \) enthält:

\[
\nabla f = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right)
\]

1. **Partielle Ableitung nach \( x \)**:
   \[
   \frac{\partial f}{\partial x} = \frac{\partial}{\partial x} \left( \sin(x) \cos(y) \right) = \cos(x) \cos(y)
   \]

2. **Partielle Ableitung nach \( y \)**:
   \[
   \frac{\partial f}{\partial y} = \frac{\partial}{\partial y} \left( \sin(x) \cos(y) \right) = -\sin(x) \sin(y)
   \]

Somit lautet der Gradient von \( f \):

\[
\nabla f = \left( \cos(x) \cos(y), -\sin(x) \sin(y) \right)
\]

### Hessische von \( f \)

Die Hessische von \( f \) ist eine Matrix, die die zweiten partiellen Ableitungen von \( f \) enthält:

\[
H(f) = \begin{pmatrix}
\frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\
\frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2}
\end{pmatrix}
\]

1. **Zweite partielle Ableitung nach \( x^2 \)**:
   \[
   \frac{\partial^2 f}{\partial x^2} = \frac{\partial}{\partial x} \left( \cos(x) \cos(y) \right) = -\sin(x) \cos(y)
   \]

2. **Gemischte partielle Ableitung nach \( x \) und \( y \)**:
   \[
   \frac{\partial^2 f}{\partial x \partial y} = \frac{\partial}{\partial y} \left( \cos(x) \cos(y) \right) = -\cos(x) \sin(y)
   \]
   \[
   \frac{\partial^2 f}{\partial y \partial x} = \frac{\partial}{\partial x} \left( -\sin(x) \sin(y) \right) = -\cos(x) \sin(y)
   \]

3. **Zweite partielle Ableitung nach \( y^2 \)**:
   \[
   \frac{\partial^2 f}{\partial y^2} = \frac{\partial}{\partial y} \left( -\sin(x) \sin(y) \right) = -\sin(x) \cos(y)
   \]

Somit lautet die Hessische von \( f \):

\[
H(f) = \begin{pmatrix}
-\sin(x) \cos(y) & -\cos(x) \sin(y) \\
-\cos(x) \sin(y) & -\sin(x) \cos(y)
\end{pmatrix}
\]
