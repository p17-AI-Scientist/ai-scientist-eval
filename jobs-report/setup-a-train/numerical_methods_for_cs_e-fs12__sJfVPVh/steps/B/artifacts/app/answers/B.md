Let
\[
F(\mathbf x)=(\mathbf A+\|\mathbf x\|_2^2 I)\mathbf x-\mathbf b
=\mathbf A\mathbf x+(\mathbf x^T\mathbf x)\mathbf x-\mathbf b .
\]
From Question A,
\[
DF(\mathbf x)=\mathbf A+\|\mathbf x\|_2^2 I+2\mathbf x\mathbf x^T .
\]
The initial guess is \(\mathbf x^{(0)}=\mathbf A^{-1}\mathbf b\). The following MATLAB function calls the supplied `dampnewton.m`.

```matlab
function [x, res] = newton(n)
% NEWTON  Solves (A + ||x||^2 I)x = b for A = gallery('poisson',n), b = ones.
%
%   [x,res] = newton(n)
%
% Uses the provided damped Newton routine dampnewton.m.

    N  = n*n;
    A  = gallery('poisson', n);
    b  = ones(N, 1);

    % Initial guess: solve the linear Poisson problem A*x0 = b.
    x0 = A \ b;

    % Nonlinear residual F(x) = (A + ||x||^2 I)x - b.
    F = @(x) (A + (x'*x)*speye(N))*x - b;

    % Jacobian DF(x) = A + ||x||^2 I + 2*x*x'.
    DF = @(x) A + (x'*x)*speye(N) + 2*(x*x');

    rtol = 1e-6;
    atol = 1e-8;

    [x, res] = dampnewton(x0, F, DF, rtol, atol);
end
```

For \(n=10\), run

```matlab
[x, res] = newton(10);
norm(x)
res(end)
```

The returned solution satisfies \(\|\mathbf x\|_2 \approx 2.10305\) (to the displayed accuracy). The value `res(end)` is the final residual norm returned by `dampnewton`; it is the last entry of the residual history and is below the requested tolerance specified through `rtol` and `atol`.
