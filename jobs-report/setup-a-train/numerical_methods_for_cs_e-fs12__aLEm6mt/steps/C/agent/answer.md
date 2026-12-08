For a given \(\lambda\), we have
\[
\psi(\lambda)=\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda.
\]
Thus, to plot \(\psi\) on \([-10,10]\), we sample \(\lambda\) on this interval, solve
\[
(\mathbf A+\lambda \mathbf I)\mathbf u=\mathbf b,
\]
and evaluate \(\mathbf u^T\mathbf u-\lambda\). At points where \(\mathbf A+\lambda \mathbf I\) is singular, \(\psi\) is undefined; such sampled values are replaced by `NaN` so that the plot leaves a gap rather than drawing a misleading finite segment.

```matlab
function plot_psi(A, b)
% PLOT_PSI plots psi(lambda) = ||(A + lambda I)^{-1} b||_2^2 - lambda
% on the interval [-10, 10].

    n = size(A, 1);
    I = speye(n);

    lambda = linspace(-10, 10, 2000);
    vals = zeros(size(lambda));

    for k = 1:numel(lambda)
        u = (A + lambda(k) * I) \ b;
        vals(k) = (u' * u) - lambda(k);
    end

    % If a sample point is a pole, leave a gap in the plot.
    vals(~isfinite(vals)) = NaN;

    plot(lambda, vals, 'LineWidth', 1.2);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)=||(A+\lambda I)^{-1}b||_2^2-\lambda');
    xlim([-10, 10]);
end
```

For the concrete data with \(n=10\), the function is called as follows:

```matlab
n = 10;
A = gallery('poisson', n);
b = ones(n*n, 1);
plot_psi(A, b);
```
