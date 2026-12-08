

### Forward Pass Formula
Assuming column vectors for the input and output, the linear transformation is defined as:
$$ o = W i + b $$
where $+$ denotes element-wise addition (broadcasted if operating on batches).

### Size of the Weights Matrix
For the matrix-vector product $W i$ to be mathematically well-defined, the number of columns in $W$ must match the dimension of the input vector $i$ ($10$). To produce an output vector $o$ with $5$ components, $W$ must have $5$ rows. Therefore, the size of the weights matrix is **$5 \times 10$** (i.e., $W \in \mathbb{R}^{5 \times 10}$).

### Dimension of the Bias Vector
The bias vector is added element-wise to the weighted input. To maintain dimensional compatibility with the output $o \in \mathbb{R}^5$, the bias vector must share the same dimensionality. Thus, the dimension of the bias vector is **$5$** (i.e., $b \in \mathbb{R}^{5}$).

### Total Number of Trainable Parameters
The total number of trainable parameters is the sum of all learnable scalars in $W$ and $b$:
- Parameters in $W$: $5 \times 10 = 50$
- Parameters in $b$: $5$
$$ \text{Total trainable parameters} = 50 + 5 = \mathbf{55} $$

*(Note: If row-vector conventions are used instead, the formula becomes $o = i W + b$ with $W \in \mathbb{R}^{10 \times 5}$. The element-wise count remains identical, yielding 55 parameters.)*