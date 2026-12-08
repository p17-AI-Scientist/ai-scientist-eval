Let \(\mathbf P\) be the \(n\times n\) reversal permutation matrix, i.e. the anti-identity matrix

\[
\mathbf P=
\begin{bmatrix}
0 & 0 & \cdots & 0 & 1\\
0 & 0 & \cdots & 1 & 0\\
\vdots & \vdots & \iddots & \vdots & \vdots\\
0 & 1 & \cdots & 0 & 0\\
1 & 0 & \cdots & 0 & 0
\end{bmatrix},
\]

so that

\[
P_{i,k}=
\begin{cases}
1, & k=n+1-i,\\
0, & \text{otherwise}.
\end{cases}
\]

This is indeed a permutation matrix: each row and each column contains exactly one entry equal to \(1\).

Multiplying \(\mathbf A\) from the left by \(\mathbf P\) reverses the order of the rows of \(\mathbf A\). Hence

\[
(\mathbf P\mathbf A)_{i,j}=A_{n+1-i,j}.
\]

Using the definition \(A_{i,j}=f\left(\frac{i+j}{n}\right)\), we get

\[
(\mathbf P\mathbf A)_{i,j}
=
f\left(\frac{(n+1-i)+j}{n}\right)
=
f\left(\frac{n+1-(i-j)}{n}\right).
\]

The right-hand side depends only on \(i-j\), not separately on \(i\) and \(j\). Therefore all entries on any fixed diagonal \(i-j=\text{constant}\) are equal, which is exactly the Toeplitz property.

Thus a suitable permutation matrix is

\[
\boxed{\mathbf P=J_n,\quad \text{where } (J_n)_{i,k}=1 \iff i+k=n+1.}
\]

Equivalently,

\[
\boxed{(\mathbf P\mathbf A)_{i,j}
=
f\left(\frac{n+1-(i-j)}{n}\right),}
\]

so \(\mathbf P\mathbf A\) is Toeplitz.
