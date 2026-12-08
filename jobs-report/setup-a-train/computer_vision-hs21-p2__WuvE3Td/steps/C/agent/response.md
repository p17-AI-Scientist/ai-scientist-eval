

### Output Dimensions
Given an input image of size $4 \times 4$, a kernel size of $2 \times 2$, stride $S=2$, and padding $P=0$, the spatial output dimensions $(H_{out}, W_{out})$ are calculated as:
$$
H_{out} = \left\lfloor \frac{H - K_h + 2P}{S} + 1 \right\rfloor = \left\lfloor \frac{4 - 2 + 0}{2} + 1 \right\rfloor = 2
$$
$$
W_{out} = \left\lfloor \frac{W - K_w + 2P}{S} + 1 \right\rfloor = \left\lfloor \frac{4 - 2 + 0}{2} + 1 \right\rfloor = 2
$$
Thus, the output will be a $2 \times 2$ matrix.

### Window Extraction and Max Pooling
With stride 2 and no padding, the $2 \times 2$ kernel slides across the image, partitioning it into four non-overlapping regions. We compute the maximum value within each region:

1. **Top-Left Window** (rows $0$–$1$, cols $0$–$1$):
   $$
   \begin{bmatrix} 1 & 5 \\ 9 & 0 \end{bmatrix} \implies \max(1, 5, 9, 0) = 9
   $$

2. **Top-Right Window** (rows $0$–$1$, cols $2$–$3$):
   $$
   \begin{bmatrix} 3 & 2 \\ 1 & 4 \end{bmatrix} \implies \max(3, 2, 1, 4) = 4
   $$

3. **Bottom-Left Window** (rows $2$–$3$, cols $0$–$1$):
   $$
   \begin{bmatrix} 5 & 1 \\ 3 & 4 \end{bmatrix} \implies \max(5, 1, 3, 4) = 5
   $$

4. **Bottom-Right Window** (rows $2$–$3$, cols $2$–$3$):
   $$
   \begin{bmatrix} 7 & 3 \\ 3 & 2 \end{bmatrix} \implies \max(7, 3, 3, 2) = 7
   $$

### Final Output
Assembling the computed maximums into the output matrix yields:
$$
O = \begin{bmatrix} 9 & 4 \\ 5 & 7 \end{bmatrix}
$$