

### Equation of a 3D Plane
In 3D Euclidean space, a plane is defined as the set of points $(x, y, z)$ that satisfy a linear equation involving the coordinates. The implicit equation of a 3D plane, set with the right-hand side equal to $0$, is given by:
$$ ax + by + cz + d = 0 $$
where $a, b, c,$ and $d$ are real-valued constants. The vector $\mathbf{n} = [a, b, c]^\top$ represents the normal vector perpendicular to the plane, and the constant $d$ determines the plane's offset from the origin along this normal direction.

### Homogeneous Representation of a 3D Point
In projective geometry, 3D Euclidean points are represented in 3D projective space $\mathbb{P}^3$ using homogeneous coordinates, which are vectors with one additional dimension compared to the Euclidean coordinates. Given a 3D point with Cartesian coordinates $(x, y, z)$, one standard possible homogeneous representation $p$ is obtained by appending a $1$ as the fourth component:
$$ p = \begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix} $$
Homogeneous coordinates are invariant under non-zero scaling. Therefore, any vector of the form $p = [wx, wy, wz, w]^\top$ for $w \neq 0$ represents the exact same 3D point. The representation above corresponds to the affine slice where the scale factor $w = 1$.