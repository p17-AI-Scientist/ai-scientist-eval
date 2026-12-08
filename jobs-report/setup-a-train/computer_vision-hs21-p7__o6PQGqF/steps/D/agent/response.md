

The projection matrix $P$ maps 3D world points to 2D image pixel coordinates. It is defined as the product of the intrinsic parameter matrix $K$ and the extrinsic matrix, which transforms coordinates from world space to camera space. The problem provides $C_1$ and $C_2$ explicitly as these extrinsic matrices:
$$ C_1 = [I \mid \mathbf{0}], \quad C_2 = [R \mid \mathbf{t}] $$
Therefore, the projection matrices are given by $P_1 = K C_1$ and $P_2 = K C_2$.

### Projection Matrix for Image 1 ($P_1$)
$$ P_1 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} $$

### Projection Matrix for Image 2 ($P_2$)
$$ P_2 = \begin{bmatrix} 200 & 0 & 400 \\ 0 & 200 & 300 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0 & 0 & 1 & -2 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & 0 & 2 \end{bmatrix} $$
Performing the matrix multiplication element-wise:
- **Row 1:** 
  $200(0) + 0(0) + 400(-1) = -400$
  $200(0) + 0(1) + 400(0) = 0$
  $200(1) + 0(0) + 400(0) = 200$
  $200(-2) + 0(1) + 400(2) = 400$
- **Row 2:** 
  $0(0) + 200(0) + 300(-1) = -300$
  $0(0) + 200(1) + 300(0) = 200$
  $0(1) + 200(0) + 300(0) = 0$
  $0(-2) + 200(1) + 300(2) = 800$
- **Row 3:** 
  $0(0) + 0(0) + 1(-1) = -1$
  $0(0) + 0(1) + 1(0) = 0$
  $0(1) + 0(0) + 1(0) = 0$
  $0(-2) + 0(1) + 1(2) = 2$

$$ P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix} $$

**Final Answer:**
$$ P_1 = \begin{bmatrix} 200 & 0 & 400 & 0 \\ 0 & 200 & 300 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \quad P_2 = \begin{bmatrix} -400 & 0 & 200 & 400 \\ -300 & 200 & 0 & 800 \\ -1 & 0 & 0 & 2 \end{bmatrix} $$