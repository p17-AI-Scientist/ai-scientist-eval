# Answer E

Average pooling with kernel size \(2\times 2\), stride \(2\), and no padding computes, for each non-overlapping \(2\times2\) block of the input,

\[
O_{i,j}=\frac14\left(I_{2i,\,2j}+I_{2i,\,2j+1}+I_{2i+1,\,2j}+I_{2i+1,\,2j+1}\right).
\]

This is exactly a convolution/cross-correlation with the \(2\times2\) kernel

\[
K=
\begin{bmatrix}
\frac14 & \frac14\\[2pt]
\frac14 & \frac14
\end{bmatrix}
=
\frac14
\begin{bmatrix}
1 & 1\\
1 & 1
\end{bmatrix},
\]

using stride \(2\), zero padding, and bias

\[
b=0.
\]

Indeed, the convolutional layer computes

\[
O_{i,j}=b+\sum_{u=0}^{1}\sum_{v=0}^{1}K_{u,v}\,I_{2i+u,\,2j+v}
=\frac14\sum_{u=0}^{1}\sum_{v=0}^{1}I_{2i+u,\,2j+v},
\]

which is precisely the average of the corresponding \(2\times2\) block.

Therefore, the equivalent convolution layer has:

- **Kernel size:** \(2\times 2\)
- **Stride:** \(2\)
- **Padding:** \(0\)
- **Weights:** all four kernel entries equal to \(\frac14\)
- **Bias:** \(0\)

If the input has \(C\) channels and average pooling is applied independently per channel, the equivalent convolution uses \(C\) filters and is usually implemented as a depthwise convolution with \(C\) groups. For output channel \(c\), the filter has weight \(\frac14\) at all four spatial positions of input channel \(c\), and weight \(0\) on all other input channels, with bias \(0\).
