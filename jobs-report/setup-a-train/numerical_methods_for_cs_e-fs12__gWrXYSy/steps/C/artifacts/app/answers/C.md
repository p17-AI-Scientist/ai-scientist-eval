For a fixed scalar \(\lambda\), the eliminated vector is
\[
\mathbf x(\lambda)=(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b,
\]
provided \(\mathbf A+\lambda \mathbf I\) is invertible. Therefore
\[
\psi(\lambda)
=
\left\|(\mathbf A+\lambda \mathbf I)^{-1}\mathbf b\right\|_2^2-\lambda
=
\mathbf b^T(\mathbf A+\lambda \mathbf I)^{-2}\mathbf b-\lambda .
\]
To plot \(\psi\) on \([-10,10]\), we evaluate this expression on a sufficiently fine grid of \(\lambda\)-values and plot the resulting points. For the concrete data
\[
\mathbf A=\texttt{gallery('poisson',10)},\qquad 
\mathbf b=\texttt{ones}(100,1),
\]
the matrix \(\mathbf A\) is \(100\times100\) and sparse, so we use `speye` in forming \(\mathbf A+\lambda \mathbf I\). Since \(\mathbf A+\lambda \mathbf I\) may be singular for some negative \(\lambda\), the plot may show vertical asymptotes near those singular values; this is expected.

```matlab
function plot_psi(A, b)
    % Evaluate psi(lambda) = ||(A + lambda*I)^{-1} b||_2^2 - lambda
    % on the interval [-10, 10] and plot the result.

    lambda = linspace(-10, 10, 2001);
    y = zeros(size(lambda));

    n = size(A, 1);
    I = speye(n);

    for k = 1:numel(lambda)
        M = A + lambda(k) * I;
        x = M \ b;
        y(k) = norm(x)^2 - lambda(k);
    end

    figure;
    plot(lambda, y, 'LineWidth', 1.2);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('\psi(\lambda) = ||(A+\lambda I)^{-1}b||_2^2 - \lambda');
end
```

Example call for the concrete data:

```matlab
n = 10;
A = gallery('poisson', n);
b = ones(n*n, 1);
plot_psi(A, b);
```

This produces the desired plot of \(\psi(\lambda)\) over \(\lambda\in[-10,10]\).
