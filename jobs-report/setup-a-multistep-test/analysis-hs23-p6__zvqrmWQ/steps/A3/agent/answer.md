To determine for which \( (x_0, y_0) \in \mathbb{R}^2 \) the tangent plane of the graph of \( f(x, y) = e^{\sin(x) + y^2} \) at \( (x_0, y_0) \) is horizontal, we need to find the points where the gradient of \( f \) is zero. The gradient of \( f \) is given by the Jacobian matrix:

\[
\nabla f(x, y) = \left( \frac{\partial f}{\partial x}, \frac{\partial f}{\partial y} \right) = \left( e^{\sin(x) + y^2} \cos(x), 2y e^{\sin(x) + y^2} \right)
\]

For the tangent plane to be horizontal, both partial derivatives must be zero:

\[
\frac{\partial f}{\partial x}(x_0, y_0) = 0 \quad \text{and} \quad \frac{\partial f}{\partial y}(x_0, y_0) = 0
\]

This gives us the system of equations:

\[
e^{\sin(x_0) + y_0^2} \cos(x_0) = 0
\]

\[
2y_0 e^{\sin(x_0) + y_0^2} = 0
\]

Since \( e^{\sin(x_0) + y_0^2} \) is always positive, the first equation simplifies to:

\[
\cos(x_0) = 0
\]

The second equation simplifies to:

\[
y_0 = 0
\]

The solutions to \( \cos(x_0) = 0 \) are:

\[
x_0 = \frac{\pi}{2} + k\pi \quad \text{for any integer } k
\]

Therefore, the points \( (x_0, y_0) \) where the tangent plane is horizontal are:

\[
\left( \frac{\pi}{2} + k\pi, 0 \right) \quad \text{for any integer } k
\]

### Final Answer

\[
\boxed{\left( \frac{\pi}{2} + k\pi, 0 \right) \text{ für alle } k \in \mathbb{Z}}
\]
