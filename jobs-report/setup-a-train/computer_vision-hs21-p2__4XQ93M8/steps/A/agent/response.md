

**Formula:**
Assuming the input $i \in \mathbb{R}^{10}$ and output $o \in \mathbb{R}^{5}$ are represented as column vectors ($10 \times 1$ and $5 \times 1$, respectively), the affine transformation is defined as:
$$ o = W i + b $$
where $W$ is the weight matrix and $b$ is the bias vector.

**Size of the weights matrix:**
For the matrix-vector multiplication $W i$ to be mathematically valid and yield a result of dimension $5$, the number of columns in $W$ must equal the dimension of $i$ ($10$), and the number of rows in $W$ must equal the dimension of $o$ ($5$). Therefore, the weights matrix has size **$5 \times 10$** ($W \in \mathbb{R}^{5 \times 10}$).

**Dimension of the bias vector:**
The bias vector $b$ is added element-wise to the transformed input. To match the output shape, $b$ must have the same number of elements as $o$. Thus, the bias vector has dimension **$5$** ($b \in \mathbb{R}^{5 \times 1}$).

**Total number of trainable parameters:**
The total number of trainable parameters is the sum of all learnable scalars in $W$ and $b$:
- Number of weight parameters: $5 \times 10 = 50$
- Number of bias parameters: $5$
- **Total trainable parameters:** $50 + 5 = \mathbf{55}$