

# Solution to Question B

## Homogeneous Representation of a Point
In projective geometry, a 2D Euclidean point with Cartesian coordinates $(x, y)$ is represented in homogeneous coordinates by a 3-dimensional vector $p$. One standard possible representation is obtained by appending the coordinate $1$ as the third component:

$$ p = \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} $$

Note that homogeneous coordinates are defined up to a non-zero scalar factor $\lambda$. Thus, for any $\lambda \in \mathbb{R} \setminus \{0\}$, the vector $\lambda p$ represents the same point.

## Incidence Condition
Given a 2D line with homogeneous representation $l = [a, b, c]^T$ and a point with homogeneous representation $p = [x, y, 1]^T$, the condition for the point to lie on the line is that the dot product of the line vector and the point vector is zero:

$$ p^T l = 0 $$

Expanding this dot product yields the standard implicit line equation $ax + by + c = 0$.

## Verification for Line $L_1$
From Question A, the implicit equation for line $L_1$ is:
$$ 2x - 5y + 2 = 0 $$
The corresponding homogeneous line vector is $l_1 = [2, -5, 2]^T$.

We verify if the point $P_1 = (6.5, 3)$ lies on $L_1$ by substituting the coordinates into the implicit equation:
$$ 2(6.5) - 5(3) + 2 = 13 - 15 + 2 = 0 $$

Since the equation holds true, the point **$(6.5, 3)$ lies on $L_1$**.

This can also be verified using the homogeneous dot product:
$$ p_1 = \begin{bmatrix} 6.5 \\ 3 \\ 1 \end{bmatrix}, \quad l_1 = \begin{bmatrix} 2 \\ -5 \\ 2 \end{bmatrix} $$
$$ p_1^T l_1 = (6.5)(2) + (3)(-5) + (1)(2) = 13 - 15 + 2 = 0 $$

## Verification for Line $L_2$
From Question A, the implicit equation for line $L_2$ is:
$$ x + 3y - 5 = 0 $$
The corresponding homogeneous line vector is $l_2 = [1, 3, -5]^T$.

We verify if the point $P_2 = (-2, 5)$ lies on $L_2$ by substituting the coordinates into the implicit equation:
$$ (-2) + 3(5) - 5 = -2 + 15 - 5 = 8 $$

Since $8 \neq 0$, the equation does not hold. Therefore, the point **$(-2, 5)$ does not lie on $L_2$**.

This can also be verified using the homogeneous dot product:
$$ p_2 = \begin{bmatrix} -2 \\ 5 \\ 1 \end{bmatrix}, \quad l_2 = \begin{bmatrix} 1 \\ 3 \\ -5 \end{bmatrix} $$
$$ p_2^T l_2 = (-2)(1) + (5)(3) + (1)(-5) = -2 + 15 - 5 = 8 \neq 0 $$