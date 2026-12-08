

### Reasoning

To plot the scalar non-linear function $\psi(\lambda)$ over the interval $[-10, 10]$, we must numerically evaluate the function at a set of discrete points within this interval and then visualize the resulting pairs $(\lambda, \psi(\lambda))$.

1.  **Discretization**: We define a vector of $\lambda$ values, `lambdas`, using `linspace` to create a uniform grid of points between $-10$ and $10$. A sufficient number of points (e.g., 500 or 1000) is chosen to ensure the plotted curve is smooth.
2.  **Evaluation**: For each point $\lambda_i$ in the grid, we compute the value $\psi(\lambda_i)$. The problem provides a reference function `psi_ref(A, b, x)` which implements the calculation of $\psi$ for given matrix $\mathbf{A}$, vector $\mathbf{b}$, and scalar $x$ (representing $\lambda$). We apply this function to each element of the `lambdas` vector. Since `psi_ref` typically accepts a scalar, we evaluate it in a loop or using `arrayfun`.
3.  **Visualization**: Finally, we use the `plot` function to draw the curve, adding labels for the axes and a title to describe the plot. We also ensure the x-axis limits are set to $[-10, 10]$ to match the requested interval.

### MATLAB Implementation

```matlab
function plot_psi(A, b)
    % Define the number of evaluation points
    N = 1000;
    
    % Create a grid of lambda values in the interval [-10, 10]
    lambdas = linspace(-10, 10, N);
    
    % Initialize the array to store the function values
    psi_vals = zeros(N, 1);
    
    % Evaluate psi_ref for each lambda value
    % psi_ref(A, b, x) computes psi(x) for scalar x
    for k = 1:N
        psi_vals(k) = psi_ref(A, b, lambdas(k));
    end
    
    % Plot the function
    figure;
    plot(lambdas, psi_vals, 'b-', 'LineWidth', 1.5);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
    
    % Set the x-axis limits to the specified interval
    xlim([-10, 10]);
end
```