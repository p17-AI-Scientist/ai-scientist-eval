

# Answer to Question D

## Projection Matrix Definition
The projection matrix $P$ for a camera combines its intrinsic calibration parameters $K$ and extrinsic pose parameters $[R \mid t]$ (which map world coordinates to camera coordinates). The standard formula is:
$$
P = K [R \mid t]
$$
where $K$ is a $3 \times 3$ matrix, $R$ is $3 \times 3$, and $t$ is $3 \times 1$. The resulting projection matrix $P$ is $3 \times 4$.

## Camera 1 Projection Matrix $P_1$
From the problem statement, Camera 1's pose is given as $C_1 = [I \mid 0]$. Therefore, $R_1 = I_{3 \times 3}$ and $t_1 = \mathbf{0}_{3 \times 1}$. Using the intrinsic matrix $K$ derived in Question B:
$$
K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix}
$$
Multiplying $K$ by $[R_1 \mid t_1]$ yields:
$$
P_1 = K [I \mid 0] = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}
$$

## Camera 2 Projection Matrix $P_2$
Camera 2's pose is given as $C_2 = [R_2 \mid t_2]$ with:
$$
R_2 = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ -1 & 0 & 0 \end{bmatrix}, \quad t_2 = \begin{bmatrix} -2 \\ 1 \\ 2 \end{bmatrix}
$$
We compute $P_2 = K [R_2 \mid t_2]$ by performing the matrix multiplication:
$$
P_2 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}
$$
Calculating each row explicitly:
- **Row 1:** 
  $\begin{aligned}[t]
  [0, 0] &= 200(0) + 0(0) + 400(-1) = -400 \\
  [0, 1] &= 200(0) + 0(1) + 400(0) = 0 \\
  [0, 2] &= 200(1) + 0(0) + 400(0) = 200 \\
  [0, 3] &= 200(-2) + 0(1) + 400(2) = -400 + 800 = 400
  \end{aligned}$
- **Row 2:** 
  $\begin{aligned}[t]
  [1, 0] &= 0(0) + 200(0) + 300(-1) = -300 \\
  [1, 1] &= 0(0) + 200(1) + 300(0) = 200 \\
  [1, 2] &= 0(1) + 200(0) + 300(0) = 0 \\
  [1, 3] &= 0(-2) + 200(1) + 300(2) = 200 + 600 = 800
  \end{aligned}$
- **Row 3:** 
  $\begin{aligned}[t]
  [2, 0] &= 0(0) + 0(0) + 1(-1) = -1 \\
  [2, 1] &= 0(0) + 0(1) + 1(0) = 0 \\
  [2, 2] &= 0(1) + 0(0) + 1(0) = 0 \\
  [2, 3] &= 0(-2) + 0(1) + 1(2) = 2
  \end{aligned}$

Combining these results gives:
$$
P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix}
$$

**Final Answer:**
$$
P_1 = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \quad P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix}
$$