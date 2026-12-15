

Ein Vektorfeld $F \in C^1(\mathbb{R}^3, \mathbb{R}^3)$ ist genau dann konservativ, wenn seine Rotation (Curl) auf dem ganz $\mathbb{R}^3$ identisch null ist, da $\mathbb{R}^3$ einfach zusammenhängend ist. Wir berechnen daher $\nabla \times F$.

Sei $F = (F_1, F_2, F_3)^T$ mit
$$
\begin{aligned}
F_1(x,y,z) &= yz - \log(z^2 + 1)\sin(x), \\
F_2(x,y,z) &= xz, \\
F_3(x,y,z) &= xy + 3y + \frac{2z\cos(x)}{z^2 + 1}.
\end{aligned}
$$

Die Rotation ist definiert durch
$$
\nabla \times F = \begin{pmatrix}
\partial_y F_3 - \partial_z F_2 \\
\partial_z F_1 - \partial_x F_3 \\
\partial_x F_2 - \partial_y F_1
\end{pmatrix}.
$$

Wir betrachten die erste Komponente $(\nabla \times F)_1 = \partial_y F_3 - \partial_z F_2$. Die notwendigen partiellen Ableitungen lauten:
$$
\partial_y F_3(x,y,z) = \partial_y \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = x + 3,
$$
$$
\partial_z F_2(x,y,z) = \partial_z (xz) = x.
$$

Somit ergibt sich:
$$
(\nabla \times F)_1 = (x + 3) - x = 3.
$$

Da $(\nabla \times F)(x,y,z) = (3, \, (\nabla \times F)_2, \, (\nabla \times F)_3)^T \neq \mathbf{0}$ für alle $(x,y,z) \in \mathbb{R}^3$, ist die Rotation von $F$ nicht verschwindend. Folglich kann $F$ kein Potential besitzen und ist somit nicht konservativ.