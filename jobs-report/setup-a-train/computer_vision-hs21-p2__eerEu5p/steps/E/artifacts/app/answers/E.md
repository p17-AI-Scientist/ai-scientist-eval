Average pooling with a \(2 \times 2\) kernel and stride \(2\) computes, for each non-overlapping \(2 \times 2\) patch, the average of its four values:
\[
\text{output} = \frac{1}{4}\left(x_{11}+x_{12}+x_{21}+x_{22}\right).
\]

A convolutional layer with stride \(2\), no padding, and a \(2 \times 2\) kernel \(K\) produces
\[
\text{output} = \sum_{r=1}^{2}\sum_{c=1}^{2} K_{r,c}\, x_{r,c} + b.
\]
To match average pooling, every kernel entry must be
\[
K_{r,c}=\frac{1}{4},
\]
so
\[
K=
\begin{bmatrix}
\frac14 & \frac14\\[2pt]
\frac14 & \frac14
\end{bmatrix},
\]
and the bias must be
\[
b=0.
\]

Thus the equivalent convolution layer has:

- kernel size \(2 \times 2\),
- stride \(2\),
- no padding,
- weights
  \[
  \boxed{
  \begin{bmatrix}
  \frac14 & \frac14\\[2pt]
  \frac14 & \frac14
  \end{bmatrix}
  }
  \]
  for each input channel,
- bias
  \[
  \boxed{0}.
  \]

If the input has \(C\) channels, this is a depthwise convolution: each channel is convolved independently with the above \(2 \times 2\) kernel of value \(1/4\), and channels are not mixed. Equivalently, in a standard convolution formulation, the weight tensor has shape \(C \times C \times 2 \times 2\) with only the diagonal channel entries nonzero, each equal to \(1/4\).

\[
\boxed{\text{Weights: all four entries }=1/4,\quad \text{bias}=0,\quad \text{stride}=2,\quad \text{padding}=0.}
\]
