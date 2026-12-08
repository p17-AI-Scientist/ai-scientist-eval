## Question A — Essential matrix

The camera transformation is

\[
C_2=[R\mid t]
=
\begin{bmatrix}
0&0&1&-2\\
0&1&0&1\\
-1&0&0&2
\end{bmatrix},
\]

so

\[
R=
\begin{bmatrix}
0&0&1\\
0&1&0\\
-1&0&0
\end{bmatrix},
\qquad
t=
\begin{bmatrix}
-2\\1\\2
\end{bmatrix}.
\]

For corresponding normalized camera rays \(\hat{\mathbf x}_1,\hat{\mathbf x}_2\), the epipolar constraint is

\[
\hat{\mathbf x}_2^\top E \hat{\mathbf x}_1=0,
\qquad
E=[t]_\times R.
\]

The skew-symmetric matrix of \(t\) is

\[
[t]_\times=
\begin{bmatrix}
0&-t_3&t_2\\
t_3&0&-t_1\\
-t_2&t_1&0
\end{bmatrix}
=
\begin{bmatrix}
0&-2&1\\
2&0&2\\
-1&-2&0
\end{bmatrix}.
\]

Therefore

\[
E=[t]_\times R
=
\begin{bmatrix}
0&-2&1\\
2&0&2\\
-1&-2&0
\end{bmatrix}
\begin{bmatrix}
0&0&1\\
0&1&0\\
-1&0&0
\end{bmatrix}
=
\begin{bmatrix}
-1&-2&1\\
-2&0&2\\
0&-2&-1
\end{bmatrix}.
\]

Essential matrices are defined only up to a nonzero scale factor. The bottom-right entry is \(-1\), so multiplying by \(-1\) makes it \(1\):

\[
\boxed{
E=
\begin{bmatrix}
1&2&-1\\
2&0&-2\\
0&2&1
\end{bmatrix}
}
\]

Thus, for normalized image coordinates,

\[
\boxed{\hat{\mathbf x}_2^\top
\begin{bmatrix}
1&2&-1\\
2&0&-2\\
0&2&1
\end{bmatrix}
\hat{\mathbf x}_1=0.}
\]

If using pixel coordinates directly, this essential matrix must be converted to the fundamental matrix via
\[
F=K^{-T}EK^{-1}.
\]
