A linear layer computes an affine transformation of the input:
\[
o = W i + b,
\]
where \(i \in \mathbb{R}^{10}\) and \(o \in \mathbb{R}^{5}\). Equivalently, for each output component \(j=1,\dots,5\),
\[
o_j = \sum_{k=1}^{10} W_{j,k} i_k + b_j.
\]

For the matrix product \(W i\) to produce a vector in \(\mathbb{R}^5\), the weight matrix must have shape
\[
W \in \mathbb{R}^{5 \times 10}.
\]
Thus \(W\) has \(5 \cdot 10 = 50\) entries.

The bias is added componentwise to the 5-dimensional output, so
\[
b \in \mathbb{R}^{5},
\]
i.e. it has dimension \(5\).

The total number of trainable parameters is therefore
\[
\underbrace{5 \cdot 10}_{W} + \underbrace{5}_{b} = 50 + 5 = 55.
\]

**Answer:**
\[
o = W i + b, \qquad W \in \mathbb{R}^{5 \times 10}, \quad b \in \mathbb{R}^{5}.
\]
The weight matrix has size \(5 \times 10\), the bias vector has dimension \(5\), and the total number of trainable parameters is
\[
50 + 5 = 55.
\]
