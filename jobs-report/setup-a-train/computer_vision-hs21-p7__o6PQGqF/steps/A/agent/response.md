

To compute the Essential Matrix $E$, we must first determine the relative rotation $R$ and relative translation $t$ between the two camera poses. The Essential Matrix is defined in terms of the normalized camera coordinates and relates the relative pose as $E = [t]_\times R$, where $[t]_\times$ is the skew-symmetric cross-product matrix of the translation vector $t$.

### 1. Extract Relative Pose $(R, t)$
The camera matrices are given as transformations from world space to camera space:
$$ C_1 = [I \mid \mathbf{0}] \implies \mathbf{x}_1 = \mathbf{X}_w $$
$$ C_2 = [R \mid \mathbf{t}] \implies \mathbf{x}_2 = R \mathbf{X}_w + \mathbf{t} $$

Substituting $\mathbf{X}_w = \mathbf{x}_1$ from the first equation into the second gives the transformation from camera 1's coordinate system to camera 2's coordinate system:
$$ \mathbf{x}_2 = R \mathbf{x}_1 + \mathbf{t} $$
Thus, the relative rotation and translation from $C_1$ to $C_2$ are exactly the $R$ and $t$ blocks of $C_2$:
$$ R = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \quad \mathbf{t} = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix} $$

### 2. Compute the Skew-Symmetric Matrix $[\mathbf{t}]_\times$
Using the standard definition for a vector $\mathbf{t} = (t_x, t_y, t_z)^\top$:
$$ [\mathbf{t}]_\times = \begin{bmatrix} 0 & -t_z & t_y \\ t_z & 0 & -t_x \\ -t_y & t_x & 0 \end{bmatrix} = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & -2 \\ -1 & 2 & 0 \end{bmatrix} $$

### 3. Compute the Essential Matrix $E$
We now compute the product $E = [\mathbf{t}]_\times R$:
$$ E = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & -2 \\ -1 & 2 & 0 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix} $$
Carrying out the matrix multiplication:
- **Row 1:** 
  $0(0) + (-2)(0) + 1(-1) = -1$
  $0(0) + (-2)(1) + 1(0) = -2$
  $0(1) + (-2)(0) + 1(0) = 0$
- **Row 2:** 
  $2(0) + 0(0) + (-2)(-1) = 2$
  $2(0) + 0(1) + (-2)(0) = 0$
  $2(1) + 0(0) + (-2)(0) = 2$
- **Row 3:** 
  $(-1)(0) + 2(0) + 0(-1) = 0$
  $(-1)(0) + 2(1) + 0(0) = 2$
  $(-1)(1) + 2(0) + 0(0) = -1$

This yields:
$$ E = \begin{bmatrix} -1 & -2 & 0 \\ 2 & 0 & 2 \\ 0 & 2 & -1 \end{bmatrix} $$

### 4. Scale the Solution
The problem requires scaling $E$ so that the value in the bottom-right corner is $1$. Since the current bottom-right element is $-1$, we multiply the entire matrix by $-1$:
$$ E = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix} $$

**Final Answer:**
$$ E = \begin{bmatrix} 1 & 2 & 0 \\ -2 & 0 & -2 \\ 0 & -2 & 1 \end{bmatrix} $$