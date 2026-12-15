To compute the gradient and the Hessian of the function \( f(x, y) = \sin(x) \cos(y) \), we follow these steps:

### Gradient of \( f \)

The gradient of \( f \) is given by the vector of its first-order partial derivatives:

\[
\nabla f = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right)
\]

1. **Partial derivative with respect to \( x \):**

\[
\frac{\partial f}{\partial x} = \frac{\partial}{\partial x} \left( \sin(x) \cos(y) \right) = \cos(x) \cos(y)
\]

2. **Partial derivative with respect to \( y \):**

\[
\frac{\partial f}{\partial y} = \frac{\partial}{\partial y} \left( \sin(x) \cos(y) \right) = -\sin(x) \sin(y)
\]

Thus, the gradient of \( f \) is:

\[
\nabla f = \left( \cos(x) \cos(y), -\sin(x) \sin(y) \right)
\]

### Hessian of \( f \)

The Hessian of \( f \) is the matrix of its second-order partial derivatives:

\[
H(f) = \begin{pmatrix}
\frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\
\frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2}
\end{pmatrix}
\]

1. **Second partial derivative with respect to \( x^2 \):**

\[
\frac{\partial^2 f}{\partial x^2} = \frac{\partial}{\partial x} \left( \cos(x) \cos(y) \right) = -\sin(x) \cos(y)
\]

2. **Mixed partial derivative with respect to \( x \) and \( y \):**

\[
\frac{\partial^2 f}{\partial x \partial y} = \frac{\partial}{\partial y} \left( \cos(x) \cos(y) \right) = -\cos(x) \sin(y)
\]

3. **Mixed partial derivative with respect to \( y \) and \( x \):**

\[
\frac{\partial^2 f}{\partial y \partial x} = \frac{\partial}{\partial x} \left( -\sin(x) \sin(y) \right) = -\cos(x) \sin(y)
\]

4. **Second partial derivative with respect to \( y^2 \):**

\[
\frac{\partial^2 f}{\partial y^2} = \frac{\partial}{\partial y} \left( -\sin(x) \sin(y) \right) = -\sin(x) \cos(y)
\]

Thus, the Hessian of \( f \) is:

\[
H(f) = \begin{pmatrix}
-\sin(x) \cos(y) & -\cos(x) \sin(y) \\
-\cos(x) \sin(y) & -\sin(x) \cos(y)
\end{pmatrix}
\]

### Final Answer

\[
\boxed{
\begin{aligned}
\nabla f &= \left( \cos(x) \cos(y), -\sin(x) \sin(y) \right) \\
H(f) &= \begin{pmatrix}
-\sin(x) \cos(y) & -\cos(x) \sin(y) \\
-\cos(x) \sin(y) & -\sin(x) \cos(y)
\end{pmatrix}
\end{aligned}
}
\]
