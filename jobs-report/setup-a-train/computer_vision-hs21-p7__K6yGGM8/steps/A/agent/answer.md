# Question A: Essential Matrix

The camera poses are given as world-to-camera transforms. For the first camera,
\[
C_1=[I\mid 0],
\]
so a world point maps to camera 1 as
\[
\mathbf{X}_1=\mathbf{X}.
\]
For the second camera,
\[
C_2=[R\mid t],
\]
so
\[
\mathbf{X}_2=R\mathbf{X}+t.
\]

For corresponding normalized image points \(\hat{\mathbf{x}}_1,\hat{\mathbf{x}}_2\), the essential matrix satisfies
\[
\hat{\mathbf{x}}_2^\top E\hat{\mathbf{x}}_1=0,
\]
with
\[
E=[t]_\times R.
\]

From \(C_2\),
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
-2\\
1\\
2
\end{bmatrix}.
\]

The skew-symmetric matrix of \(t\) is
\[
[t]_\times=
\begin{bmatrix}
0&-t_z&t_y\\
t_z&0&-t_x\\
-t_y&t_x&0
\end{bmatrix}
=
\begin{bmatrix}
0&-2&1\\
2&0&2\\
-1&-2&0
\end{bmatrix}.
\]

Thus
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
-1&-2&0\\
-2&0&2\\
0&-2&-1
\end{bmatrix}.
\]

The bottom-right entry is \(-1\). To make it \(1\), multiply the whole matrix by \(-1\):
\[
\boxed{
E=
\begin{bmatrix}
1&2&0\\
2&0&-2\\
0&2&1
\end{bmatrix}
}
\]

As a consistency check, the normalized coordinates are
\[
K=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix},
\]
\[
\hat{\mathbf{x}}_1=
K^{-1}
\begin{bmatrix}
400\\200\\1
\end{bmatrix}
=
\begin{bmatrix}
0\\-\tfrac12\\1
\end{bmatrix},
\qquad
\hat{\mathbf{x}}_2=
K^{-1}
\begin{bmatrix}
480\\260\\1
\end{bmatrix}
=
\begin{bmatrix}
\tfrac25\\-\tfrac15\\1
\end{bmatrix}.
\]
Then
\[
E\hat{\mathbf{x}}_1=
\begin{bmatrix}
1&2&0\\
2&0&-2\\
0&2&1
\end{bmatrix}
\begin{bmatrix}
0\\-\tfrac12\\1
\end{bmatrix}
=
\begin{bmatrix}
-1\\-2\\0
\end{bmatrix},
\]
and
\[
\hat{\mathbf{x}}_2^\top E\hat{\mathbf{x}}_1
=
\begin{bmatrix}
\tfrac25&-\tfrac15&1
\end{bmatrix}
\begin{bmatrix}
-1\\-2\\0
\end{bmatrix}
=
-\frac25+\frac25+0=0.
\]

Therefore the scaled essential matrix is
\[
\boxed{
E=
\begin{bmatrix}
1&2&0\\
2&0&-2\\
0&2&1
\end{bmatrix}
}.
\]
