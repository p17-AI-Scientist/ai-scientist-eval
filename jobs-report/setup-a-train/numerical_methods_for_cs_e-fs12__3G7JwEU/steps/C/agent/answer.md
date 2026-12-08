Let
\[
\psi(\lambda)=\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda .
\]
For each sampled value of \(\lambda\), we compute
\[
\mathbf v=(\mathbf A+\lambda\mathbf I)^{-1}\mathbf b
\]
by solving the linear system \((\mathbf A+\lambda\mathbf I)\mathbf v=\mathbf b\), and then evaluate
\[
\psi(\lambda)=\mathbf v^T\mathbf v-\lambda.
\]
The interval \([-10,10]\) is sampled with a fine grid. Since \(\mathbf A\) is s.p.d. for `gallery('poisson',n)`, the shifted matrix \(\mathbf A+\lambda\mathbf I\) may become singular for some negative \(\lambda\) equal to \(-m\), where \(m\) is an eigenvalue of \(\mathbf A\). The plot therefore shows vertical asymptotes near those negative eigenvalues.

```matlab
function plot_psi(A, b)
    % Plot psi(lambda) = ||(A + lambda*I)^{-1} b||_2^2 - lambda
    % on the interval [-10, 10].

    lambda = linspace(-10, 10, 4001);
    y = zeros(size(lambda));

    n = size(A, 1);
    I = speye(n);          % preserves sparsity for sparse A

    for k = 1:length(lambda)
        v = (A + lambda(k)*I) \ b;
        y(k) = (v' * v) - lambda(k);
    end

    plot(lambda, y, 'LineWidth', 1.2);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda) on [-10,10]');
end
```

For the concrete data in the problem, use

```matlab
n = 10;
A = gallery('poisson', n);
b = ones(n*n, 1);
plot_psi(A, b);
```

This produces the requested plot of \(\psi\) on \([-10,10]\).
