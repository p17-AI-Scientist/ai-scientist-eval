# Question D — Projection Matrices

The intrinsic parameter matrix is
\[
K=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix}.
\]
The given matrices
\[
C_1=[I\mid 0],\qquad C_2=[R\mid t]
\]
map homogeneous world coordinates to normalized camera coordinates. The full camera projection matrices, which map homogeneous world coordinates directly to homogeneous pixel coordinates, are therefore
\[
P_1=K C_1,\qquad P_2=K C_2.
\]

For the first camera,
\[
C_1=
\begin{bmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&1&0
\end{bmatrix},
\]
so
\[
P_1=K[I\mid 0]
=
\begin{bmatrix}
200&0&400&0\\
0&200&300&0\\
0&0&1&0
\end{bmatrix}.
\]

For the second camera,
\[
C_2=
\begin{bmatrix}
0&0&1&-2\\
0&1&0&1\\
-1&0&0&2
\end{bmatrix}.
\]
Multiplying \(K C_2\),
\[
P_2=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix}
\begin{bmatrix}
0&0&1&-2\\
0&1&0&1\\
-1&0&0&2
\end{bmatrix}
=
\begin{bmatrix}
-400&0&200&400\\
-300&200&0&800\\
-1&0&0&2
\end{bmatrix}.
\]

Thus the projection matrices are
\[
\boxed{
P_1=
\begin{bmatrix}
200&0&400&0\\
0&200&300&0\\
0&0&1&0
\end{bmatrix}
}
\]
and
\[
\boxed{
P_2=
\begin{bmatrix}
-400&0&200&400\\
-300&200&0&800\\
-1&0&0&2
\end{bmatrix}
}.
\]

These matrices satisfy
\[
\mathbf{x}_1\sim P_1\mathbf{X},\qquad
\mathbf{x}_2\sim P_2\mathbf{X},
\]
where \(\mathbf{X}\) is a homogeneous 3D world point.
