

To solve this problem, we first reproject the 2D keypoint $\mathbf{x}_1$ into 3D space using the known geometry of the first camera and the plane constraint. Then, we project this 3D point into the second camera's image plane to find the reprojection, and finally, we compute the difference between the reprojection and the observed keypoint $\mathbf{x}_2$.

### Step 1: Reproject $\mathbf{x}_1$ to the 3D Ray

Since the first camera pose is $C_1 = [I|0]$, the world coordinate system is identical to the first camera's coordinate system. We can express the ray corresponding to $\mathbf{x}_1$ in normalized coordinates by applying the inverse intrinsic matrix $K^{-1}$ to the homogeneous pixel coordinates $\mathbf{u}_1 = (400, 200, 1)^\top$.

From Question B, $K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}$, so its inverse is:
$$ K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix} $$

The normalized ray direction $\mathbf{d}$ is:
$$ \mathbf{d} = K^{-1} \mathbf{u}_1 = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 400 \\ 200 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 - 2 \\ 1 - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} $$

Any point $\mathbf{X}$ on this ray can be written as $\mathbf{X} = \lambda \mathbf{d}$ for some depth $\lambda > 0$:
$$ \mathbf{X} = \lambda \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5\lambda \\ \lambda \end{bmatrix} $$

### Step 2: Intersect the Ray with the Plane $z=3$

We are given that the 3D point lies on the plane $z = 3$. The $z$-coordinate of our ray is $\lambda$. Therefore:
$$ \lambda = 3 $$

Substituting $\lambda = 3$ back into the equation for $\mathbf{X}$, we get the 3D point position:
$$ \mathbf{X} = \begin{bmatrix} 0 \\ -0.5(3) \\ 3 \end{bmatrix} = \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix} $$

### Step 3: Reproject $\mathbf{X}$ into Image $I_2$

Now we project the estimated 3D point $\mathbf{X}$ into the second image using the projection matrix $P_2$ from Question D:
$$ P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix} $$

The homogeneous pixel coordinates $\mathbf{u}_{2, \text{rep}}^{hom}$ are computed as $P_2 \mathbf{X}^{hom}$, where $\mathbf{X}^{hom} = (0, -1.5, 3, 1)^\top$:
$$ \mathbf{u}_{2, \text{rep}}^{hom} = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix} \begin{bmatrix} 0 \\ -1.5 \\ 3 \\ 1 \end{bmatrix} $$

Calculating each row:
- Row 1: $-400(0) + 0(-1.5) + 200(3) + 400(1) = 600 + 400 = 1000$
- Row 2: $-300(0) + 200(-1.5) + 0(3) + 800(1) = -300 + 800 = 500$
- Row 3: $-1(0) + 0(-1.5) + 0(3) + 2(1) = 2$

So, $\mathbf{u}_{2, \text{rep}}^{hom} = (1000, 500, 2)^\top$. To get the actual pixel coordinates, we divide by the homogeneous coordinate $w=2$:
$$ \mathbf{x}_{2, \text{rep}} = \begin{bmatrix} 1000/2 \\ 500/2 \end{bmatrix} = \begin{bmatrix} 500 \\ 250 \end{bmatrix} $$

### Step 4: Compute the Reprojection Residual

The observed keypoint in $I_2$ is $\mathbf{x}_2 = (480, 260)^\top$. The reprojection residual $\mathbf{r}$ is the difference between the reprojected point and the observed point:
$$ \mathbf{r} = \mathbf{x}_{2, \text{rep}} - \mathbf{x}_2 = \begin{bmatrix} 500 \\ 250 \end{bmatrix} - \begin{bmatrix} 480 \\ 260 \end{bmatrix} = \begin{bmatrix} 20 \\ -10 \end{bmatrix} $$

### Final Answer

The estimated 3D point position is $\mathbf{X} = (0, -1.5, 3)^\top$ and the 2D reprojection residual is $\mathbf{r} = (20, -10)^\top$.