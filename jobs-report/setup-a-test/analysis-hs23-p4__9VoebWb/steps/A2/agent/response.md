

```markdown
Ein Vektorfeld auf dem einfach zusammenhängenden Gebiet $\mathbb{R}^3$ ist genau dann konservativ, wenn seine Rotation identisch verschwindet. Wir nutzen die Linearität des Rotationsoperators:
$$ \nabla \times H = \nabla \times (F + \lambda G) = \nabla \times F + \lambda (\nabla \times G). $$

Aus Teil A1 haben wir bereits berechnet, dass die Rotation von $F$ lautet:
$$ \nabla \times F = \begin{pmatrix} 3 \\ 0 \\ 0 \end{pmatrix}. $$

Für das Vektorfeld $G(x, y, z) = (0, z, 0)^\top$ bestimmen wir die Rotation:
$$ \nabla \times G = \begin{pmatrix} \frac{\partial G_3}{\partial y} - \frac{\partial G_2}{\partial z} \\ \frac{\partial G_1}{\partial z} - \frac{\partial G_3}{\partial x} \\ \frac{\partial G_2}{\partial x} - \frac{\partial G_1}{\partial y} \end{pmatrix} = \begin{pmatrix} 0 - 1 \\ 0 - 0 \\ 0 - 0 \end{pmatrix} = \begin{pmatrix} -1 \\ 0 \\ 0 \end{pmatrix}. $$

Setzt man dies in die lineare Beziehung ein, erhält man:
$$ \nabla \times H = \begin{pmatrix} 3 \\ 0 \\ 0 \end{pmatrix} + \lambda \begin{pmatrix} -1 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 3 - \lambda \\ 0 \\ 0 \end{pmatrix}. $$

$H$ ist genau dann konservativ, wenn $\nabla \times H = \vec{0}$ gilt. Dies ist genau dann erfüllt, wenn die erste Komponente verschwindet:
$$ 3 - \lambda = 0 \quad \iff \quad \lambda = 3. $$

Somit ist $H = F + 3G$ ein konservatives Vektorfeld.
```