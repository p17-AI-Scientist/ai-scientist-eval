

# Question B

## 1. Homogeneous representation of a 2D point
Given a 2D point with Cartesian coordinates $(x, y)$, a standard homogeneous representation is the column vector:
$$ \mathbf{p} = \begin{pmatrix} x \\ y \\ 1 \end{pmatrix} $$
In general, any non-zero scalar multiple of this vector, $\mathbf{p} = (X, Y, W)^\top$ where $x = X/W$ and $y = Y/W$ and $W \neq 0$, represents the same point in projective space.

## 2. Incidence condition
Let $\mathbf{l} = (A, B, C)^\top$ be the homogeneous representation of a 2D line, corresponding to the Cartesian equation $Ax + By + C = 0$.
Let $\mathbf{p} = (X, Y, W)^\top$ be the homogeneous representation of a point.
The condition for the point to lie on the line is that the dot product of the line vector and the point vector is zero:
$$ \mathbf{l}^\top \mathbf{p} = 0 $$
Expanding this in terms of components gives $AX + BY + CW = 0$. Dividing by $W$ recovers the Cartesian form $A(x) + B(y) + C = 0$.

## 3. Verification for point $(6.5, 3)$ on $L_1$
From Question A, the homogeneous line vector for $L_1$ is $\mathbf{l}_1 = (-2, 5, -2)^\top$.
The point $(6.5, 3)$ corresponds to the homogeneous vector $\mathbf{p} = (6.5, 3, 1)^\top$.
We check the incidence condition $\mathbf{l}_1^\top \mathbf{p} = 0$:
$$ \mathbf{l}_1^\top \mathbf{p} = \begin{pmatrix} -2 & 5 & -2 \end{pmatrix} \begin{pmatrix} 6.5 \\ 3 \\ 1 \end{pmatrix} = (-2)(6.5) + (5)(3) + (-2)(1) $$
$$ = -13 + 15 - 2 = 0 $$
Since the result is zero, the point **does lie** on $L_1$.

## 4. Verification for point $(-2, 5)$ on $L_2$
From Question A, the homogeneous line vector for $L_2$ is $\mathbf{l}_2 = (1, 3, -5)^\top$.
The point $(-2, 5)$ corresponds to the homogeneous vector $\mathbf{p} = (-2, 5, 1)^\top$.
We check the incidence condition $\mathbf{l}_2^\top \mathbf{p} = 0$:
$$ \mathbf{l}_2^\top \mathbf{p} = \begin{pmatrix} 1 & 3 & -5 \end{pmatrix} \begin{pmatrix} -2 \\ 5 \\ 1 \end{pmatrix} = (1)(-2) + (3)(5) + (-5)(1) $$
$$ = -2 + 15 - 5 = 8 \neq 0 $$
Since the result is non-zero, the point **does not lie** on $L_2$.