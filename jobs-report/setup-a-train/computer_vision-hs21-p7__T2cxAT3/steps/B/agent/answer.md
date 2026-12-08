## Question B — Intrinsic parameter matrix

The calibration matrix for a pinhole camera with focal length \(f\), principal point \((c_x,c_y)\), zero skew, and unit pixel aspect ratio is

\[
K=
\begin{bmatrix}
f & 0 & c_x\\
0 & f & c_y\\
0 & 0 & 1
\end{bmatrix}.
\]

Given \(f=200\) pixels and \((c_x,c_y)=(400,300)\),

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

This maps normalized camera coordinates \((X/Z,Y/Z,1)^\top\) to pixel coordinates via
\[
\mathbf{x}=K\hat{\mathbf{x}}.
\]
