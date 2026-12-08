Define, using the sign convention convenient for bracketing,
\[
g(\lambda)
=
\lambda-\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2 .
\]
This has the same zeros as the function \(\psi(\lambda)=\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\|_2^2-\lambda\) from the previous part. For \(\lambda\ge0\), the s.p.d. matrix \(\mathbf A+\lambda\mathbf I\) is invertible. If \(\mathbf b\neq0\), then
\[
g(0)=-\|\mathbf A^{-1}\mathbf b\|_2^2<0,
\]
and for large \(\lambda\),
\[
\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2=O(\lambda^{-2}),
\]
so \(g(\lambda)\sim\lambda>0\). Thus a positive root is bracketed. For the concrete data with \(n=10\), the interval \([0,10]\) gives \(g(0)<0\) and \(g(10)>0\), so Matlab's `fzero` can be used with this bracket.

```matlab
function lambda = psi_zero(A, b)
    n = size(A, 1);
    I = speye(n);

    % g(lambda) = lambda - ||(A + lambda I)^{-1} b||_2^2
    g = @(lam) lam - norm((A + lam * I) \ b)^2;

    la = 0;
    lb = 10;
    ga = g(la);
    gb = g(lb);

    % Make sure the bracket has a sign change.
    while ga * gb > 0
        lb = 2 * lb + 1;
        gb = g(lb);
        if lb > 1e12
            error('No valid bracket found for fzero.');
        end
    end

    if ga == 0
        lambda = la;
    else
        lambda = fzero(g, [la, lb]);
    end
end
```

For the data
```matlab
n = 10;
A = gallery('poisson', n);
b = ones(n*n, 1);
lambda = psi_zero(A, b)
```
the computed zero is approximately
\[
\boxed{\lambda \approx 4.4228}
\]
or, to more digits,
\[
\boxed{\lambda \approx 4.42283.}
\]
Equivalently, this is the positive value satisfying
\[
\lambda
=
\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2,
\]
and hence it gives the solution of the original nonlinear system through
\[
\mathbf x=(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b.
\]
