

**Output Dimension Calculation:**
The spatial dimensions of the output feature map for a convolutional layer are determined by the formula:
$$ O = \left\lfloor \frac{H - K + 2P}{S} \right\rfloor + 1 $$
where $H=3$ (input height/width), $K=3$ (kernel size), $P=0$ (padding), and $S=1$ (stride). Substituting these values:
$$ O = \left\lfloor \frac{3 - 3 + 0}{1} \right\rfloor + 1 = 1 $$
Therefore, the output feature map will have dimensions $1 \times 1$, resulting in a single scalar value.

**Convolution Computation:**
Because the input and kernel are both $3 \times 3$ and padding is zero, the receptive field covers the entire image exactly once. In deep learning, the "convolution" operation is typically implemented as cross-correlation (sliding the kernel without flipping it). Given that the provided kernel $k$ is symmetric under $180^\circ$ rotation, convolution and cross-correlation yield identical results. 

The output is computed as the sum of element-wise products between the image $I$ and the kernel $k$:
$$ \text{Output} = \sum_{i=0}^{2} \sum_{j=0}^{2} I_{i,j} \cdot k_{i,j} $$

Breaking down the element-wise multiplication row by row:
$$
\begin{aligned}
\text{Row 0:} & \quad (1 \cdot 1) + (5 \cdot 0) + (3 \cdot 1) = 1 + 0 + 3 = 4 \\
\text{Row 1:} & \quad (9 \cdot 0) + (0 \cdot -1) + (1 \cdot 0) = 0 + 0 + 0 = 0 \\
\text{Row 2:} & \quad (5 \cdot 1) + (1 \cdot 0) + (7 \cdot 1) = 5 + 0 + 7 = 12
\end{aligned}
$$

Summing all contributions:
$$ \text{Output} = 4 + 0 + 12 = 16 $$

**Final Result:**
The output of the convolutional layer is:
$$ \boxed{16} $$