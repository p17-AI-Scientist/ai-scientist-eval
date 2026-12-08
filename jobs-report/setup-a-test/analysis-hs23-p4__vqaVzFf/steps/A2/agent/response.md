

Sei $H = F + \lambda G$. Die Komponenten von $H$ ergeben sich zu:
$$
\begin{aligned}
H_1(x,y,z) &= yz - \log(z^2 + 1)\sin(x), \\
H_2(x,y,z) &= xz + \lambda z, \\
H_3(x,y,z) &= xy + 3y + \frac{2z\cos(x)}{z^2 + 1}.
\end{aligned}
$$
Da die Definitionsmenge $\mathbb{R}^3$ offen und einfach zusammenhängend ist und $H$ auf ganz $\mathbb{R}^3$ stetig differenzierbar ist, gilt nach dem Satz von Poincaré: $H$ ist genau dann konservativ, wenn seine Rotation identisch null ist, d.h. $\nabla \times H = \mathbf{0}$.

Die Rotation von $H$ berechnet sich komponentenweise wie folgt:

1. **Erste Komponente:**
   $$
   \frac{\partial H_3}{\partial y} - \frac{\partial H_2}{\partial z} = (x + 3) - (x + \lambda) = 3 - \lambda.
   $$

2. **Zweite Komponente:**
   $$
   \frac{\partial H_1}{\partial z} - \frac{\partial H_3}{\partial x} = \left(y - \frac{2z}{z^2+1}\sin(x)\right) - \left(y - \frac{2z}{z^2+1}\sin(x)\right) = 0.
   $$

3. **Dritte Komponente:**
   $$
   \frac{\partial H_2}{\partial x} - \frac{\partial H_1}{\partial y} = z - z = 0.
   $$

Damit folgt $\nabla \times H = (3 - \lambda, 0, 0)$. Die Bedingung $\nabla \times H = \mathbf{0}$ ist äquivalent zu $3 - \lambda = 0$.

Somit ist $\lambda = 3$ der gesuchte Parameter, sodass $H = F + 3G$ konservativ ist.