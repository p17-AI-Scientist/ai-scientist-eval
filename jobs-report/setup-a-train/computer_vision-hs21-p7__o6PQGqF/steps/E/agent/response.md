

### Residual of the Fundamental Matrix Constraint

The epipolar constraint for corresponding points in pixel coordinates is given by:
$$ \mathbf{x}_2^\top F \mathbf{x}_1 = 0 $$
where $\mathbf{x}_1, \mathbf{x}_2$ are homogeneous 2D points. The Fundamental Matrix $F$ can be expressed in terms of the Essential Matrix $E$ and the intrinsic matrix $K$ as $F = K^{-\top} E K^{-1}$. Substituting this into the constraint gives:
$$ \mathbf{x}_2^\top (K^{-\top} E K^{-1}) \mathbf{x}_1 = (K^{-1} \mathbf{x}_2)^\top E (K^{-1} \mathbf{x}_1) = 0 $$
This shows that the constraint can be evaluated directly in **normalized coordinates** $\mathbf{u}_i = K^{-1} \mathbf{x}_i$, avoiding the explicit computation of $F$. The algebraic residual is therefore $r = \mathbf{u}_2^\top E \mathbf{u}_1$.

#### 1. Convert Pixel Coordinates to Normalized Coordinates
We interpret the given keypoints as homogeneous vectors: $\mathbf{x}_1 = [400, 200, 1]^\top$ and $\mathbf{x}_2 = [480, 260, 1]^\top$.
Using the inverse intrinsic matrix $K^{-1} = \begin{bmatrix} 1/200 & 0 & -2 \\ 0 & 1/200 & -1.5 \\ 0 & 0 & 1 \end{bmatrix}$, we compute:
$$ \mathbf{u}_1 = K^{-1} \mathbf{x}_1 = \begin{bmatrix} \frac{400}{200} - 2 \\ \frac{200}{200} - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} $$
$$ \mathbf{u}_2 = K^{-1} \mathbf{x}_2 = \begin{bmatrix} \frac{480}{200} - 2 \\ \frac{260}{200} - 1.5 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.4 \\ -0.2 \\ 1 \end{bmatrix} $$

#### 2. Compute the Residual
Using the Essential Matrix $E$ from Part A:
$$ E = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix} $$
First, compute the epipolar line in image 2 (in normalized coordinates) for the point $\mathbf{u}_1$:
$$ \mathbf{l}_2 = E \mathbf{u}_1 = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix} \begin{bmatrix} 0 \\ -0.5 \\ 1 \end{bmatrix} = \begin{bmatrix} -1 \\ -2 \\ 2 \end{bmatrix} $$
The residual is the dot product of $\mathbf{u}_2$ with this line $\mathbf{l}_2$:
$$ r = \mathbf{u}_2^\top \mathbf{l}_2 = \begin{bmatrix} 0.4 & -0.2 & 1 \end{bmatrix} \begin{bmatrix} -1 \\ -2 \\ 2 \end{bmatrix} = 0.4(-1) + (-0.2)(-2) + 1(2) $$
$$ r = -0.4 + 0.4 + 2 = 2 $$

**Final Answer:**
The algebraic residual of the Fundamental Matrix constraint for the given correspondence is **2**.