

Um zu zeigen, dass das Vektorfeld $F$ nicht konservativ ist, genügt es, nachzuweisen, dass die Rotation $\nabla \times F$ nicht das Nullvektorfeld ist.

Das Vektorfeld ist gegeben durch $F = (F_1, F_2, F_3)$ mit den Komponenten:
$$ F_1(x, y, z) = yz - \log(z^2 + 1)\sin(x), $$
$$ F_2(x, y, z) = xz, $$
$$ F_3(x, y, z) = xy + 3y + \frac{2z\cos(x)}{z^2 + 1}. $$

Die Rotation von $F$ ist definiert als:
$$ \nabla \times F = \begin{pmatrix} \frac{\partial F_3}{\partial y} - \frac{\partial F_2}{\partial z} \\ \frac{\partial F_1}{\partial z} - \frac{\partial F_3}{\partial x} \\ \frac{\partial F_2}{\partial x} - \frac{\partial F_1}{\partial y} \end{pmatrix}. $$

Ein notwendiges Kriterium dafür, dass ein Vektorfeld auf einem offenen Gebiet konservativ ist, lautet, dass seine Rotation identisch verschwindet. Wir berechnen daher die erste Komponente von $\nabla \times F$:

$$ \frac{\partial F_3}{\partial y} = \frac{\partial}{\partial y} \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = x + 3, $$
$$ \frac{\partial F_2}{\partial z} = \frac{\partial}{\partial z} (xz) = x. $$

Somit erhält man für die erste Komponente der Rotation:
$$ (\nabla \times F)_1 = \frac{\partial F_3}{\partial y} - \frac{\partial F_2}{\partial z} = (x + 3) - x = 3. $$

Da $(\nabla \times F)_1 = 3 \neq 0$ für alle $(x, y, z) \in \mathbb{R}^3$ gilt, ist $\nabla \times F \neq \mathbf{0}$. 

Damit ist gezeigt, dass $F$ nicht konservativ ist.