# Question F — 3D Point and Reprojection Residual

The first camera has projection matrix

\[
P_1=K[I\mid 0]
=
\begin{bmatrix}
200&0&400&0\\
0&200&300&0\\
0&0&1&0
\end{bmatrix}.
\]

For a world point \(\mathbf{X}=(X,Y,Z)^\top\), camera 1 observes

\[
u_1=200\frac{X}{Z}+400,\qquad
v_1=200\frac{Y}{Z}+300.
\]

We are given that \(\mathbf{X}\) lies on the plane \(Z=3\), and that its noise-free observation in \(I_1\) is

\[
\mathbf{x}_1=(400,200)^\top.
\]

Thus

\[
400=200\frac{X}{3}+400
\quad\Longrightarrow\quad
X=0,
\]

and

\[
200=200\frac{Y}{3}+300
\quad\Longrightarrow\quad
200\frac{Y}{3}=-100
\quad\Longrightarrow\quad
Y=-\frac{3}{2}.
\]

Therefore the 3D point is

\[
\boxed{
\mathbf{X}=
\begin{bmatrix}
0\\[2pt]
-\tfrac32\\[2pt]
3
\end{bmatrix}.
}
\]

Now project this point into the second camera. The transformation from world to camera 2 is

\[
\mathbf{X}_{c2}=R\mathbf{X}+t,
\]

where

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

Compute

\[
R\mathbf{X}
=
\begin{bmatrix}
0&0&1\\
0&1&0\\
-1&0&0
\end{bmatrix}
\begin{bmatrix}
0\\[2pt]
-\tfrac32\\[2pt]
3
\end{bmatrix}
=
\begin{bmatrix}
3\\[2pt]
-\tfrac32\\[2pt]
0
\end{bmatrix}.
\]

Adding the translation gives

\[
\mathbf{X}_{c2}
=
\begin{bmatrix}
3\\[2pt]
-\tfrac32\\[2pt]
0
\end{bmatrix}
+
\begin{bmatrix}
-2\\1\\2
\end{bmatrix}
=
\begin{bmatrix}
1\\[2pt]
-\tfrac12\\[2pt]
2
\end{bmatrix}.
\]

Thus the normalized coordinates in camera 2 are

\[
\left(\frac{X_{c2}}{Z_{c2}},\frac{Y_{c2}}{Z_{c2}}\right)
=
\left(\frac12,-\frac14\right).
\]

Applying the intrinsic matrix \(K\), the predicted pixel location in \(I_2\) is

\[
u_2=200\left(\frac12\right)+400=500,
\]

\[
v_2=200\left(-\frac14\right)+300=250.
\]

Hence the predicted projection is

\[
\boxed{
\hat{\mathbf{x}}_2=(500,250)^\top.
}
\]

The observed point is \(\mathbf{x}_2=(480,260)^\top\). Therefore the reprojection residual is

\[
\mathbf{r}
=
\hat{\mathbf{x}}_2-\mathbf{x}_2
=
\begin{bmatrix}
500\\250
\end{bmatrix}
-
\begin{bmatrix}
480\\260
\end{bmatrix}
=
\boxed{
\begin{bmatrix}
20\\
-10
\end{bmatrix}
\text{ pixels}.
}
\]

Equivalently, using the opposite sign convention,

\[
\mathbf{r}'=\mathbf{x}_2-\hat{\mathbf{x}}_2=(-20,10)^\top.
\]

So the 3D point is

\[
\boxed{
\mathbf{X}=\left(0,-\frac32,3\right)^\top,
}
\]

its predicted reprojection in \(I_2\) is

\[
\boxed{
\hat{\mathbf{x}}_2=(500,250)^\top,
}
\]

and the reprojection residual relative to \(\mathbf{x}_2=(480,260)^\top\) is

\[
\boxed{
(20,-10)\text{ pixels}
}
\]

under the convention \(\mathbf{r}=\hat{\mathbf{x}}_2-\mathbf{x}_2\).
