A plane in 3D Euclidean space has an equation of the form
\[
ax+by+cz+d=0,
\]
where \((a,b,c)\neq (0,0,0)\). The vector \((a,b,c)\) is a normal vector to the plane.

In homogeneous coordinates, this plane can be represented by the 4-vector
\[
\pi=(a,b,c,d)^T,
\]
and a point \(p\) lies on the plane exactly when
\[
\pi^T p=0.
\]

A 3D Euclidean point \((x,y,z)\) has one possible homogeneous representation
\[
p=(x,y,z,1)^T.
\]
More generally, any nonzero scalar multiple represents the same point:
\[
p=(\lambda x,\lambda y,\lambda z,\lambda)^T,
\qquad \lambda\neq 0.
\]
Then the plane equation is recovered as
\[
\pi^T p
=
a(\lambda x)+b(\lambda y)+c(\lambda z)+d\lambda
=
\lambda(ax+by+cz+d)=0,
\]
which is equivalent to \(ax+by+cz+d=0\) since \(\lambda\neq 0\).

Thus:
\[
\boxed{\text{3D plane: } ax+by+cz+d=0,}
\]
and
\[
\boxed{(x,y,z)\;\longmapsto\; p=(x,y,z,1)^T}
\]
is a homogeneous representation, defined up to nonzero scale.
