

### Equivalent Convolutional Layer Parameters

**1. Mathematical Derivation**
An average pooling layer with a $2 \times 2$ kernel computes the arithmetic mean of the $K=4$ elements within each pooling window:
$$ y = \frac{1}{4} \sum_{i=1}^{4} x_i $$
A convolutional layer performs a weighted sum followed by a bias addition:
$$ y = \sum_{i=1}^{4} w_i x_i + b $$
To make the convolution mathematically equivalent to the average pooling operation, the parameters must satisfy:
1. The bias must be zero to avoid shifting the mean: $b = 0$.
2. Each input element must contribute equally to the average, meaning each weight must be the reciprocal of the kernel area: $w_i = \frac{1}{4} = 0.25$ for all $i$.

**2. Parameter Specifications**
The equivalent convolutional layer must be configured with the following parameters:
*   **Kernel Weights ($W$):** A $2 \times 2$ matrix where every element is **$0.25$**. If the input has $C$ channels, the layer uses $C$ independent filters (one per input channel) to preserve the channel dimension. Each filter is a $2 \times 2$ matrix of $0.25$s.
*   **Bias ($b$):** A vector of **zeros** with size equal to the number of output channels (typically $C$).
*   **Stride:** $2$
*   **Padding:** $0$

With these settings, the convolution operation computes $\frac{1}{4}\sum x_i$, which is identically the average pooling operation.