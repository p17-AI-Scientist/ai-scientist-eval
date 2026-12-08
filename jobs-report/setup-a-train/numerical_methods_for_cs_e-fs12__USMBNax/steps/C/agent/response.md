

To plot the scalar function $\psi(\lambda)$ over the interval $[-10, 10]$, we follow a straightforward numerical procedure:

1. **Discretize the domain**: We generate a fine grid of $\lambda$ values spanning the interval $[-10, 10]$ using MATLAB's `linspace` function.
2. **Evaluate the function**: For each $\lambda$ in the grid, we compute the value of $\psi(\lambda)$. The problem statement provides a reference implementation `psi_ref(A, b, x)` which computes exactly the function derived in Question B: $\psi(\lambda) = \|(\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}\|_2^2 - \lambda$. We apply this function element-wise across our grid.
3. **Visualize**: We plot the resulting pairs $(\lambda, \psi(\lambda))$ using the `plot` command, ensuring proper axis labels and a grid for clarity.

Below is the complete MATLAB implementation for the requested function:

```matlab
function plot_psi(A, b)
    % Generate a dense grid of lambda values over [-10, 10]
    lambda_vals = linspace(-10, 10, 500);
    
    % Evaluate the function psi_ref at each grid point
    % psi_ref(A, b, x) computes ||(A + x*I)^(-1)*b||^2 - x
    y_vals = arrayfun(@(x) psi_ref(A, b, x), lambda_vals);
    
    % Plot the results
    figure;
    plot(lambda_vals, y_vals, 'b-', 'LineWidth', 1.5);
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
    grid on;
    xlim([-10, 10]);
end
```