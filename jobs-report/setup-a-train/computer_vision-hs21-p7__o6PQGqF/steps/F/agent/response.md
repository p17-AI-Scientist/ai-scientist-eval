

### 1. Compute the 3D Point Position $\mathbf{X}$

We are given that the point $\mathbf{X}$ projects to $\mathbf{x}_1 = (400, 200)^\top$ in image $I_1$ and lies on the plane $z = 3$. Since $C_1 = [I \mid \mathbf{0}]$, the world coordinate system is aligned with camera 1's coordinate system. Thus, the $Z$-coordinate of the 3D point is $Z = 3$.

The projection equation is $\lambda \mathbf{x}_1 = K [I \mid \mathbf{0}] \mathbf{X}$. Using the intrinsic matrix $K$ from Part B:
$$ \lambda \begin{bmatrix} 400 \\ 200 \\ 1 \end{bmatrix} = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} X \\ Y \\ 3 \end{bmatrix} $$
From the third row, $\lambda = 3$. We substitute $\lambda=3$ and $Z=3$ into the first two rows:
- Row 1: $3(400) = 200X + 400(3) \implies 1200 = 200X + 1200 \implies X = 0$.
- Row 2: $3(200) = 200Y + 300(3) \implies 600 = 200Y + 900 \implies 200Y = -300 \implies Y = -1.5$.

Thus, the 3D point is:
$$ \mathbf{X} = \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix} $$

### 2. Compute the 2D Reprojection $\hat{\mathbf{x}}_2$

We project $\mathbf{X}$ into image $I_2$ using the camera matrix $C_2 = [R \mid \mathbf{t}]$ and intrinsic matrix $K$.
First, compute the coordinates of $\mathbf{X}$ in camera 2's frame ($\mathbf{X}_2 = R\mathbf{X} + \mathbf{t}$):
$$ R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \quad \mathbf{t} = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} $$
$$ \mathbf{X}_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 3 \\ -1.5 \\ 0 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ -0.5 \\ 2 \end{bmatrix} $$
Now, project $\mathbf{X}_2$ to pixel coordinates $\hat{\mathbf{x}}_2 = K \mathbf{X}_2$ (normalized by the last element):
$$ K \mathbf{X}_2 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ -0.5 \\ 2 \end{bmatrix} = \begin{bmatrix} 200(1) + 400(2) \\ 200(-0.5) + 300(2) \\ 2 \end{bmatrix} = \begin{bmatrix} 1000 \\ 500 \\ 2 \end{bmatrix} $$
Dividing by the homogeneous coordinate $w=2$:
$$ \hat{\mathbf{x}}_2 = \begin{bmatrix} 500 \\ 250 \end{bmatrix} $$

### 3. Compute the Residual

The observed point is $\mathbf{x}_2 = (480, 260)^\top$. The residual vector $\mathbf{r}$ is the difference between the observed and reprojected coordinates:
$$ \mathbf{r} = \mathbf{x}_2 - \hat{\mathbf{x}}_2 = \begin{bmatrix} 480 \\ 260 \end{bmatrix} - \begin{bmatrix} 500 \\ 250 \end{bmatrix} = \begin{bmatrix} -20 \\ 10 \end{bmatrix} $$

**Final Answer:**
The 3D point position is $\mathbf{X} = (0, -1.5, 3)^\top$.
The 2D reprojection residual in pixels is $\begin{bmatrix} -20 \\ 10 \end{bmatrix}$.