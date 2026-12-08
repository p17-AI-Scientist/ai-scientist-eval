Let \(\mathbf P\) be the reversal (anti-identity) permutation matrix
\[
P_{ij}=
\begin{cases}
1, & i+j=n+1,\\
0, & \text{otherwise}.
\end{cases}
\]
Equivalently,
\[
\mathbf P=
\begin{bmatrix}
0 & \cdots & 0 & 1\\
0 & \cdots & 1 & 0\\
\vdots & \iddots & \vdots & \vdots\\
1 & \cdots & 0 & 0
\end{bmatrix}.
\]

Multiplying by \(\mathbf P\) on the left reverses the rows of \(\mathbf A\). Hence
\[
(\mathbf P\mathbf A)_{ij}
= A_{n+1-i,j}
= f\!\left(\frac{(n+1-i)+j}{n}\right)
= f\!\left(\frac{n+1-i+j}{n}\right).
\]
But
\[
n+1-i+j=n+1-(i-j),
\]
so
\[
(\mathbf P\mathbf A)_{ij}
= f\!\left(\frac{n+1-(i-j)}{n}\right),
\]
which depends only on \(i-j\). Therefore, for all \(i,j\),
\[
(\mathbf P\mathbf A)_{ij}=(\mathbf P\mathbf A)_{i+1,j+1},
\]
whenever these indices are defined. Thus \(\mathbf P\mathbf A\) is constant along each descending diagonal, i.e. it is a Toeplitz matrix.

Therefore a suitable permutation matrix is
\[
\boxed{\mathbf P=\big[\delta_{i,n+1-j}\big]_{i,j=1}^n,}
\]
i.e. the anti-identity matrix that reverses the row order.
