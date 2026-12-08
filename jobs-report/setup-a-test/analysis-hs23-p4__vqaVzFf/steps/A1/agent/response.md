

Um zu zeigen, dass das gegebene Vektorfeld $F$ nicht konservativ ist, berechnen wir seine Rotation $\nabla \times F$. Da die Definitionsmenge $\mathbb{R}^3$ offen und einfach zusammenhängend ist und $F$ auf ganz $\mathbb{R}^3$ stetig differenzierbar ($C^1$) ist, gilt der folgende notwendige und hinreichende Satz: Ein Vektorfeld auf $\mathbb{R}^3$ ist genau dann konservativ, wenn seine Rotation identisch null ist.

Wir zerlegen $F$ in seine Komponenten $F = (F_1, F_2, F_3)$ mit
$$
\begin{aligned}
F_1(x,y,z) &= yz - \log(z^2 + 1)\sin(x), \\
F_2(x,y,z) &= xz, \\
F_3(x,y,z) &= xy + 3y + \frac{2z\cos(x)}{z^2 + 1}.
\end{aligned}
$$
Die Rotation wird komponentenweise durch
$$
\nabla \times F = \begin{pmatrix} 
\frac{\partial F_3}{\partial y} - \frac{\partial F_2}{\partial z} \\[8pt]
\frac{\partial F_1}{\partial z} - \frac{\partial F_3}{\partial x} \\[8pt]
\frac{\partial F_2}{\partial x} - \frac{\partial F_1}{\partial y}
\end{pmatrix}
$$
berechnet. 

Wir bestimmen zunächst die erste Komponente:
$$
\frac{\partial F_3}{\partial y} = \frac{\partial}{\partial y}\left(xy + 3y + \frac{2z\cos(x)}{z^2 + 1}\right) = x + 3,
$$
$$
\frac{\partial F_2}{\partial z} = \frac{\partial}{\partial z}(xz) = x.
$$
Damit ergibt sich für die $x$-Komponente der Rotation:
$$
(\nabla \times F)_1 = (x + 3) - x = 3.
$$

Da $(\nabla \times F)_1 = 3 \neq 0$ für alle $(x,y,z) \in \mathbb{R}^3$, gilt $\nabla \times F \neq \mathbf{0}$. 

**Schlussfolgerung:** Die notwendige Integrabilitätsbedingung für ein konservatives Vektorfeld ist verletzt. Somit ist $F$ nicht konservativ.