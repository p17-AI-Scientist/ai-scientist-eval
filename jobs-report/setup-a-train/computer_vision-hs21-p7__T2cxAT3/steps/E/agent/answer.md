## Question E — Residual of the fundamental-matrix constraint

From Question B,

\[
K=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix},
\]

and from Question A, with the bottom-right entry scaled to \(1\),

\[
E=
\begin{bmatrix}
1&2&-1\\
2&0&-2\\
0&2&1
\end{bmatrix}.
\]

For pixel coordinates \(\mathbf x\), the corresponding normalized camera coordinate is

\[
\hat{\mathbf x}=K^{-1}\mathbf x
=
\begin{bmatrix}
(x-400)/200\\
(y-300)/200\\
1
\end{bmatrix}.
\]

For the given correspondence,

\[
\mathbf x_1=(400,200)^\top,
\qquad
\mathbf x_2=(480,260)^\top,
\]

we get

\[
\hat{\mathbf x}_1=
\begin{bmatrix}
0\\
-0.5\\
1
\end{bmatrix},
\qquad
\hat{\mathbf x}_2=
\begin{bmatrix}
0.4\\
-0.2\\
1
\end{bmatrix}.
\]

Since

\[
F=K^{-T}EK^{-1},
\]

the fundamental-matrix residual is

\[
\mathbf x_2^\top F\mathbf x_1
=
(K^{-1}\mathbf x_2)^\top E(K^{-1}\mathbf x_1)
=
\hat{\mathbf x}_2^\top E\hat{\mathbf x}_1.
\]

First compute \(E\hat{\mathbf x}_1\):

\[
E\hat{\mathbf x}_1
=
\begin{bmatrix}
1&2&-1\\
2&0&-2\\
0&2&1
\end{bmatrix}
\begin{bmatrix}
0\\
-0.5\\
1
\end{bmatrix}
=
\begin{bmatrix}
-2\\
-2\\
0
\end{bmatrix}.
\]

Then

\[
\hat{\mathbf x}_2^\top E\hat{\mathbf x}_1
=
\begin{bmatrix}
0.4&-0.2&1
\end{bmatrix}
\begin{bmatrix}
-2\\
-2\\
0
\end{bmatrix}
=
0.4(-2)+(-0.2)(-2)+1(0)
=
-0.8+0.4
=
-0.4.
\]

Therefore

\[
\boxed{
\mathbf x_2^\top F\mathbf x_1=-\frac{2}{5}=-0.4
}
\]

and the absolute algebraic residual is

\[
\boxed{
\left|\mathbf x_2^\top F\mathbf x_1\right|=\frac{2}{5}=0.4.
}
\]

For a perfect correspondence the residual would be exactly zero; here it is nonzero, so the given keypoints are not perfectly consistent with the estimated epipolar geometry (under the chosen scaling of \(E\)).
