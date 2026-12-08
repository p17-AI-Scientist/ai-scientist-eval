

### Convolutional Layer Calculation

**1. Determination of Output Dimensions**
We calculate the spatial dimensions of the output feature map using the standard formula:
$$ O = \left\lfloor \frac{W - K + 2P}{S} \right\rfloor + 1 $$
Where:
*   $W = 3$ (Input width)
*   $K = 3$ (Kernel width)
*   $P = 0$ (Padding)
*   $S = 1$ (Stride)

Substituting the values:
$$ O = \left\lfloor \frac{3 - 3 + 0}{1} \right\rfloor + 1 = 0 + 1 = 1 $$

Since the height calculation is identical, the output is a **$1 \times 1$ matrix**.

**2. Calculation of the Output Value**
Because the input and kernel are both $3 \times 3$, the kernel fits exactly once over the input image. The convolution operation at this single position is the sum of the element-wise multiplication of the input matrix $I$ and the kernel matrix $k$.

**Input Matrix ($I$):**
$$ I = \begin{bmatrix} 1 & 5 & 3 \\ 9 & 0 & 1 \\ 5 & 1 & 7 \end{bmatrix} $$

**Kernel Matrix ($k$):**
$$ k = \begin{bmatrix} 1 & 0 & 1 \\ 0 & -1 & 0 \\ 1 & 0 & 1 \end{bmatrix} $$

**Element-wise Multiplication and Summation:**
$$ \text{Output} = \sum_{i=1}^{3} \sum_{j=1}^{3} I_{i,j} \cdot k_{i,j} $$

$$ \text{Output} = (1 \cdot 1) + (5 \cdot 0) + (3 \cdot 1) + $$
$$ (9 \cdot 0) + (0 \cdot -1) + (1 \cdot 0) + $$
$$ (5 \cdot 1) + (1 \cdot 0) + (7 \cdot 1) $$

$$ \text{Output} = 1 + 0 + 3 + 0 + 0 + 0 + 5 + 0 + 7 $$

$$ \text{Output} = 16 $$

**3. Final Result**
The output of the convolutional layer is:
$$ \begin{bmatrix} 16 \end{bmatrix} $$