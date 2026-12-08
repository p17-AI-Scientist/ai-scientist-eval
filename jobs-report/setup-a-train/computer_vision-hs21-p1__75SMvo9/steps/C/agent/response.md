

# Solution to Question C

## Intersection Point Computation

In projective geometry, the point of intersection $X$ between two lines represented by homogeneous vectors $l_1$ and $l_2$ is computed as the cross product of the two line vectors:

$$ X = l_1 \times l_2 $$

This vector $X$ satisfies the incidence condition $l_1^T X = 0$ and $l_2^T X = 0$, ensuring that the resulting point lies on both lines.

From the previous parts, we established the homogeneous representations for the lines:
$$ l_1 = \begin{bmatrix} 2 \\ -5 \\ 2 \end{bmatrix}, \quad l_2 = \begin{bmatrix} 1 \\ 3 \\ -5 \end{bmatrix} $$

## Calculation

We compute the cross product component-wise using the determinant definition:

$$
\begin{aligned}
X_x &= l_{1y} l_{2z} - l_{1z} l_{2y} = (-5)(-5) - (2)(3) = 25 - 6 = 19 \\
X_y &= l_{1z} l_{2x} - l_{1x} l_{2z} = (2)(1) - (2)(-5) = 2 - (-10) = 12 \\
X_z &= l_{1x} l_{2y} - l_{1y} l_{2x} = (2)(3) - (-5)(1) = 6 - (-5) = 11
\end{aligned}
$$

Thus, the homogeneous coordinates of the intersection point are:
$$ X = \begin{bmatrix} 19 \\ 12 \\ 11 \end{bmatrix} $$

## Conversion to Cartesian Coordinates

To obtain the Cartesian coordinates $(x, y)$, we normalize the homogeneous vector by dividing the first two components by the third component $W = 11$:

$$ x = \frac{19}{11}, \quad y = \frac{12}{11} $$

## Conclusion

The point of intersection between $L_1$ and $L_2$ is:
$$ \left( \frac{19}{11}, \frac{12}{11} \right) $$