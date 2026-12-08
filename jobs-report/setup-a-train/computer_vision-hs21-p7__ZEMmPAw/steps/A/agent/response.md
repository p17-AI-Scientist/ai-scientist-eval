

# Answer to Question A

To compute the Essential Matrix $E$, we determine the relative rotation $R$ and translation $t$ between the two camera poses, then apply the definition $E = [t]_\times R$. The image parameters and keypoint coordinates are not needed here, as $E$ is fully determined by the relative camera geometry.

### 1. Extract Camera Parameters
The camera projection matrices are given in the standard form $C = [R_{cam} \mid t_{cam}]$:
$$
C_1 = [I \mid 0] \implies R_1 = I, \quad t_1 = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
$$
$$
C_2 = [R \mid t] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix} \implies R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \quad t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
$$

### 2. Relative Transformation
The relative rotation and translation that map points from the coordinate frame of camera 1 to camera 2 are:
$$
R = R_2 R_1^\top = R_2 I = R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}
$$
$$
t = t_2 - R t_1 = t_2 - R_2 \cdot \mathbf{0} = t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
$$

### 3. Skew-Symmetric Matrix
The skew-symmetric matrix for $t = (t_x, t_y, t_z)^\top = (-2, 1, 2)^\top$ is constructed as:
$$
[t]_\times = \begin{bmatrix} 0 & -t_z & t_y \\ t_z & 0 & -t_x \\ -t_y & t_x & 0 \end{bmatrix} = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix}
$$

### 4. Compute Essential Matrix $E$
The Essential Matrix is defined by the cross-product matrix of the translation and the relative rotation: $E = [t]_\times R$.
$$
E = \begin{bmatrix} 0 & -2 & 1 \\ 2 & 0 & 2 \\ -1 & -2 & 0 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}
$$
Performing the multiplication row-by-column:
- **Row 1:** $0(0) + (-2)(0) + 1(-1) = -1$, $\quad 0(0) + (-2)(1) + 1(0) = -2$, $\quad 0(1) + (-2)(0) + 1(0) = 0$
- **Row 2:** $2(0) + 0(0) + 2(-1) = -2$, $\quad 2(0) + 0(1) + 2(0) = 0$, $\quad 2(1) + 0(0) + 2(0) = 2$
- **Row 3:** $(-1)(0) + (-2)(0) + 0(-1) = 0$, $\quad (-1)(0) + (-2)(1) + 0(0) = -2$, $\quad (-1)(1) + (-2)(0) + 0(0) = -1$

This yields:
$$
E_{\text{raw}} = \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix}
$$

### 5. Scaling
The problem requires scaling $E$ so that the bottom-right element equals $1$. The current bottom-right element is $-1$. We multiply the entire matrix by $-1$:
$$
E = -1 \cdot \begin{bmatrix} -1 & -2 & 0 \\ -2 & 0 & 2 \\ 0 & -2 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}
$$

**Final Answer:**
$$
E = \begin{bmatrix} 1 & 2 & 0 \\ 2 & 0 & -2 \\ 0 & 2 & 1 \end{bmatrix}
$$