A 2D point \((x,y)\) has homogeneous representation
\[
p=(x,y,1)^T,
\]
or more generally
\[
p=(\lambda x,\lambda y,\lambda)^T,\qquad \lambda\neq 0.
\]
All such vectors represent the same Euclidean point.

If a line has homogeneous representation \(l=(a,b,c)^T\), then its equation is
\[
l^T(x,y,1)^T=ax+by+c=0.
\]
Thus a homogeneous point \(p\) lies on the line represented by \(l\) exactly when
\[
l^T p=0.
\]
Equivalently, in coordinates, if \(p=(\lambda x,\lambda y,\lambda)^T\), then
\[
a(\lambda x)+b(\lambda y)+c\lambda
=\lambda(ax+by+c)=0,
\]
which reduces to \(ax+by+c=0\), since \(\lambda\neq 0\).

From Question A,
\[
l_1=(2,-5,2)^T,
\]
so the equation of \(L_1\) is
\[
2x-5y+2=0.
\]
For the point \((6.5,3)\), represented homogeneously by
\[
p=(6.5,3,1)^T,
\]
we compute
\[
l_1^T p
=2(6.5)-5(3)+2
=13-15+2=0.
\]
Therefore
\[
\boxed{(6.5,3)\text{ lies on }L_1.}
\]

For \(L_2\), Question A gives
\[
l_2=(1,3,-5)^T,
\]
so
\[
L_2:\quad x+3y-5=0.
\]
For the point \((-2,5)\), represented by
\[
p=(-2,5,1)^T,
\]
we compute
\[
l_2^T p
=1(-2)+3(5)-5
=-2+15-5=8\neq 0.
\]
Hence
\[
\boxed{(-2,5)\text{ does not lie on }L_2.}
\]

In summary:
\[
\boxed{
\begin{aligned}
&\text{A homogeneous point is }p=(x,y,1)^T\text{ up to nonzero scale,}\\
&\text{and }p\in l \iff l^T p=0,\\
&(6.5,3)\in L_1,\\
&(-2,5)\notin L_2.
\end{aligned}
}
\]
