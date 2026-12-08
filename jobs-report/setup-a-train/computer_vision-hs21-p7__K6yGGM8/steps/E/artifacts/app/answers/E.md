# Question E: Residual of the Fundamental Matrix Constraint

The Fundamental Matrix constraint for corresponding pixel points is
\[
\mathbf{x}_2^\top F\,\mathbf{x}_1=0.
\]
Using the relation between \(F\) and \(E\),
\[
F=K^{-T}E K^{-1},
\]
the residual can be written as
\[
\mathbf{x}_2^\top F\mathbf{x}_1
=
\mathbf{x}_2^\top K^{-T}E K^{-1}\mathbf{x}_1
=
(K^{-1}\mathbf{x}_2)^\top E\,(K^{-1}\mathbf{x}_1).
\]
Thus it suffices to normalize the two image points and evaluate the Essential Matrix residual
\[
\hat{\mathbf{x}}_2^\top E\,\hat{\mathbf{x}}_1,
\]
where
\[
\hat{\mathbf{x}}_1=K^{-1}\mathbf{x}_1,\qquad
\hat{\mathbf{x}}_2=K^{-1}\mathbf{x}_2.
\]

From Question B,
\[
K=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix},
\]
so
\[
K^{-1}=
\begin{bmatrix}
\frac{1}{200}&0&-2\\
0&\frac{1}{200}&-\frac{3}{2}\\
0&0&1
\end{bmatrix}.
\]

For
\[
\mathbf{x}_1=
\begin{bmatrix}
400\\200\\1
\end{bmatrix},
\]
we get
\[
\hat{\mathbf{x}}_1
=
K^{-1}\mathbf{x}_1
=
\begin{bmatrix}
0\\[2pt]
-\frac12\\[2pt]
1
\end{bmatrix}.
\]

For
\[
\mathbf{x}_2=
\begin{bmatrix}
480\\260\\1
\end{bmatrix},
\]
we get
\[
\hat{\mathbf{x}}_2
=
K^{-1}\mathbf{x}_2
=
\begin{bmatrix}
\frac25\\[2pt]
-\frac15\\[2pt]
1
\end{bmatrix}.
\]

From Question A, using the scaled Essential Matrix
\[
E=
\begin{bmatrix}
1&2&0\\
2&0&-2\\
0&2&1
\end{bmatrix},
\]
we compute
\[
E\hat{\mathbf{x}}_1
=
\begin{bmatrix}
1&2&0\\
2&0&-2\\
0&2&1
\end{bmatrix}
\begin{bmatrix}
0\\[2pt]
-\frac12\\[2pt]
1
\end{bmatrix}
=
\begin{bmatrix}
-1\\[2pt]
-2\\[2pt]
0
\end{bmatrix}.
\]

Therefore
\[
\hat{\mathbf{x}}_2^\top E\hat{\mathbf{x}}_1
=
\begin{bmatrix}
\frac25&-\frac15&1
\end{bmatrix}
\begin{bmatrix}
-1\\[2pt]
-2\\[2pt]
0
\end{bmatrix}
=
-\frac25+\frac25+0
=
0.
\]

Hence
\[
\mathbf{x}_2^\top F\mathbf{x}_1
=
0.
\]

\[
\boxed{\text{The residual of the Fundamental Matrix constraint is }0.}
\]

This means the given correspondence exactly satisfies the epipolar constraint. Equivalently, \(\mathbf{x}_2\) lies exactly on the epipolar line \(F\mathbf{x}_1\) in the second image.
