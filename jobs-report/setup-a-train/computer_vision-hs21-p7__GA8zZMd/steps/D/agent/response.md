

The projection matrix $P$ for a camera is composed of its intrinsic parameters $K$ and its extrinsic parameters (rotation $R$ and translation $t$). The formula for the projection matrix is:
$$ P = K [R | t] $$

Given the intrinsic matrix $K$ from Question B:
$$ K = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} $$

### Projection Matrix for Image 1 ($P_1$)

The extrinsic parameters for the first camera are given as $C_1 = [I | 0]$, where $I$ is the identity matrix and $0$ is a zero vector. Therefore:
$$ P_1 = K C_1 = K [I | 0] = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} $$

### Projection Matrix for Image 2 ($P_2$)

The extrinsic parameters for the second camera are given as $C_2 = [R | t] = \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix}$. We compute $P_2$ by multiplying $K$ and $C_2$:

$$ P_2 = K C_2 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix} $$

Calculating the product row by column:
- **Row 1:** $200(0) + 0(0) + 400(-1) = -400$, $200(0) + 0(1) + 400(0) = 0$, $200(1) + 0(0) + 400(0) = 200$, $200(-2) + 0(1) + 400(2) = 400$
- **Row 2:** $0(0) + 200(0) + 300(-1) = -300$, $0(0) + 200(1) + 300(0) = 200$, $0(1) + 200(0) + 300(0) = 0$, $0(-2) + 200(1) + 300(2) = 800$
- **Row 3:** $0(0) + 0(0) + 1(-1) = -1$, $0(0) + 0(1) + 1(0) = 0$, $0(1) + 0(0) + 1(0) = 0$, $0(-2) + 0(1) + 1(2) = 2$

This results in:
$$ P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix} $$

### Final Answer

$$ P_1 = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \quad P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix} $$