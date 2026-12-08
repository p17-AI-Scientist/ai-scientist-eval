

### Max Pooling Calculation

**1. Determination of Output Dimensions**
First, we calculate the spatial dimensions of the output feature map. The formula for the output dimension $O$ given input dimension $I$, kernel size $K$, stride $S$, and padding $P$ is:
$$ O = \left\lfloor \frac{I - K + 2P}{S} \right\rfloor + 1 $$

Given:
*   Input size $I = 4$
*   Kernel size $K = 2$
*   Stride $S = 2$
*   Padding $P = 0$

Substituting these values:
$$ O = \left\lfloor \frac{4 - 2 + 0}{2} \right\rfloor + 1 = \left\lfloor \frac{2}{2} \right\rfloor + 1 = 1 + 1 = 2 $$

Thus, the output will be a $2 \times 2$ matrix.

**2. Step-by-Step Calculation**
Max pooling works by sliding a $2 \times 2$ window across the input image with a stride of 2. At each position, the output is the maximum value contained within that window.

The input matrix is:
$$ I = \begin{bmatrix} 1 & 5 & 3 & 2 \\ 9 & 0 & 1 & 4 \\ 5 & 1 & 7 & 3 \\ 3 & 4 & 3 & 2 \end{bmatrix} $$

We compute the max for each of the four windows:

*   **Top-Left Window (Row 0-1, Col 0-1):**
    $$ \begin{bmatrix} 1 & 5 \\ 9 & 0 \end{bmatrix} $$
    The maximum value is $\max(1, 5, 9, 0) = \mathbf{9}$.

*   **Top-Right Window (Row 0-1, Col 2-3):**
    $$ \begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix} $$
    The maximum value is $\max(3, 2, 1, 4) = \mathbf{4}$.

*   **Bottom-Left Window (Row 2-3, Col 0-1):**
    $$ \begin{bmatrix} 5 & 1 \\ 3 & 4 \end{bmatrix} $$
    The maximum value is $\max(5, 1, 3, 4) = \mathbf{5}$.

*   **Bottom-Right Window (Row 2-3, Col 2-3):**
    $$ \begin{bmatrix} 7 & 3 \\ 3 & 2 \end{bmatrix} $$
    The maximum value is $\max(7, 3, 3, 2) = \mathbf{7}$.

**3. Final Output**
Combining these results, the output matrix is:
$$ \text{Output} = \begin{bmatrix} 9 & 4 \\ 5 & 7 \end{bmatrix} $$