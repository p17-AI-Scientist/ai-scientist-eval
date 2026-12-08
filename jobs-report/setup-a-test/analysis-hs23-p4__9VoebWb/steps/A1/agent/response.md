

```markdown
Um zu zeigen, dass das Vektorfeld $F$ nicht konservativ ist, genügt es nachzuweisen, dass die Rotation von $F$ nicht identisch null ist. Auf $\mathbb{R}^3$ ist ein Vektorfeld genau dann konservativ, wenn seine Rotation verschwindet.

Sei $F = \begin{pmatrix} P \\ Q \\ R \end{pmatrix}$ mit
$$ P(x, y, z) = yz - \log(z^2 + 1)\sin(x), $$
$$ Q(x, y, z) = xz, $$
$$ R(x, y, z) = xy + 3y + \frac{2z\cos(x)}{z^2 + 1}. $$

Die Rotation berechnet sich zu
$$ \nabla \times F = \begin{pmatrix} \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z} \\ \frac{\partial P}{\partial z} - \frac{\partial R}{\partial x} \\ \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \end{pmatrix}. $$

Wir betrachten die erste Komponente der Rotation:
$$ \frac{\partial R}{\partial y} = \frac{\partial}{\partial y}\left(xy + 3y + \frac{2z\cos(x)}{z^2 + 1}\right) = x + 3, $$
$$ \frac{\partial Q}{\partial z} = \frac{\partial}{\partial z}(xz) = x. $$

Daraus folgt für die erste Komponente:
$$ (\nabla \times F)_1 = \frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z} = (x + 3) - x = 3. $$

Da die erste Komponente der Rotation konstant $3$ ist, gilt insgesamt
$$ \nabla \times F = \begin{pmatrix} 3 \\ 0 \\ 0 \end{pmatrix} \neq \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}. $$
(Anmerkung: Die zweite und dritte Komponente der Rotation sind tatsächlich null, doch bereits die nicht-verschwindende erste Komponente reicht aus.)

Da $\nabla \times F \neq \vec{0}$, ist das Vektorfeld $F$ nicht konservativ.
```