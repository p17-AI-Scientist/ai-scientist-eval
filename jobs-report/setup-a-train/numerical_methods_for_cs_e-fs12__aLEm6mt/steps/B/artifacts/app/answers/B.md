For a fixed scalar \(\lambda\), the first equation of (2) is
\[
(\mathbf A+\lambda \mathbf I)\mathbf x=\mathbf b.
\]
Whenever \(\mathbf A+\lambda \mathbf I\) is invertible, this gives
\[
\mathbf x(\lambda)=(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b.
\]
Substituting this expression into the second equation of (2) yields the scalar equation
\[
\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda=0.
\]
Hence we may define
\[
\boxed{\psi(\lambda)=\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda.}
\]
Equivalently, since \(\mathbf A+\lambda \mathbf I\) is symmetric, this can be written as
\[
\psi(\lambda)=\mathbf b^T(\mathbf A+\lambda \mathbf I)^{-2}\mathbf b-\lambda.
\]
A zero \(\lambda^\ast\) of \(\psi\) gives
\[
\mathbf x^\ast=(\mathbf A+\lambda^\ast \mathbf I)^{-1}\mathbf b,
\]
and then
\[
\|\mathbf x^\ast\|_2^2=\psi(\lambda^\ast)+\lambda^\ast=\lambda^\ast,
\]
so \((\mathbf x^\ast,\lambda^\ast)\) solves (2). Conversely, any solution of (2) with \(\mathbf A+\lambda \mathbf I\) invertible satisfies \(\psi(\lambda)=0\).

In the Matlab function below, the scalar argument \(x\) represents \(\lambda\).

```matlab
function y = psi(A, b, x)
% PSI evaluates psi(x) = ||(A + x*I)^{-1} b||_2^2 - x.
% The scalar x corresponds to lambda in the nonlinear system.

    n = size(A, 1);
    u = (A + x * speye(n)) \ b;
    y = (u' * u) - x;
end
```

For dense matrices, `eye(n)` may be used instead of `speye(n)`; the sparse identity is preferable in the large sparse setting of the problem.
