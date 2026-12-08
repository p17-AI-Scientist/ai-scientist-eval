### Question B

A finite 2D point \((x,y)\) can be represented in homogeneous coordinates as
\[
p=(X,Y,Z)^\top\sim (x,y,1)^\top,
\]
where the equality is up to a non-zero scale factor. Thus one possible homogeneous representation is
\[
\boxed{p=(x,y,1)^\top}.
\]
More generally, any
\[
p=(\lambda x,\lambda y,\lambda)^\top,\qquad \lambda\neq 0,
\]
represents the same point.

Let a line have homogeneous representation
\[
l=(a,b,c)^\top,
\]
corresponding to the Cartesian equation
\[
ax+by+c=0.
\]
A homogeneous point \(p=(X,Y,Z)^\top\) lies on the line \(l\) if and only if
\[
\boxed{l^\top p=0,}
\]
that is,
\[
aX+bY+cZ=0.
\]
For an affine point \(p=(x,y,1)^\top\), this reduces to
\[
ax+by+c=0.
\]

From Question A,
\[
L_1:\quad 2x-5y+2=0,\qquad l_1=(2,-5,2)^\top,
\]
and
\[
L_2:\quad x+3y-5=0,\qquad l_2=(1,3,-5)^\top.
\]

For the point \((6.5,3)\), take
\[
p=(6.5,3,1)^\top.
\]
Then
\[
l_1^\top p
=2(6.5)-5(3)+2
=13-15+2
=0.
\]
Therefore,
\[
\boxed{(6.5,3)\text{ lies on }L_1.}
\]

For the point \((-2,5)\), take
\[
p=(-2,5,1)^\top.
\]
Then
\[
l_2^\top p
=1(-2)+3(5)-5
=-2+15-5
=8\neq 0.
\]
Therefore,
\[
\boxed{(-2,5)\text{ does not lie on }L_2.}
\]

In summary:
\[
\boxed{p=(x,y,1)^\top,\qquad p\in l \iff l^\top p=0,}
\]
\[
\boxed{(6.5,3)\in L_1,\qquad (-2,5)\notin L_2.}
\]
