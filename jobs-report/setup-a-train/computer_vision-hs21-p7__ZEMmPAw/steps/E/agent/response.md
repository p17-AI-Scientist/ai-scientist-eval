

# Answer to Question E

The residual of the Fundamental Matrix constraint for a correspondence $(\mathbf{x}_1, \mathbf{x}_2)$ is the scalar value obtained by evaluating the epipolar equation:
$$
r = \mathbf{x}_2^\top F \mathbf{x}_1
$$
Following the hint, we avoid explicitly computing the $3 \times 3$ Fundamental Matrix $F$. Instead, we leverage the relationship between pixel coordinates $\mathbf{x}$ and normalized camera coordinates $\hat{\mathbf{x}}$, where $\mathbf{x} = K \hat{\mathbf{x}}$. Substituting this into the epipolar constraint:
$$
\mathbf{x}_2^\top F \mathbf{x}_1 = (K \hat{\mathbf{x}}_2)^\top F (K \hat{\mathbf{x}}_1) = \hat{\mathbf{x}}_2^\top (K^\top F K) \hat{\mathbf{x}}_1
$$
Since $F = K^{-\top} E K^{-1}$, we have $K^\top F K = E$. Thus, the residual can be computed entirely in normalized coordinates:
$$
r = \hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1
$$

### 1. Compute Normalized Coordinates
Using the intrinsic parameters $f_x = f_y = 200$ and principal point $(c_x, c_y) = (400, 300)$, we convert the given pixel coordinates to normalized homogeneous coordinates $\hat{\mathbf{x}} = \left( \frac{u-c_x}{f_x}, \frac{v-c_y}{f_y}, 1 \right)^\top$.

For $\mathbf{x}_1 = (400, 200)^\top$:
$$
\hat{\mathbf{x}}_1 = \begin{bmatrix} \frac{400-400}{200} \\ \frac{200-300}{200} \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix}
$$

For $\mathbf{x}_2 = (480, 260)^\top$:
$$
\hat{\mathbf{x}}_2 = \begin{bmatrix} \frac{480-400}{200} \\ \frac{260-300}{200} \\ 1 \end{bmatrix} = \begin{bmatrix} 0.4 \\ -0.2 \\ 1 \end{bmatrix}
$$

### 2. Evaluate the Essential Constraint
We first compute the epipolar line $\mathbf{l}_2 = E \hat{\mathbf{x}}_1$ in the second image using the Essential Matrix $E$ from Question A:
$$
E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}
$$
$$
\mathbf{l}_2 = E \hat{\mathbf{x}}_1 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0(1) + (-0.5)(2) + 1(0) \\ 0(2) + (-0.5)(0) + 1(-2) \\ 0(0) + (-0.5)(2) + 1(1) \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}
$$

The residual $r$ is the dot product of $\hat{\mathbf{x}}_2$ and $\mathbf{l}_2$:
$$
r = \hat{\mathbf{x}}_2^\top \mathbf{l}_2 = \begin{bmatrix} 0.4 & -0.2 & 1 \end{bmatrix} \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}
$$
$$
r = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 + 0 = 0
$$

**Final Answer:**
The residual of the Fundamental Matrix constraint for the given correspondence is exactly **0**. This indicates that the keypoints $\mathbf{x}_1$ and $\mathbf{x}_2$ lie exactly on their respective epipolar lines according to the computed geometry.