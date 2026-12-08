

Um ein Vektorfeld $H$ als konservativ zu erweisen, muss seine Rotation $\nabla \times H$ das Nullvektorfeld sein (da der Definitionsraum $\mathbb{R}^3$ einfach zusammenhängend ist). Wir bestimmen daher $\lambda$ so, dass $\nabla \times (F + \lambda G) = \mathbf{0}$ gilt.

Gegeben sind die Vektorfelder:
$$ F(x, y, z) = \left( yz - \log(z^2 + 1)\sin(x), \quad xz, \quad xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) $$
$$ G(x, y, z) = (0, z, 0) $$

**1. Berechnung der Rotation von $F$**

Seien $F_1, F_2, F_3$ die Komponenten von $F$. Die Rotation $\nabla \times F$ berechnet sich durch:
$$ \nabla \times F = \begin{pmatrix} \frac{\partial F_3}{\partial y} - \frac{\partial F_2}{\partial z} \\ \frac{\partial F_1}{\partial z} - \frac{\partial F_3}{\partial x} \\ \frac{\partial F_2}{\partial x} - \frac{\partial F_1}{\partial y} \end{pmatrix} $$

*   **Erste Komponente:**
    $$ \frac{\partial F_3}{\partial y} = \frac{\partial}{\partial y} \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = x + 3 $$
    $$ \frac{\partial F_2}{\partial z} = \frac{\partial}{\partial z} (xz) = x $$
    $$ (\nabla \times F)_1 = (x + 3) - x = 3 $$

*   **Zweite Komponente:**
    $$ \frac{\partial F_1}{\partial z} = \frac{\partial}{\partial z} \left( yz - \log(z^2 + 1)\sin(x) \right) = y - \frac{2z\sin(x)}{z^2+1} $$
    $$ \frac{\partial F_3}{\partial x} = \frac{\partial}{\partial x} \left( xy + 3y + \frac{2z\cos(x)}{z^2 + 1} \right) = y - \frac{2z\sin(x)}{z^2+1} $$
    $$ (\nabla \times F)_2 = \left( y - \frac{2z\sin(x)}{z^2+1} \right) - \left( y - \frac{2z\sin(x)}{z^2+1} \right) = 0 $$

*   **Dritte Komponente:**
    $$ \frac{\partial F_2}{\partial x} = \frac{\partial}{\partial x} (xz) = z $$
    $$ \frac{\partial F_1}{\partial y} = \frac{\partial}{\partial y} \left( yz - \log(z^2 + 1)\sin(x) \right) = z $$
    $$ (\nabla \times F)_3 = z - z = 0 $$

Somit ist $\nabla \times F = (3, 0, 0)^T$.

**2. Berechnung der Rotation von $G$**

Für $G = (0, z, 0)^T$ gilt:
$$ \nabla \times G = \begin{pmatrix} \frac{\partial(0)}{\partial y} - \frac{\partial(z)}{\partial z} \\ \frac{\partial(0)}{\partial z} - \frac{\partial(0)}{\partial x} \\ \frac{\partial(z)}{\partial x} - \frac{\partial(0)}{\partial y} \end{pmatrix} = \begin{pmatrix} -1 \\ 0 \\ 0 \end{pmatrix} $$

**3. Bestimmung von $\lambda$**

Die Rotation von $H = F + \lambda G$ ist:
$$ \nabla \times H = \nabla \times F + \lambda (\nabla \times G) = \begin{pmatrix} 3 \\ 0 \\ 0 \end{pmatrix} + \lambda \begin{pmatrix} -1 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 3 - \lambda \\ 0 \\ 0 \end{pmatrix} $$

Damit $H$ konservativ ist, muss $\nabla \times H = \mathbf{0}$ gelten. Dies erfordert:
$$ 3 - \lambda = 0 \implies \lambda = 3 $$

Der gesuchte Wert ist $\lambda = 3$.