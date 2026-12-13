To determine the third Taylor polynomial of the function \( f(x, y) = e^{\sin(x) + y^2} \) at the point \( (0, 0) \), we need to compute the partial derivatives of \( f \) up to the third order and evaluate them at \( (0, 0) \).

### Step 1: Compute the first-order partial derivatives

First, we compute the partial derivatives of \( f \) with respect to \( x \) and \( y \):

\[
\frac{\partial f}{\partial x} = e^{\sin(x) + y^2} \cdot \cos(x)
\]

\[
\frac{\partial f}{\partial y} = e^{\sin(x) + y^2} \cdot 2y
\]

Evaluating these at \( (0, 0) \):

\[
\frac{\partial f}{\partial x}(0, 0) = e^{\sin(0) + 0^2} \cdot \cos(0) = e^0 \cdot 1 = 1
\]

\[
\frac{\partial f}{\partial y}(0, 0) = e^{\sin(0) + 0^2} \cdot 2 \cdot 0 = e^0 \cdot 0 = 0
\]

### Step 2: Compute the second-order partial derivatives

Next, we compute the second-order partial derivatives:

\[
\frac{\partial^2 f}{\partial x^2} = \frac{\partial}{\partial x} \left( e^{\sin(x) + y^2} \cdot \cos(x) \right) = e^{\sin(x) + y^2} \cdot \cos^2(x) - e^{\sin(x) + y^2} \cdot \sin(x)
\]

\[
\frac{\partial^2 f}{\partial x \partial y} = \frac{\partial}{\partial y} \left( e^{\sin(x) + y^2} \cdot \cos(x) \right) = e^{\sin(x) + y^2} \cdot 2y \cdot \cos(x)
\]

\[
\frac{\partial^2 f}{\partial y^2} = \frac{\partial}{\partial y} \left( e^{\sin(x) + y^2} \cdot 2y \right) = e^{\sin(x) + y^2} \cdot 4y^2 + e^{\sin(x) + y^2} \cdot 2
\]

Evaluating these at \( (0, 0) \):

\[
\frac{\partial^2 f}{\partial x^2}(0, 0) = e^{\sin(0) + 0^2} \cdot \cos^2(0) - e^{\sin(0) + 0^2} \cdot \sin(0) = e^0 \cdot 1 - e^0 \cdot 0 = 1
\]

\[
\frac{\partial^2 f}{\partial x \partial y}(0, 0) = e^{\sin(0) + 0^2} \cdot 2 \cdot 0 \cdot \cos(0) = e^0 \cdot 0 \cdot 1 = 0
\]

\[
\frac{\partial^2 f}{\partial y^2}(0, 0) = e^{\sin(0) + 0^2} \cdot 4 \cdot 0^2 + e^{\sin(0) + 0^2} \cdot 2 = e^0 \cdot 0 + e^0 \cdot 2 = 2
\]

### Step 3: Compute the third-order partial derivatives

Finally, we compute the third-order partial derivatives:

\[
\frac{\partial^3 f}{\partial x^3} = \frac{\partial}{\partial x} \left( e^{\sin(x) + y^2} \cdot \cos^2(x) - e^{\sin(x) + y^2} \cdot \sin(x) \right)
\]

\[
\frac{\partial^3 f}{\partial x^2 \partial y} = \frac{\partial}{\partial y} \left( e^{\sin(x) + y^2} \cdot \cos^2(x) - e^{\sin(x) + y^2} \cdot \sin(x) \right)
\]

\[
\frac{\partial^3 f}{\partial x \partial y^2} = \frac{\partial}{\partial x} \left( e^{\sin(x) + y^2} \cdot 2y \cdot \cos(x) \right)
\]

\[
\frac{\partial^3 f}{\partial y^3} = \frac{\partial}{\partial y} \left( e^{\sin(x) + y^2} \cdot 4y^2 + e^{\sin(x) + y^2} \cdot 2 \right)
\]

Evaluating these at \( (0, 0) \):

\[
\frac{\partial^3 f}{\partial x^3}(0, 0) = \frac{\partial}{\partial x} \left( e^{\sin(x) + y^2} \cdot \cos^2(x) - e^{\sin(x) + y^2} \cdot \sin(x) \right) \bigg|_{(0, 0)} = 0
\]

\[
\frac{\partial^3 f}{\partial x^2 \partial y}(0, 0) = \frac{\partial}{\partial y} \left( e^{\sin(x) + y^2} \cdot \cos^2(x) - e^{\sin(x) + y^2} \cdot \sin(x) \right) \bigg|_{(0, 0)} = 0
\]

\[
\frac{\partial^3 f}{\partial x \partial y^2}(0, 0) = \frac{\partial}{\partial x} \left( e^{\sin(x) + y^2} \cdot 2y \cdot \cos(x) \right) \bigg|_{(0, 0)} = 0
\]

\[
\frac{\partial^3 f}{\partial y^3}(0, 0) = \frac{\partial}{\partial y} \left( e^{\sin(x) + y^2} \cdot 4y^2 + e^{\sin(x) + y^2} \cdot 2 \right) \bigg|_{(0, 0)} = 0
\]

### Step 4: Construct the Taylor polynomial

Using the computed partial derivatives, the third Taylor polynomial of \( f \) at \( (0, 0) \) is:

\[
P_3(x, y) = f(0, 0) + \frac{\partial f}{\partial x}(0, 0) \cdot x + \frac{\partial f}{\partial y}(0, 0) \cdot y + \frac{1}{2} \left( \frac{\partial^2 f}{\partial x^2}(0, 0) \cdot x^2 + 2 \frac{\partial^2 f}{\partial x \partial y}(0, 0) \cdot x y + \frac{\partial^2 f}{\partial y^2}(0, 0) \cdot y^2 \right) + \frac{1}{6} \left( \frac{\partial^3 f}{\partial x^3}(0, 0) \cdot x^3 + 3 \frac{\partial^3 f}{\partial x^2 \partial y}(0, 0) \cdot x^2 y + 3 \frac{\partial^3 f}{\partial x \partial y^2}(0, 0) \cdot x y^2 + \frac{\partial^3 f}{\partial y^3}(0, 0) \cdot y^3 \right)
\]

Substituting the values:

\[
P_3(x, y) = e^0 + 1 \cdot x + 0 \cdot y + \frac{1}{2} \left( 1 \cdot x^2 + 2 \cdot 0 \cdot x y + 2 \cdot y^2 \right) + \frac{1}{6} \left( 0 \cdot x^3 + 3 \cdot 0 \cdot x^2 y + 3 \cdot 0 \cdot x y^2 + 0 \cdot y^3 \right)
\]

Simplifying:

\[
P_3(x, y) = 1 + x + \frac{1}{2} x^2 + y^2
\]

### Final Answer

\[
\boxed{1 + x + \frac{1}{2} x^2 + y^2}
\]
