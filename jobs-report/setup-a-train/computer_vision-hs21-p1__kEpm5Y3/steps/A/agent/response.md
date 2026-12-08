

# Question A

## 1. Line $L_1$

The parametric equations for $L_1$ are:
$$
\begin{cases}
x = 5m + 4 \\
y = 2m + 2
\end{cases}
$$
This formulation identifies a base point on the line $P_0 = (4, 2)^\top$ and a direction vector $\vec{d}_1 = (5, 2)^\top$.

The implicit (Cartesian) equation of a 2D line is $Ax + By + C = 0$, where the vector $\mathbf{n} = (A, B)^\top$ is orthogonal to the direction vector. Computing the dot product condition $\mathbf{n}^\top \vec{d}_1 = 0$:
$$A \cdot 5 + B \cdot 2 = 0 \quad \Rightarrow \quad \frac{A}{B} = -\frac{2}{5}$$
We can choose $A = -2$ and $B = 5$. Substituting the known point $P_0(4, 2)$ into the equation $-2x + 5y + C = 0$ yields:
$$-2(4) + 5(2) + C = 0 \implies -8 + 10 + C = 0 \implies C = -2$$

**Line equation for $L_1$:**
$$-2x + 5y - 2 = 0$$

**Homogeneous representation $l_1$:**
In projective geometry, lines in $\mathbb{P}^2$ are represented as column vectors $\mathbf{l} = (A, B, C)^\top$ such that $\mathbf{l}^\top \mathbf{x} = 0$ for any point $\mathbf{x}$ on the line. Thus:
$$\mathbf{l}_1 = \begin{pmatrix} -2 \\ 5 \\ -2 \end{pmatrix}$$
*(Note: Any non-zero scalar multiple of $\mathbf{l}_1$ represents the same geometric line.)*

---

## 2. Line $L_2$

The parametric equations for $L_2$ are:
$$
\begin{cases}
x = 3m - 1 \\
y = -m + 2
\end{cases}
$$
This identifies a base point $Q_0 = (-1, 2)^\top$ and a direction vector $\vec{d}_2 = (3, -1)^\top$.

Applying the same orthogonality condition for the normal vector $\mathbf{n} = (A, B)^\top$:
$$A \cdot 3 + B \cdot (-1) = 0 \quad \Rightarrow \quad \frac{A}{B} = \frac{1}{3}$$
We choose $A = 1$ and $B = 3$. Substituting $Q_0(-1, 2)$ into $1x + 3y + C = 0$ gives:
$$1(-1) + 3(2) + C = 0 \implies -1 + 6 + C = 0 \implies C = -5$$

**Line equation for $L_2$:**
$$x + 3y - 5 = 0$$

**Homogeneous representation $l_2$:**
$$\mathbf{l}_2 = \begin{pmatrix} 1 \\ 3 \\ -5 \end{pmatrix}$$