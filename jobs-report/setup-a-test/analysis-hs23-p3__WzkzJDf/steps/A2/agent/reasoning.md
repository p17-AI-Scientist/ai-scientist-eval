The user wants me to solve Question A2 of an exam problem.

**Problem:**
Function $f(x, y) = \sin(x) \cos(y)$ defined on $(-3, 3) \times (-3, 3)$.
Task: Calculate the gradient and the Hessian matrix for all $(x, y)$ in the domain.

**Step 1: Calculate partial derivatives.**
$f(x, y) = \sin(x) \cos(y)$

First partial derivatives:
$\frac{\partial f}{\partial x} = \cos(x) \cos(y)$
$\frac{\partial f}{\partial y} = \sin(x) (-\sin(y)) = -\sin(x) \sin(y)$

The gradient is $\nabla f(x, y) = \begin{pmatrix} \frac{\partial f}{\partial x} \\ \frac{\partial f}{\partial y} \end{pmatrix} = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix}$.

Second partial derivatives:
$\frac{\partial^2 f}{\partial x^2} = \frac{\partial}{\partial x} (\cos(x) \cos(y)) = -\sin(x) \cos(y)$
$\frac{\partial^2 f}{\partial x \partial y} = \frac{\partial}{\partial y} (\cos(x) \cos(y)) = \cos(x) (-\sin(y)) = -\cos(x) \sin(y)$
$\frac{\partial^2 f}{\partial y \partial x} = \frac{\partial}{\partial x} (-\sin(x) \sin(y)) = -\cos(x) \sin(y)$ (Matches, which is expected for $C^2$ functions)
$\frac{\partial^2 f}{\partial y^2} = \frac{\partial}{\partial y} (-\sin(x) \sin(y)) = -\sin(x) \cos(y)$

**Step 2: Formulate the Hessian.**
The Hessian matrix $H_f(x, y)$ is:
$H_f(x, y) = \begin{pmatrix} \frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x \partial y} \\ \frac{\partial^2 f}{\partial y \partial x} & \frac{\partial^2 f}{\partial y^2} \end{pmatrix}$

Substituting the calculated derivatives:
$H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix}$

**Formatting the output:**
I need to write this in Markdown at `/app/answers/A2.md`. The prompt asks for rigorous reasoning, but for a calculation question like this, showing the steps of differentiation is the reasoning.

Structure:
1. Define Gradient.
2. Compute first derivatives.
3. Write Gradient vector.
4. Define Hessian.
5. Compute second derivatives.
6. Write Hessian matrix.

Let's double check the derivatives.
$f = \sin x \cos y$
$f_x = \cos x \cos y$
$f_y = -\sin x \sin y$
$f_{xx} = -\sin x \cos y$
$f_{xy} = -\cos x \sin y$
$f_{yy} = -\sin x \cos y$

Looks correct.

**Drafting the response:**
```markdown
Zunächst berechnen wir die partiellen Ableitungen erster Ordnung.

Die Funktion ist gegeben durch $f(x, y) = \sin(x) \cos(y)$.

Die Ableitung nach $x$ ergibt:
$$ \frac{\partial f}{\partial x} (x, y) = \frac{d}{dx}(\sin(x)) \cdot \cos(y) = \cos(x) \cos(y) $$

Die Ableitung nach $y$ ergibt:
$$ \frac{\partial f}{\partial y} (x, y) = \sin(x) \cdot \frac{d}{dy}(\cos(y)) = \sin(x) \cdot (-\sin(y)) = -\sin(x) \sin(y) $$

Damit ist der Gradient von $f$ an der Stelle $(x, y)$:
$$ \nabla f(x, y) = \begin{pmatrix} \cos(x) \cos(y) \\ -\sin(x) \sin(y) \end{pmatrix} $$

Nun berechnen wir die partiellen Ableitungen zweiter Ordnung für die Hessische Matrix.

$$ \frac{\partial^2 f}{\partial x^2} = \frac{\partial}{\partial x}(\cos(x) \cos(y)) = -\sin(x) \cos(y) $$
$$ \frac{\partial^2 f}{\partial y^2} = \frac{\partial}{\partial y}(-\sin(x) \sin(y)) = -\sin(x) \cos(y) $$
$$ \frac{\partial^2 f}{\partial x \partial y} = \frac{\partial}{\partial y}(\cos(x) \cos(y)) = \cos(x) (-\sin(y)) = -\cos(x) \sin(y) $$
$$ \frac{\partial^2 f}{\partial y \partial x} = \frac{\partial}{\partial x}(-\sin(x) \sin(y)) = -\cos(x) \sin(y) $$

Die gemischten Ableitungen sind gleich, was aufgrund der Stetigkeit der zweiten Ableitungen (da $f$ eine $C^\infty$-Funktion ist, wie in A1 gezeigt) zu erwarten war (Satz von Schwarz).

Die Hessische Matrix $H_f(x, y)$ ist somit:
$$ H_f(x, y) = \begin{pmatrix} -\sin(x) \cos(y) & -\cos(x) \sin(y) \\ -\cos(x) \sin(y) & -\sin(x) \cos(y) \end{pmatrix} $$
```

This looks complete and correct for the points allocated.

Final check of the question requirements:
- "Berechnen Sie für alle $(x, y)$ im Definitionsbereich von $f$ den Gradienten und die Hessische von $f$."
- Output to `/app/answers/A2.md`.
- Markdown with LaTeX.

The logic holds. I will produce the content now.
