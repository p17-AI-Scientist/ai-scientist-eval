## Complexity of `mateqsolve`

```matlab
RA = chol(A);
RS = chol(S);
X  = RA \ RS;
```

Assume \(A,S\in\mathbb{R}^{n,n}\) are dense symmetric positive definite matrices.

### Cholesky decompositions

Each Cholesky decomposition of a dense \(n\times n\) matrix costs

\[
\frac{n^3}{3}+O(n^2)
\]

floating-point operations. Since `mateqsolve` performs two Cholesky decompositions, these cost

\[
\frac{2n^3}{3}+O(n^2).
\]

### Triangular solve

After `chol`, the matrix \(RA\) is upper triangular, and `RA \ RS` solves

\[
RA\,X = RS
\]

for the \(n\times n\) matrix \(X\). This is a back substitution with \(n\) right-hand sides.

For one right-hand side, back substitution costs about

\[
\frac{n^2}{2}
\]

operations. For all \(n\) right-hand sides, the cost is about

\[
n\cdot \frac{n^2}{2}=\frac{n^3}{2}.
\]

More precisely, it is

\[
\frac{n^3}{2}+O(n^2).
\]

### Total cost

Adding the two Cholesky decompositions and the triangular solve gives

\[
\frac{2n^3}{3}+\frac{n^3}{2}+O(n^2)
=
\frac{7n^3}{6}+O(n^2).
\]

Therefore the asymptotic time complexity is

\[
\boxed{\Theta(n^3)}
\]

or simply

\[
\boxed{O(n^3)}.
\]

The dominant work is cubic; the lower-order quadratic terms are asymptotically negligible.

### Memory complexity

The matrices \(A\), \(S\), \(RA\), \(RS\), and \(X\) each require \(O(n^2)\) storage. Hence the memory complexity is

\[
\boxed{\Theta(n^2)}.
\]

So the implementation is cubic-time and quadratic-space in the matrix dimension \(n\).
