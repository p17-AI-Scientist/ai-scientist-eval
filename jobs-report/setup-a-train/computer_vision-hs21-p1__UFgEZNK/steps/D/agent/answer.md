### Question D

A plane in 3D Euclidean space is described by a linear equation

\[
ax+by+cz+d=0,
\]

where \((a,b,c)\neq (0,0,0)\). Its homogeneous representation is the 4-vector

\[
\pi=(a,b,c,d)^T.
\]

A homogeneous 3D point is represented as

\[
p=(X,Y,Z,W)^T,
\]

with \(W\neq 0\) for a finite Euclidean point. One possible homogeneous representation of the Euclidean point \((x,y,z)\) is

\[
p=(x,y,z,1)^T.
\]

More generally, any nonzero scalar multiple represents the same point:

\[
p=\lambda(x,y,z,1)^T,\qquad \lambda\neq 0.
\]

Equivalently, a homogeneous point \(p=(X,Y,Z,W)^T\) with \(W\neq 0\) corresponds to the Euclidean point

\[
\left(\frac{X}{W},\frac{Y}{W},\frac{Z}{W}\right).
\]

The point \(p\) lies on the plane \(\pi\) exactly when the homogeneous incidence condition holds:

\[
\pi^T p=0,
\]

i.e.

\[
aX+bY+cZ+dW=0.
\]

For \(p=(x,y,z,1)^T\), this reduces to the usual plane equation

\[
ax+by+cz+d=0.
\]

Final answer:

\[
\boxed{\text{Plane: } ax+by+cz+d=0,\qquad \pi=(a,b,c,d)^T}
\]

\[
\boxed{p=(x,y,z,1)^T \text{ is a homogeneous representation of }(x,y,z)}
\]

\[
\boxed{\text{Incidence: } \pi^T p=0}
\]
