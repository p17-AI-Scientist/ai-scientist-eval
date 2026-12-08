# Question A — Essential Matrix

The camera matrices are
\[
C_1=[I\mid 0],\qquad C_2=[R\mid t]
\]
with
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

For a point with homogeneous normalized image coordinates \(\hat x_1\) in camera 1 and \(\hat x_2\) in camera 2, the relative pose is
\[
X_2=R X_1+t,
\]
where \(X_1\sim \hat x_1\) and \(X_2\sim \hat x_2\). The epipolar constraint is
\[
\hat x_2^\top [t]_\times R\,\hat x_1=0.
\]
Hence the essential matrix is
\[
E=[t]_\times R.
\]

First compute the skew-symmetric matrix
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
Then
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
The bottom-right entry is \(-1\). Multiplying by \(-1\) gives bottom-right entry \(1\):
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

As a check, using \(K=\begin{bmatrix}200&0&400\\0&200&300\\0&0&1\end{bmatrix}\),
\[
\hat x_1=K^{-1}(400,200,1)^\top=(0,-\tfrac12,1)^\top,
\qquad
\hat x_2=K^{-1}(480,260,1)^\top=(\tfrac25,-\tfrac15,1)^\top.
\]
Then
\[
E\hat x_1=
\begin{bmatrix}
-1\\-2\\0
\end{bmatrix},
\]
and
\[
\hat x_2^\top E\hat x_1
=
(\tfrac25,-\tfrac15,1)
\begin{bmatrix}
-1\\-2\\0
\end{bmatrix}
=
-\frac25+\frac25=0,
\]
so the sign convention is consistent with the given perfect correspondence.

Therefore,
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
