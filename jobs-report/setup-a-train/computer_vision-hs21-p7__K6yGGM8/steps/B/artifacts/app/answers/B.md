# Question B: Intrinsic Parameter Matrix

For a pinhole camera with focal length \(f\) in pixels, principal point \((c_x,c_y)\), zero skew, and square pixels, the intrinsic matrix is

\[
K=
\begin{bmatrix}
f & 0 & c_x\\
0 & f & c_y\\
0 & 0 & 1
\end{bmatrix}.
\]

Given the focal length
\[
f=200
\]
and principal point
\[
(c_x,c_y)=(400,300),
\]
we obtain

\[
\boxed{
K=
\begin{bmatrix}
200 & 0 & 400\\
0 & 200 & 300\\
0 & 0 & 1
\end{bmatrix}
}
\]

This matrix maps normalized camera coordinates \(\hat{\mathbf{x}}=(X/Z,Y/Z,1)^\top\) to pixel coordinates \(\mathbf{x}=(u,v,1)^\top\) via
\[
\mathbf{x}\sim K\hat{\mathbf{x}}.
\]
