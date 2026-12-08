### Question C

From Question A, the homogeneous line representations are

\[
l_1=(2,-5,2)^T,
\qquad
l_2=(1,3,-5)^T.
\]

In projective geometry, the intersection point of two lines \(l_1\) and \(l_2\) is given by their cross product:

\[
p=l_1\times l_2.
\]

Compute:

\[
p=
\begin{pmatrix}2\\-5\\2\end{pmatrix}
\times
\begin{pmatrix}1\\3\\-5\end{pmatrix}
=
\begin{pmatrix}
(-5)(-5)-2(3)\\
2(1)-2(-5)\\
2(3)-(-5)(1)
\end{pmatrix}
=
\begin{pmatrix}
25-6\\
2+10\\
6+5
\end{pmatrix}
=
\begin{pmatrix}
19\\
12\\
11
\end{pmatrix}.
\]

Thus, the intersection point in homogeneous coordinates is

\[
\boxed{p=(19,12,11)^T}.
\]

Converting back to Euclidean coordinates,

\[
(x,y)=\left(\frac{19}{11},\frac{12}{11}\right).
\]

Therefore, the point of intersection is

\[
\boxed{\left(\frac{19}{11},\frac{12}{11}\right)}.
\]

As a consistency check, substituting into \(L_1\):

\[
2\cdot\frac{19}{11}-5\cdot\frac{12}{11}+2
=
\frac{38}{11}-\frac{60}{11}+\frac{22}{11}=0,
\]

and into \(L_2\):

\[
\frac{19}{11}+3\cdot\frac{12}{11}-5
=
\frac{19}{11}+\frac{36}{11}-\frac{55}{11}=0.
\]

Hence the computed point lies on both lines.
