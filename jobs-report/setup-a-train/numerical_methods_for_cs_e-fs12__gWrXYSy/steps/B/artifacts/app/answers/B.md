After eliminating \(\mathbf x\) from
\[
(\mathbf A+\lambda \mathbf I)\mathbf x=\mathbf b,
\]
we obtain, provided \(\mathbf A+\lambda \mathbf I\) is invertible,
\[
\mathbf x(\lambda)=(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b.
\]
Substituting this into the second equation \(\|\mathbf x\|_2^2-\lambda=0\) gives the scalar equation
\[
\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda=0.
\]
Hence a suitable function \(\psi:\mathbb R\to\mathbb R\) is
\[
\boxed{\psi(\lambda)
=
\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda
=
\mathbf b^T(\mathbf A+\lambda \mathbf I)^{-2}\mathbf b-\lambda.}
\]
Its zeros are exactly the values of \(\lambda\) for which the eliminated vector
\[
\mathbf x=(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b
\]
satisfies the original nonlinear system. For the given s.p.d. matrix \(\mathbf A\), if \(\lambda\ge 0\), then \(\mathbf A+\lambda \mathbf I\) is s.p.d. and therefore invertible, so the elimination is valid for all nonnegative \(\lambda\).

A corresponding Matlab implementation is:

```matlab
function y = psi(A, b, x)
    % x denotes the scalar lambda at which psi is evaluated
    n = size(A, 1);
    u = (A + x * speye(n)) \ b;
    y = norm(u)^2 - x;
end
```

Equivalently, using the quadratic form,
\[
\psi(\lambda)=\mathbf b^T(\mathbf A+\lambda \mathbf I)^{-2}\mathbf b-\lambda.
\]
The implementation computes
\[
\mathbf u=(\mathbf A+x\mathbf I)^{-1}\mathbf b,
\qquad
\psi(x)=\|\mathbf u\|_2^2-x.
\]
Thus the function `psi(A,b,x)` returns the value of \(\psi\) at the scalar point \(x\), where \(x\) plays the role of \(\lambda\).
