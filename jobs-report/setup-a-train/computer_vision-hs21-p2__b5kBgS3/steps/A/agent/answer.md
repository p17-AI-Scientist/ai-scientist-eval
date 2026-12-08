Let the input be \(i \in \mathbb{R}^{10}\) and the output be \(o \in \mathbb{R}^{5}\). A linear layer is defined by

\[
o = W i + b,
\]

where \(W\) is the weight matrix and \(b\) is the bias vector.

For the matrix-vector product \(W i\) to produce a 5-dimensional output from a 10-dimensional input, we need

\[
W \in \mathbb{R}^{5 \times 10}.
\]

Thus, \(W\) has size \(5 \times 10\), i.e. 5 rows and 10 columns.

Since the bias is added elementwise to the 5-dimensional output, we need

\[
b \in \mathbb{R}^{5}.
\]

So the bias vector has dimension \(5\).

The total number of trainable parameters is the number of entries in \(W\) plus the number of entries in \(b\):

\[
5 \cdot 10 + 5 = 50 + 5 = 55.
\]

Therefore:

\[
o = W i + b,
\]

\[
W \in \mathbb{R}^{5 \times 10}, \qquad b \in \mathbb{R}^{5},
\]

and the total number of trainable parameters is

\[
\boxed{55}.
\]
