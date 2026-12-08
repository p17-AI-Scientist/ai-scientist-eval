# Question F: 3D Point and Reprojection Residual

For image \(I_1\), the camera projection matrix is
\[
P_1=K[I\mid 0],
\]
so a pixel \(\mathbf{x}_1=(u,v,1)^\top\) back-projects to the camera-1 ray
\[
\mathbf{X}\sim K^{-1}\mathbf{x}_1.
\]
Since the first camera is at the world origin with identity rotation, these camera coordinates are also world coordinates.

From Question B,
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
\frac{1}{200}&0&-2\\
0&\frac{1}{200}&-\frac32\\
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
we obtain
\[
K^{-1}\mathbf{x}_1
=
\begin{bmatrix}
0\\[2pt]
-\frac12\\[2pt]
1
\end{bmatrix}.
\]
Thus the back-projected ray is
\[
\mathbf{X}
=
\lambda
\begin{bmatrix}
0\\[2pt]
-\frac12\\[2pt]
1
\end{bmatrix}
=
\begin{bmatrix}
0\\[2pt]
-\frac{\lambda}{2}\\[2pt]
\lambda
\end{bmatrix}.
\]
The point lies in the plane \(z=3\), so \(\lambda=3\). Therefore the 3D point is
\[
\boxed{
\mathbf{X}
=
\begin{bmatrix}
0\\[2pt]
-\frac32\\[2pt]
3
\end{bmatrix}
}.
\]

Now project this point into the second camera. The second camera has world-to-camera transform
\[
C_2=[R\mid t]=
\begin{bmatrix}
0&0&1&-2\\
0&1&0&1\\
-1&0&0&2
\end{bmatrix},
\]
so its camera coordinates are
\[
\mathbf{X}_2=R\mathbf{X}+t.
\]
Here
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
Thus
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
-\frac32\\[2pt]
3
\end{bmatrix}
=
\begin{bmatrix}
3\\[2pt]
-\frac32\\[2pt]
0
\end{bmatrix},
\]
and therefore
\[
\mathbf{X}_2
=
\begin{bmatrix}
3\\[2pt]
-\frac32\\[2pt]
0
\end{bmatrix}
+
\begin{bmatrix}
-2\\1\\2
\end{bmatrix}
=
\begin{bmatrix}
1\\[2pt]
-\frac12\\[2pt]
2
\end{bmatrix}.
\]

Projecting with \(K\),
\[
\mathbf{x}_{2,\mathrm{pred}}
\sim
K\mathbf{X}_2
=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix}
\begin{bmatrix}
1\\[2pt]
-\frac12\\[2pt]
2
\end{bmatrix}
=
\begin{bmatrix}
200+800\\[2pt]
-100+600\\[2pt]
2
\end{bmatrix}
=
\begin{bmatrix}
1000\\[2pt]
500\\[2pt]
2
\end{bmatrix}.
\]
In pixel coordinates,
\[
\mathbf{x}_{2,\mathrm{pred}}
=
\begin{bmatrix}
1000/2\\[2pt]
500/2\\[2pt]
1
\end{bmatrix}
=
\begin{bmatrix}
500\\[2pt]
250\\[2pt]
1
\end{bmatrix}.
\]

The observed point is
\[
\mathbf{x}_2=
\begin{bmatrix}
480\\260\\1
\end{bmatrix}.
\]
Hence the reprojection residual, using the convention predicted minus observed, is
\[
\boxed{
\mathbf{r}
=
\mathbf{x}_{2,\mathrm{pred}}-\mathbf{x}_2
=
\begin{bmatrix}
500\\250
\end{bmatrix}
-
\begin{bmatrix}
480\\260
\end{bmatrix}
=
\begin{bmatrix}
20\\[2pt]
-10
\end{bmatrix}
\text{ pixels}.
}
\]
Equivalently, using observed minus predicted, the residual is
\[
\boxed{
\begin{bmatrix}
-20\\[2pt]
10
\end{bmatrix}
\text{ pixels}.
}
\]

The squared pixel error is
\[
\|\mathbf{r}\|^2=20^2+(-10)^2=400+100=500,
\]
so the pixel distance is \(\sqrt{500}\) pixels, though computing the norm was not required.
