# Question E

Average pooling with kernel size \(2 \times 2\), stride \(2\), and no padding computes, for each non-overlapping \(2 \times 2\) block,

\[
\text{output} = \frac{1}{4}\sum_{u=0}^{1}\sum_{v=0}^{1} I[2p+u,\,2q+v].
\]

This is exactly a convolution (more precisely, cross-correlation as used in deep learning) with a \(2 \times 2\) kernel whose entries are all \(1/4\):

\[
K =
\begin{bmatrix}
\frac14 & \frac14\\[2pt]
\frac14 & \frac14
\end{bmatrix},
\]

with stride \(2\), zero padding, and bias

\[
b = 0.
\]

Indeed, for each output location \((p,q)\),

\[
\sum_{u=0}^{1}\sum_{v=0}^{1} K[u,v]\, I[2p+u,\,2q+v] + b
=
\frac14\bigl(I[2p,2q]+I[2p,2q+1]+I[2p+1,2q]+I[2p+1,2q+1]\bigr),
\]

which is the average of the corresponding \(2 \times 2\) block.

Therefore, the equivalent convolutional layer has:

- kernel size: \(2 \times 2\),
- kernel weights: all equal to \(\frac14\),
- stride: \(2\),
- padding: \(0\),
- bias: \(0\).

For an input with \(C\) channels, this is a depthwise convolution: each output channel \(c\) uses only input channel \(c\), with the same \(2 \times 2\) kernel of values \(1/4\), and all other channel connections have weight \(0\). Equivalently, the weights can be written as

\[
W[c,c',u,v] =
\begin{cases}
\frac14, & c'=c,\\
0, & c'\neq c,
\end{cases}
\]

for \(u,v \in \{0,1\}\), with bias \(b_c=0\) for every channel \(c\).
