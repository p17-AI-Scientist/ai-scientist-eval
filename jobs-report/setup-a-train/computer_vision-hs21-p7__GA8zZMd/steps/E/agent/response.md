

The Fundamental Matrix $F$ satisfies the epipolar constraint $\mathbf{u}_2^\top F \mathbf{u}_1 = 0$ for corresponding points $\mathbf{u}_1$ and $\mathbf{u}_2$ in pixel coordinates. We are given the keypoints:
$$ \mathbf{u}_1 = \begin{bmatrix} 400 \\ 200 \\ 1 \end{bmatrix}, \quad \mathbf{u}_2 = \begin{bmatrix} 480 \\ 260 \\ 1 \end{bmatrix} $$

The Fundamental Matrix is related to the Essential Matrix $E$ by the formula derived in Question C:
$$ F = K^{-\top} E K^{-1} $$
Substituting this into the epipolar constraint:
$$ \mathbf{u}_2^\top (K^{-\top} E K^{-1}) \mathbf{u}_1 = 0 $$
$$ (K^{-1} \mathbf{u}_2)^\top E (K^{-1} \mathbf{u}_1) = 0 $$

Let $\mathbf{x}_1 = K^{-1} \mathbf{u}_1$ and $\mathbf{x}_2 = K^{-1} \mathbf{u}_2$ be the normalized homogeneous coordinates. The constraint becomes:
$$ \mathbf{x}_2^\top E \mathbf{x}_1 = 0 $$
We need to compute the residual $r = \mathbf{x}_2^\top E \mathbf{x}_1$.

**1. Compute Normalized Coordinates**

The intrinsic matrix $K$ is:
$$ K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \implies K^{-1} = \begin{bmatrix} \frac{1}{200} & 0 & -2 \\ 0 & \frac{1}{200} & -1.5 \\ 0 & 0 & 1 \end{bmatrix} $$

For $\mathbf{u}_1$:
$$ \mathbf{x}_1 = K^{-1} \mathbf{u}_1 = \begin{bmatrix} \frac{1}{200} & 0 & -2 \\ 0 & \frac{1}{200} & -1.5 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 400 \\ 200 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 - 2 \\ 1 - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} $$

For $\mathbf{u}_2$:
$$ \mathbf{x}_2 = K^{-1} \mathbf{u}_2 = \begin{bmatrix} \frac{1}{200} & 0 & -2 \\ 0 & \frac{1}{200} & -1.5 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 480 \\ 260 \\ 1 \end{bmatrix} = \begin{bmatrix} 2.4 - 2 \\ 1.3 - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.4 \\ -0.2 \\ 1 \end{bmatrix} $$

**2. Compute the Residual**

Using the Essential Matrix $E$ from Question A:
$$ E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} $$

First, compute $E \mathbf{x}_1$:
$$ E \mathbf{x}_1 = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 1(0) + 2(-0.5) + 0(1) \\ 2(0) + 0(-0.5) - 2(1) \\ 0(0) + 2(-0.5) + 1(1) \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix} $$

Now, compute the dot product with $\mathbf{x}_2$:
$$ r = \mathbf{x}_2^\top (E \mathbf{x}_1) = \begin{bmatrix} 0.4 & -0.2 & 1 \end{bmatrix} \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix} $$
$$ r = 0.4(-1) + (-0.2)(-2) + 1(0) = -0.4 + 0.4 + 0 = 0 $$

The residual of the Fundamental Matrix constraint is **0**.