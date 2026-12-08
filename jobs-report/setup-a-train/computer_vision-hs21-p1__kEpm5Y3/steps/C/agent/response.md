

# Question C

To find the intersection point $\mathbf{x}$ of two lines represented in homogeneous coordinates as $\mathbf{l}_1$ and $\mathbf{l}_2$, we compute their cross product:
$$ \mathbf{x} = \mathbf{l}_1 \times \mathbf{l}_2 $$

From Question A, the homogeneous line vectors are:
$$ \mathbf{l}_1 = \begin{pmatrix} -2 \\ 5 \\ -2 \end{pmatrix}, \quad \mathbf{l}_2 = \begin{pmatrix} 1 \\ 3 \\ -5 \end{pmatrix} $$

Computing the cross product explicitly:
$$ \mathbf{x} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ -2 & 5 & -2 \\ 1 & 3 & -5 \end{vmatrix} = \begin{pmatrix} (5)(-5) - (-2)(3) \\ -((-2)(-5) - (-2)(1)) \\ (-2)(3) - (5)(1) \end{pmatrix} = \begin{pmatrix} -25 + 6 \\ -(10 + 2) \\ -6 - 5 \end{pmatrix} = \begin{pmatrix} -19 \\ -12 \\ -11 \end{pmatrix} $$

Thus, one homogeneous representation for the intersection point is $\mathbf{x} = (-19, -12, -11)^\top$. (Note: In projective space, any non-zero scalar multiple, such as $(19, 12, 11)^\top$, represents the identical geometric point.)

To recover the Cartesian coordinates, we divide the first two components by the homogeneous component $w = -11$:
$$ x = \frac{-19}{-11} = \frac{19}{11}, \quad y = \frac{-12}{-11} = \frac{12}{11} $$

**Conclusion:** The lines intersect at the Cartesian point $\left(\frac{19}{11}, \frac{12}{11}\right)$, which has the homogeneous representation $\mathbf{x} = (-19, -12, -11)^\top$.