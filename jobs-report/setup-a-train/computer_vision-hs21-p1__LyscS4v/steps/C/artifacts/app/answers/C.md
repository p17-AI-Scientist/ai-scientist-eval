### Question C

From Question A, the homogeneous line representations are
\[
l_1=(2,-5,2)^\top,\qquad l_2=(1,3,-5)^\top.
\]
In projective geometry, the intersection point of two lines is given by their cross product:
\[
p=l_1\times l_2.
\]
Compute:
\[
p=
\begin{pmatrix}
2\\-5\\2
\end{pmatrix}
\times
\begin{pmatrix}
1\\3\\-5
\end{pmatrix}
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
Thus a homogeneous representation of the intersection point is
\[
\boxed{p=(19,12,11)^\top}.
\]
Since the last coordinate is nonzero, this corresponds to the affine point
\[
\boxed{\left(\frac{19}{11},\frac{12}{11}\right)}.
\]

Verification: for \(p=(19,12,11)^\top\),
\[
l_1^\top p=2(19)-5(12)+2(11)=38-60+22=0,
\]
and
\[
l_2^\top p=1(19)+3(12)-5(11)=19+36-55=0.
\]
Hence the point lies on both lines.

Therefore the intersection is
\[
\boxed{L_1\cap L_2=\left(\frac{19}{11},\frac{12}{11}\right)}
\]
or, in homogeneous coordinates,
\[
\boxed{L_1\cap L_2=(19,12,11)^\top\sim \left(\frac{19}{11},\frac{12}{11},1\right)^\top.}
\]
