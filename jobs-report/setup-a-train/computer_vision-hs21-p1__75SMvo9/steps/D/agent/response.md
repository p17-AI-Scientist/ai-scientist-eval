

# Solution to Question D

## Equation of a 3D Plane

In three-dimensional Euclidean space, a plane is a flat, two-dimensional surface. It is uniquely determined by a normal vector $\mathbf{n} = (a, b, c)$ and a constant offset $d$.

The general implicit equation of a 3D plane is given by:
$$ ax + by + cz + d = 0 $$
where $(x, y, z)$ represents the Cartesian coordinates of any point lying on the plane. This equation satisfies the requirement of being an equality with the right-hand side equal to 0.

In the context of projective geometry, this plane can be represented by a homogeneous vector $\pi \in \mathbb{P}^3$:
$$ \pi = \begin{bmatrix} a \\ b \\ c \\ d \end{bmatrix} $$
The condition for a point $P$ to lie on the plane $\pi$ is given by the dot product $\pi^T P = 0$.

## Homogeneous Representation of a 3D Point

Given a 3D point with Cartesian coordinates $(x, y, z)$, the homogeneous representation $p$ is a 4-dimensional vector.

One standard possible homogeneous representation is obtained by appending the coordinate $1$ as the fourth component:
$$ p = \begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix} $$

It is important to note that homogeneous coordinates are defined up to a non-zero scale factor. Therefore, for any scalar $\lambda \in \mathbb{R} \setminus \{0\}$, the vector $\lambda p$ represents the same point in projective space. However, for a finite Euclidean point $(x, y, z)$, the representation above is the canonical choice.