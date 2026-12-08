# Answer A

Let the input be a column vector

\[
i \in \mathbb{R}^{10},
\]

and the output be a column vector

\[
o \in \mathbb{R}^{5}.
\]

A linear layer computes an affine transformation of the input:

\[
o = W i + b,
\]

where \(W\) is the weight matrix and \(b\) is the bias vector.

Since \(W i\) must be a vector in \(\mathbb{R}^{5}\) and \(i \in \mathbb{R}^{10}\), the matrix \(W\) must have shape

\[
W \in \mathbb{R}^{5 \times 10}.
\]

Thus the weight matrix has size \(5 \times 10\), i.e. \(5\) rows and \(10\) columns.

The bias vector is added to the 5-dimensional output, so

\[
b \in \mathbb{R}^{5}.
\]

Therefore its dimension is \(5\).

The total number of trainable parameters is the number of entries of \(W\) plus the number of entries of \(b\):

\[
5 \cdot 10 + 5 = 50 + 5 = 55.
\]

So the layer has **55 trainable parameters**.

If using row-vector notation, the equivalent formula is

\[
o^\top = i^\top W^\top + b^\top,
\]

with the same parameter count.
