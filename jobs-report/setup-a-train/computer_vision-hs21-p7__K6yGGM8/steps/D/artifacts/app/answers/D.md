# Question D: Projection Matrices

For a pinhole camera, the full projection matrix maps homogeneous world coordinates \(\mathbf{X}=(X,Y,Z,1)^\top\) to homogeneous image coordinates \(\mathbf{x}=(u,v,1)^\top\):
\[
\mathbf{x} \sim P\mathbf{X}.
\]
If the world-to-camera transform is \([R\mid t]\), then
\[
P=K[R\mid t],
\]
where \(K\) contains the intrinsic parameters.

From Question B,
\[
K=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix}.
\]

For the first camera,
\[
C_1=[I\mid 0]=
\begin{bmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&1&0
\end{bmatrix}.
\]
Therefore
\[
P_1=K[I\mid 0]=[K\mid 0],
\]
so
\[
\boxed{
P_1=
\begin{bmatrix}
200&0&400&0\\
0&200&300&0\\
0&0&1&0
\end{bmatrix}
}.
\]

For the second camera,
\[
C_2=[R\mid t]=
\begin{bmatrix}
0&0&1&-2\\
0&1&0&1\\
-1&0&0&2
\end{bmatrix}.
\]
Thus
\[
P_2=K[R\mid t]
=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix}
\begin{bmatrix}
0&0&1&-2\\
0&1&0&1\\
-1&0&0&2
\end{bmatrix}.
\]
Performing the multiplication gives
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

Therefore the projection matrices for the two images are
\[
\boxed{
P_1=
\begin{bmatrix}
200&0&400&0\\
0&200&300&0\\
0&0&1&0
\end{bmatrix},
\qquad
P_2=
\begin{bmatrix}
-400&0&200&400\\
-300&200&0&800\\
-1&0&0&2
\end{bmatrix}
}.
\]
