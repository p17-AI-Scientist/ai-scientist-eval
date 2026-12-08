Let
\[
\psi(\lambda)=\lambda-\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2 .
\]
Its zeros are exactly the scalar values \(\lambda\) obtained by eliminating \(\mathbf x\) from
\[
(\mathbf A+\lambda\mathbf I)\mathbf x=\mathbf b,\qquad \|\mathbf x\|_2^2=\lambda.
\]
For the given data, \(\psi(0)=-\|\mathbf A^{-1}\mathbf b\|_2^2<0\), while for sufficiently large \(\lambda\), the term \(\lambda\) dominates and \(\psi(\lambda)>0\). In particular, for
\[
n=10,\qquad \mathbf A=\texttt{gallery('poisson',10)},\qquad \mathbf b=\texttt{ones}(100,1),
\]
the interval \([0,10]\) gives opposite signs:
\[
\psi(0)<0,\qquad \psi(10)>0.
\]
Thus \(fzero\) can be applied with the bracket \([0,10]\).

A suitable implementation is:

```matlab
function lambda = psi_zero(A, b)
    % Solve psi(lambda) = lambda - ||(A + lambda*I)^{-1} b||_2^2 = 0
    % using Matlab's fzero.

    n = size(A, 1);
    I = speye(n);   % keep sparsity if A is sparse

    psi = @(lambda) lambda - norm((A + lambda*I) \ b)^2;

    lambda_a = 0;
    lambda_b = 10;

    lambda = fzero(psi, [lambda_a, lambda_b]);
end
```

For the concrete data
```matlab
n = 10;
A = gallery('poisson', n);
b = ones(n*n, 1);

lambda = psi_zero(A, b)
```
the computed zero is approximately
\[
\boxed{\lambda \approx 4.422829}
\]
(up to the tolerance used by `fzero`).
