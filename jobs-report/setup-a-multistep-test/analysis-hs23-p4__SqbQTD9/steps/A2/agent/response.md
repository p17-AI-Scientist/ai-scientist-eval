

Um zu zeigen, dass das Vektorfeld $H = F + \lambda G$ konservativ ist, muss die Rotation (Curl) von $H$ verschwinden. Da der Definitionsbereich $\mathbb{R}^3$ einfach zusammenhängend ist, ist die Bedingung $\nabla \times H = \vec{0}$ notwendig und hinreichend.

Wegen der Linearität des Rotationsoperators gilt:
$$ \nabla \times H = \nabla \times F + \lambda (\nabla \times G) $$

Wir berechnen zunächst die Rotation von $F$. Das Vektorfeld sei $F = (F_1, F_2, F_3)^T$ mit:
\begin{align*}
F_1 &= yz - \log(z^2 + 1)\sin(x) \\
F_2 &= xz \\
F_3 &= xy + 3y + \frac{2z\cos(x)}{z^2 + 1}
\end{align*}

Die Komponenten der Rotation sind:

1.  **Erste Komponente:**
    $$ (\nabla \times F)_1 = \frac{\partial F_3}{\partial y} - \frac{\partial F_2}{\partial z} $$
    Es ist $\frac{\partial F_3}{\partial y} = x + 3$ und $\frac{\partial F_2}{\partial z} = x$. Also:
    $$ (\nabla \times F)_1 = (x + 3) - x = 3 $$

2.  **Zweite Komponente:**
    $$ (\nabla \times F)_2 = \frac{\partial F_1}{\partial z} - \frac{\partial F_3}{\partial x} $$
    Es ist $\frac{\partial F_1}{\partial z} = y - \frac{2z}{z^2 + 1}\sin(x)$ und $\frac{\partial F_3}{\partial x} = y - \frac{2z}{z^2 + 1}\sin(x)$. Also:
    $$ (\nabla \times F)_2 = 0 $$

3.  **Dritte Komponente:**
    $$ (\nabla \times F)_3 = \frac{\partial F_2}{\partial x} - \frac{\partial F_1}{\partial y} $$
    Es ist $\frac{\partial F_2}{\partial x} = z$ und $\frac{\partial F_1}{\partial y} = z$. Also:
    $$ (\nabla \times F)_3 = z - z = 0 $$

Zusammenfassend ist $\nabla \times F = (3, 0, 0)^T$.

Nun berechnen wir die Rotation von $G = (0, z, 0)^T$:
\begin{align*}
(\nabla \times G)_1 &= \frac{\partial G_3}{\partial y} - \frac{\partial G_2}{\partial z} = 0 - 1 = -1 \\
(\nabla \times G)_2 &= \frac{\partial G_1}{\partial z} - \frac{\partial G_3}{\partial x} = 0 - 0 = 0 \\
(\nabla \times G)_3 &= \frac{\partial G_2}{\partial x} - \frac{\partial G_1}{\partial y} = 0 - 0 = 0
\end{align*}
Also ist $\nabla \times G = (-1, 0, 0)^T$.

Setzen wir dies in die Gleichung für $\nabla \times H$ ein:
$$ \nabla \times H = \begin{pmatrix} 3 \\ 0 \\ 0 \end{pmatrix} + \lambda \begin{pmatrix} -1 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 3 - \lambda \\ 0 \\ 0 \end{pmatrix} $$

Damit $H$ konservativ ist, muss $\nabla \times H = \vec{0}$ gelten. Dies erfordert:
$$ 3 - \lambda = 0 \implies \lambda = 3 $$

Das gesuchte Reellzahl ist $\lambda = 3$.