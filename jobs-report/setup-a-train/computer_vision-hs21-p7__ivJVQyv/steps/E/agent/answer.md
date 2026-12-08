# Question E — Residual of the Fundamental Matrix Constraint

For corresponding homogeneous pixel coordinates \(\mathbf{x}_1,\mathbf{x}_2\), the fundamental matrix constraint is
\[
\mathbf{x}_2^\top F\,\mathbf{x}_1=0.
\]
The residual is therefore
\[
r_F=\mathbf{x}_2^\top F\,\mathbf{x}_1.
\]

Using
\[
F=K^{-T}E K^{-1},
\]
we can avoid assembling \(F\) explicitly:
\[
r_F
=
\mathbf{x}_2^\top K^{-T}E K^{-1}\mathbf{x}_1
=
(K^{-1}\mathbf{x}_2)^\top E\,(K^{-1}\mathbf{x}_1).
\]
Thus the residual equals the epipolar residual in normalized coordinates:
\[
r_F=\hat{\mathbf{x}}_2^\top E\,\hat{\mathbf{x}}_1.
\]

With
\[
K=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix},
\qquad
K^{-1}=
\begin{bmatrix}
1/200&0&-2\\
0&1/200&-3/2\\
0&0&1
\end{bmatrix},
\]
the normalized coordinates are
\[
\hat{\mathbf{x}}_1
=
K^{-1}
\begin{bmatrix}
400\\200\\1
\end{bmatrix}
=
\begin{bmatrix}
0\\-\tfrac12\\1
\end{bmatrix},
\]
and
\[
\hat{\mathbf{x}}_2
=
K^{-1}
\begin{bmatrix}
480\\260\\1
\end{bmatrix}
=
\begin{bmatrix}
\tfrac25\\-\tfrac15\\1
\end{bmatrix}.
\]

From Question A,
\[
E=
\begin{bmatrix}
1&2&0\\
2&0&-2\\
0&2&1
\end{bmatrix}.
\]
Compute
\[
E\hat{\mathbf{x}}_1
=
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
\end{bmatrix}.
\]
Then
\[
r_F
=
\hat{\mathbf{x}}_2^\top E\hat{\mathbf{x}}_1
=
\begin{bmatrix}
\tfrac25&-\tfrac15&1
\end{bmatrix}
\begin{bmatrix}
-1\\-2\\0
\end{bmatrix}
=
-\frac25+\frac25+0
=
0.
\]

Therefore the residual of the Fundamental Matrix constraint is
\[
\boxed{
r_F=\mathbf{x}_2^\top F\,\mathbf{x}_1=0
}.
\]

So the given correspondence satisfies the epipolar constraint exactly.
