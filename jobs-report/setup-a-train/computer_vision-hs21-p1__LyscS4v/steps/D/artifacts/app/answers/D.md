### Question D

A 3D plane can be written in Cartesian coordinates as
\[
ax+by+cz+d=0,
\]
where \((a,b,c)\neq(0,0,0)\). Equivalently, with right-hand side zero,
\[
\boxed{ax+by+cz+d=0.}
\]
In homogeneous coordinates for 3D projective space \(\mathbb{P}^3\), the plane has representation
\[
\pi=(a,b,c,d)^\top,
\]
defined up to a non-zero scalar multiple. A homogeneous point
\[
p=(X,Y,Z,W)^\top
\]
lies on the plane \(\pi\) if and only if
\[
\pi^\top p=0,
\]
i.e.
\[
aX+bY+cZ+dW=0.
\]

For a finite 3D point \((x,y,z)\), one possible homogeneous representation is
\[
\boxed{p=(x,y,z,1)^\top.}
\]
More generally,
\[
p=(\lambda x,\lambda y,\lambda z,\lambda)^\top,\qquad \lambda\neq 0,
\]
represents the same point.

Therefore:
\[
\boxed{\text{Plane: } ax+by+cz+d=0,\qquad \pi=(a,b,c,d)^\top,}
\]
and
\[
\boxed{(x,y,z)\longmapsto p=(x,y,z,1)^\top.}
\]
Incidence is given by
\[
\boxed{p\in \pi \iff \pi^\top p=0.}
\]
