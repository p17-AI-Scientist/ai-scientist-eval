

### Equivalence to Convolutional Layer

To express an average pooling layer as an equivalent convolutional layer, we must define the weight matrix (kernel) and bias vector such that the convolution operation computes the arithmetic mean of the values within the receptive field.

**1. Mathematical Formulation**
The average pooling operation with a $2 \times 2$ kernel computes the mean of the four values $x_{0,0}, x_{0,1}, x_{1,0}, x_{1,1}$ in the input window:
$$
\text{Average} = \frac{1}{2 \times 2} \sum_{i=0}^{1} \sum_{j=0}^{1} x_{i,j} = \frac{1}{4} (x_{0,0} + x_{0,1} + x_{1,0} + x_{1,1})
$$
$$
\text{Average} = 0.25 x_{0,0} + 0.25 x_{0,1} + 0.25 x_{1,0} + 0.25 x_{1,1}
$$

The forward pass of a convolutional layer (specifically cross-correlation, as used in most deep learning frameworks) computes:
$$
\text{Output} = \sum_{i=0}^{1} \sum_{j=0}^{1} W_{i,j} \cdot x_{i,j} + b
$$

**2. Deriving the Parameters**
By comparing the coefficients of the input variables $x_{i,j}$ in both equations, we can determine the required parameters:

*   **Weights ($W$):** To match the coefficient $0.25$ in the average formula, every element in the $2 \times 2$ weight kernel must be equal to $0.25$.
    $$ W_{i,j} = 0.25 \quad \forall i,j \in \{0, 1\} $$
    In matrix form:
    $$
    W = \begin{bmatrix} 0.25 & 0.25 \\ 0.25 & 0.25 \end{bmatrix}
    $$
    *(Note: If the input image has multiple channels $C$, the equivalent convolutional layer must preserve the channel dimension. The weight tensor would be of shape $[C, C, 2, 2]$, with block-diagonal structure where $W_{c,c,:,:} = 0.25$ and all cross-channel weights are $0$.)*

*   **Bias ($b$):** The average pooling operation does not add a constant offset to the sum. Therefore, the bias term must be zero.
    $$
    b = 0
    $$

### Summary of Parameters
For the equivalent convolutional layer (with stride 2 and padding 0):
*   **Weights:** A kernel where every element is **0.25**.
*   **Bias:** **0**.