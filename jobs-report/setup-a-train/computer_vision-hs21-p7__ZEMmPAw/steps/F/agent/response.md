

# Answer to Question F

To compute the 3D point position and the 2D reprojection residual, we proceed in three steps:
1.  Back-project the observation $\mathbf{x}_1$ onto the plane $z=3$ to find the 3D point $\mathbf{X}$.
2.  Transform $\mathbf{X}$ to the coordinate system of Camera 2 and project it to pixel coordinates to obtain the reprojected point $\mathbf{x}_{reprojected}$.
3.  Compute the residual vector between the reprojected point and the observation $\mathbf{x}_2$.

### 1. Recovering the 3D Point $\mathbf{X}$
Camera 1 is located at the world origin with identity orientation ($C_1 = [I|0]$). The projection of a 3D point $\mathbf{X} = (X, Y, Z)^\top$ to the image plane is given by $\mathbf{x}_1 \sim K \mathbf{X}$.

First, we convert the pixel coordinates $\mathbf{x}_1 = (400, 200)^\top$ to normalized camera coordinates $\hat{\mathbf{x}}_1 = (x, y, 1)^\top$ using the intrinsic matrix $K$ derived in Question B:
$$
K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}
$$
The normalized coordinates are:
$$
\hat{\mathbf{x}}_1 = K^{-1} \mathbf{x}_1 = \begin{bmatrix} \frac{400 - 400}{200} \\ \frac{200 - 300}{200} \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}
$$
The problem states that the 3D point $\mathbf{X}$ lies on the plane $z=3$. In the coordinate frame of Camera 1, this corresponds to $Z=3$. The 3D point is obtained by scaling the normalized ray by the depth:
$$
\mathbf{X} = Z \cdot \hat{\mathbf{x}}_1 = 3 \cdot \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix}
$$
Thus, the 3D point position is **$\mathbf{X} = (0, -1.5, 3)^\top$**.

### 2. Reprojection into Image $I_2$
We now transform $\mathbf{X}$ into the coordinate system of Camera 2. The relative pose of Camera 2 is given by rotation $R$ and translation $t$:
$$
R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \quad t = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
$$
The coordinates of $\mathbf{X}$ in Camera 2 frame, denoted $\mathbf{X}_2$, are calculated as $\mathbf{X}_2 = R\mathbf{X} + t$:
$$
R\mathbf{X} = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} \begin{bmatrix} 0 \\ -1.5 \\ 3 \end{bmatrix} = \begin{bmatrix} 3 \\ -1.5 \\ 0 \end{bmatrix}
$$
$$
\mathbf{X}_2 = \begin{bmatrix} 3 \\ -1.5 \\ 0 \end{bmatrix} + \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ -0.5 \\ 2 \end{bmatrix}
$$
Next, we project $\mathbf{X}_2$ to pixel coordinates $\mathbf{x}_{reprojected} = (u, v)^\top$ using $K$:
$$
\begin{bmatrix} u \\ v \\ 1 \end{bmatrix} \sim \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ -0.5 \\ 2 \end{bmatrix} = \begin{bmatrix} 200(1) + 0(-0.5) + 400(2) \\ 0(1) + 200(-0.5) + 300(2) \\ 2 \end{bmatrix} = \begin{bmatrix} 1000 \\ 500 \\ 2 \end{bmatrix}
$$
Dividing by the third component (homogeneous coordinate) to get pixel values:
$$
u = \frac{1000}{2} = 500, \quad v = \frac{500}{2} = 250
$$
So, the reprojected point is **$\mathbf{x}_{reprojected} = (500, 250)^\top$**.

### 3. Computing the Residual
The 2D reprojection residual $\mathbf{r}$ is defined as the difference between the reprojected point and the observed point $\mathbf{x}_2 = (480, 260)^\top$:
$$
\mathbf{r} = \mathbf{x}_{reprojected} - \mathbf{x}_2 = \begin{bmatrix} 500 \\ 250 \end{bmatrix} - \begin{bmatrix} 480 \\ 260 \end{bmatrix} = \begin{bmatrix} 20 \\ -10 \end{bmatrix}
$$

**Final Answer:**
The 3D point position is $\mathbf{X} = (0, -1.5, 3)^\top$ and the 2D reprojection residual is $\mathbf{r} = (20, -10)^\top$.