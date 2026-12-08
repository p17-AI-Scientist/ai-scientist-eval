

### Intersection of $L_1$ and $L_2$

In projective geometry, the intersection point $p$ of two lines represented by vectors $l_1$ and $l_2$ is given by their cross product:
$$ p = l_1 \times l_2 $$

Using the homogeneous line representations derived in Question A:
$$ l_1 = \begin{bmatrix} 2 \\ -5 \\ 2 \end{bmatrix}, \quad l_2 = \begin{bmatrix} 1 \\ 3 \\ -5 \end{bmatrix} $$

We compute the cross product:
$$ p = \begin{bmatrix} 2 \\ -5 \\ 2 \end{bmatrix} \times \begin{bmatrix} 1 \\ 3 \\ -5 \end{bmatrix} = \begin{bmatrix} (-5)(-5) - (2)(3) \\ (2)(1) - (2)(-5) \\ (2)(3) - (-5)(1) \end{bmatrix} $$

Calculating each component:
- $x$-component: $25 - 6 = 19$
- $y$-component: $2 - (-10) = 12$
- $w$-component: $6 - (-5) = 11$

Thus, the homogeneous coordinates of the intersection point are:
$$ p = \begin{bmatrix} 19 \\ 12 \\ 11 \end{bmatrix} $$

To obtain the Cartesian coordinates $(x, y)$, we divide the first two components by the third component ($w = 11$):
$$ x = \frac{19}{11}, \quad y = \frac{12}{11} $$

The point of intersection between $L_1$ and $L_2$ is:
$$ \left( \frac{19}{11}, \frac{12}{11} \right) \approx (1.727, 1.091) $$