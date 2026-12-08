## Question D — Projection matrices

A full camera projection matrix maps homogeneous world coordinates \(\mathbf X=(X,Y,Z,1)^\top\) to homogeneous pixel coordinates:

\[
\mathbf x \sim P\mathbf X.
\]

For a camera with world-to-camera transformation \([R\mid t]\) and intrinsic matrix \(K\),

\[
P=K[R\mid t].
\]

Using

\[
K=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix},
\]

and the given camera poses

\[
C_1=[I\mid 0]
=
\begin{bmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&1&0
\end{bmatrix},
\qquad
C_2=[R\mid t]
=
\begin{bmatrix}
0&0&1&-2\\
0&1&0&1\\
-1&0&0&2
\end{bmatrix},
\]

the projection matrix of the first image is

\[
P_1=K[I\mid 0]
=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix}
\begin{bmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&1&0
\end{bmatrix},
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

For the second image,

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

Multiplying gives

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

Thus the two image projection matrices are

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
\end{bmatrix}.
}
\]

Here \(P_1\) maps world coordinates expressed in the first camera frame to pixels in \(I_1\), and \(P_2\) maps the same world coordinates to pixels in \(I_2\) using the given relative pose \(C_2=[R\mid t]\).
