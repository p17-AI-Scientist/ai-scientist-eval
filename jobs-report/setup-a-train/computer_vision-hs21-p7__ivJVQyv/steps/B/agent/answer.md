# Question B — Intrinsic Parameter Matrix

For a pinhole camera with focal length \(f\) in pixels, principal point \((c_x,c_y)\), zero skew, and square pixels, the intrinsic matrix is

\[
K=
\begin{bmatrix}
f & 0 & c_x\\
0 & f & c_y\\
0 & 0 & 1
\end{bmatrix}.
\]

Here the focal length is \(f=200\) pixels and the principal point is \((c_x,c_y)=(400,300)\). Therefore

\[
\boxed{
K=
\begin{bmatrix}
200 & 0 & 400\\
0 & 200 & 300\\
0 & 0 & 1
\end{bmatrix}
}.
\]

This matrix maps normalized camera coordinates \((X/Z,Y/Z,1)^\top\) to homogeneous pixel coordinates:
\[
\mathbf{x}
=
K
\begin{bmatrix}
X/Z\\
Y/Z\\
1
\end{bmatrix}.
\]
Thus pixel coordinates are obtained as
\[
u=200\frac{X}{Z}+400,\qquad
v=200\frac{Y}{Z}+300,
\]
consistent with the given focal length and principal point.
