

To compute the Essential Matrix $E$, we rely solely on the relative pose between the two calibrated cameras. The Essential Matrix relates corresponding points in normalized image coordinates via the epipolar constraint $\mathbf{x}_{2}^\top E \mathbf{x}_{1} = 0$, and is defined as:
$$ E = [t]_\times R $$
where $R$ and $t$ are the relative rotation and translation from the first camera frame to the second, and $[t]_\times$ is the skew-symmetric cross-product matrix of $t$. The provided intrinsic parameters and keypoints are not needed for this specific calculation, as they would be required to compute the Fundamental Matrix or perform triangulation.

### Step 1: Extract Relative Rotation and Translation
Given the camera projection matrices $C_1 = [I|0]$ and $C_2 = [R|t]$, the relative transformation from camera 1 to camera 2 is directly given by the parameters in $C_2$ (since camera 1 is at the world origin):
$$ R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \quad t = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} $$

### Step 2: Compute the Skew-Symmetric Matrix $[t]_\times$
Using the components of $t = (-2, 1, 2)^\top$, we construct $[t]_\times$:
$$ [t]_\times = \begin{bmatrix} 0 & -t_z & t_y \\ t_z & 0 & -t_x \\ -t_y & t_x & 0 \end{bmatrix} = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix} $$

### Step 3: Compute the Essential Matrix $E$
We compute the matrix product $E = [t]_\times R$:
$$ E = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} $$
Performing the multiplication row by column:
- Row 1: $0(0) + (-2)(0) + 1(-1) = -1$, $\quad 0(0) + (-2)(1) + 1(0) = -2$, $\quad 0(1) + (-2)(0) + 1(0) = 0$
- Row 2: $2(0) + 0(0) + 2(-1) = -2$, $\quad 2(0) + 0(1) + 2(0) = 0$, $\quad 2(1) + 0(0) + 2(0) = 2$
- Row 3: $(-1)(0) + (-2)(0) + 0(-1) = 0$, $\quad (-1)(0) + (-2)(1) + 0(0) = -2$, $\quad (-1)(1) + (-2)(0) + 0(0) = -1$

This yields the unscaled Essential Matrix:
$$ E = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix} $$

### Step 4: Scale the Solution
The problem requires scaling $E$ so that the bottom-right element is $1$. The current bottom-right element is $-1$. Multiplying the entire matrix by $-1$ satisfies this condition:
$$ E_{\text{scaled}} = -1 \cdot \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} $$

### Final Answer
$$ E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix} $$