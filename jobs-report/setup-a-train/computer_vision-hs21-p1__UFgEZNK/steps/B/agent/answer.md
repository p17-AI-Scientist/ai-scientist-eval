### Question B

A Euclidean point \((x,y)\) can be represented in homogeneous coordinates as

\[
p=(x,y,1)^T.
\]

More generally, any nonzero scalar multiple represents the same point:

\[
p=\lambda (x,y,1)^T,\qquad \lambda\neq 0.
\]

Equivalently, if \(p=(X,Y,Z)^T\) with \(Z\neq 0\), then it represents the Euclidean point

\[
\left(\frac{X}{Z},\frac{Y}{Z}\right).
\]

For a homogeneous line representation \(l=(a,b,c)^T\), the line is

\[
ax+by+c=0.
\]

A homogeneous point \(p=(X,Y,Z)^T\) lies on the line \(l\) exactly when it satisfies the homogeneous incidence condition

\[
l^T p=0.
\]

That is,

\[
(a,b,c)\begin{pmatrix}X\\Y\\Z\end{pmatrix}
=aX+bY+cZ=0.
\]

For \(p=(x,y,1)^T\), this reduces to the usual line equation

\[
ax+by+c=0.
\]

From Question A, the two lines are

\[
L_1:\quad 2x-5y+2=0,
\qquad l_1=(2,-5,2),
\]

and

\[
L_2:\quad x+3y-5=0,
\qquad l_2=(1,3,-5).
\]

#### Check whether \((6.5,3)\) lies on \(L_1\)

Take

\[
p=(6.5,3,1)^T.
\]

Then

\[
l_1^T p
=
(2,-5,2)
\begin{pmatrix}6.5\\3\\1\end{pmatrix}
=
2(6.5)-5(3)+2
=
13-15+2
=
0.
\]

Therefore,

\[
\boxed{(6.5,3)\text{ lies on }L_1.}
\]

#### Check whether \((-2,5)\) lies on \(L_2\)

Take

\[
q=(-2,5,1)^T.
\]

Then

\[
l_2^T q
=
(1,3,-5)
\begin{pmatrix}-2\\5\\1\end{pmatrix}
=
1(-2)+3(5)-5(1)
=
-2+15-5
=
8.
\]

Since

\[
8\neq 0,
\]

the incidence condition is not satisfied. Therefore,

\[
\boxed{(-2,5)\text{ does not lie on }L_2.}
\]

Final answer:

\[
\boxed{p=(x,y,1)^T}
\]

\[
\boxed{p\text{ lies on }l \iff l^T p=0}
\]

\[
\boxed{(6.5,3)\in L_1}
\]

\[
\boxed{(-2,5)\notin L_2}
\]
