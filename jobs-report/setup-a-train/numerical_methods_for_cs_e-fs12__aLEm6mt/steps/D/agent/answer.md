Let
\[
\psi(\lambda)=\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda,
\]
as in the previous subproblem. The roots of \(\psi\) are exactly the admissible values of \(\lambda\) for which the eliminated nonlinear equation has a solution.

For \(fzero\), we need an interval on which \(\psi\) changes sign. For the given data, one may use the bracket \([4,5]\). With the convention above,
\[
\psi(4)\approx 5.339-4=1.339>0,
\qquad
\psi(5)\approx 3.510-5=-1.490<0,
\]
so there is a root in \([4,5]\). If the opposite sign convention
\[
\widetilde\psi(\lambda)=\lambda-\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2
\]
is used, the signs are reversed; \(fzero\) works in either case once a sign change is present.

A Matlab implementation is:

```matlab
function lambda = psi_zero(A, b)
% PSI_ZERO computes a zero of
% psi(lambda) = ||(A + lambda I)^{-1} b||_2^2 - lambda
% using Matlab's fzero.

    lambda_a = 4;
    lambda_b = 5;

    f = @(x) psi(A, b, x);
    lambda = fzero(f, [lambda_a, lambda_b]);
end
```

For the concrete data

```matlab
n = 10;
A = gallery('poisson', n);
b = ones(n*n, 1);

lambda = psi_zero(A, b)
```

the computed value is approximately

```text
lambda =
    4.42283
```

Thus
\[
\boxed{\lambda \approx 4.42283.}
\]

Equivalently, using the inline definition without relying on a separate `psi` file,

```matlab
function lambda = psi_zero(A, b)
    f = @(x) norm((A + x*speye(size(A,1))) \ b)^2 - x;
    lambda = fzero(f, [4, 5]);
end
```

For the data above this also returns \(\lambda \approx 4.42283\).
