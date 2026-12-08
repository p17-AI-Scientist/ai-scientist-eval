## Question F — Reconstruction using the plane \(z=3\)

The first camera has pose \(C_1=[I\mid 0]\), so its camera frame coincides with world coordinates. Its projection matrix is

\[
P_1=
\begin{bmatrix}
200&0&400&0\\
0&200&300&0\\
0&0&1&0
\end{bmatrix}.
\]

For a 3D point \(\mathbf X=(X,Y,Z)^\top\) projecting to pixel \(\mathbf x_1=(u,v)^\top\) in image 1,

\[
u=200\frac{X}{Z}+400,
\qquad
v=200\frac{Y}{Z}+300.
\]

Given

\[
\mathbf x_1=(400,200)^\top,
\qquad
Z=3,
\]

we obtain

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
Y=-\frac{3}{2}=-1.5.
\]

Thus the 3D point is

\[
\boxed{
\mathbf X=\begin{bmatrix}0\\-1.5\\3\end{bmatrix}
=
\begin{bmatrix}0\\-\frac32\\3\end{bmatrix}.
}
\]

Now project \(\mathbf X\) into the second image. The second camera pose is

\[
C_2=[R\mid t]
=
\begin{bmatrix}
0&0&1&-2\\
0&1&0&1\\
-1&0&0&2
\end{bmatrix},
\]

so the camera-2 coordinates are

\[
\mathbf X_{c2}
=
R\mathbf X+t
=
\begin{bmatrix}
0&0&1\\
0&1&0\\
-1&0&0
\end{bmatrix}
\begin{bmatrix}
0\\-1.5\\3
\end{bmatrix}
+
\begin{bmatrix}
-2\\1\\2
\end{bmatrix}.
\]

Compute:

\[
R\mathbf X=
\begin{bmatrix}
3\\-1.5\\0
\end{bmatrix},
\]

hence

\[
\mathbf X_{c2}
=
\begin{bmatrix}
3\\-1.5\\0
\end{bmatrix}
+
\begin{bmatrix}
-2\\1\\2
\end{bmatrix}
=
\begin{bmatrix}
1\\-0.5\\2
\end{bmatrix}.
\]

The predicted pixel in image 2 is

\[
\hat{\mathbf x}_2
=
K\frac{\mathbf X_{c2}}{Z_{c2}}
=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix}
\begin{bmatrix}
1/2\\-1/4\\1
\end{bmatrix}.
\]

Therefore

\[
\hat u_2=200\cdot \frac12+400=500,
\qquad
\hat v_2=200\cdot\left(-\frac14\right)+300=250.
\]

So

\[
\boxed{
\hat{\mathbf x}_2=(500,250)^\top.
}
\]

The observed point is

\[
\mathbf x_2=(480,260)^\top.
\]

Thus the reprojection residual is

\[
\boxed{
\mathbf r
=
\mathbf x_2-\hat{\mathbf x}_2
=
(480,260)^\top-(500,250)^\top
=
(-20,10)^\top
\text{ pixels}.
}
\]

Equivalently, using the opposite sign convention,

\[
\hat{\mathbf x}_2-\mathbf x_2=(20,-10)^\top
\text{ pixels}.
\]

The squared reprojection error is

\[
\boxed{
\|\mathbf r\|^2=(-20)^2+10^2=500
\text{ pixels}^2.
}
\]

In summary:

\[
\boxed{
\mathbf X=(0,-1.5,3)^\top,
\qquad
\hat{\mathbf x}_2=(500,250)^\top,
\qquad
\mathbf r=\mathbf x_2-\hat{\mathbf x}_2=(-20,10)^\top.
}
\]
