

### Question C

To implement the function `plot_psi(A, b)`, we utilize the scalar function $\psi(\lambda)$ derived in Question B. Recall that for a given $\lambda$, the value of the function is given by:
$$
\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda.
$$
This expression can be evaluated efficiently by solving the linear system
$$
(\mathbf{A} + \lambda \mathbf{I}) \mathbf{w} = \mathbf{b}
$$
for the vector $\mathbf{w}$. Since $\mathbf{A}$ is symmetric, we have:
$$
\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} = \left( (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \right)^T \left( (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \right) = \mathbf{w}^T \mathbf{w} = \|\mathbf{w}\|_2^2.
$$
Thus, $\psi(\lambda) = \|\mathbf{w}\|_2^2 - \lambda$.

The MATLAB function below implements this evaluation over the interval $[-10, 10]$. It uses the backslash operator (`\`) to solve the linear systems, which is efficient for the sparse matrices $\mathbf{A}$ typical in this context. We use `speye(n)` to ensure the identity matrix is sparse, preserving the sparsity of $\mathbf{A} + \lambda \mathbf{I}$ during addition.

```matlab
function plot_psi(A, b)
    % PLOT_PSI Plots the function psi(lambda) for a given matrix A and vector b.
    %
    % Inputs:
    %   A : n-by-n symmetric positive definite matrix
    %   b : n-by-1 right-hand side vector
    %
    % The function plots psi(lambda) = b'(A + lambda*I)^(-2)b - lambda
    % over the interval [-10, 10].

    % Define a dense grid of lambda values in the interval [-10, 10]
    lambda_grid = linspace(-10, 10, 1000);
    psi_values = zeros(size(lambda_grid));
    
    % Determine the size of the matrix
    n = size(A, 1);
    
    % Evaluate psi(lambda) for each point in the grid
    for k = 1:length(lambda_grid)
        lambda = lambda_grid(k);
        
        % Solve (A + lambda*I) * w = b
        % We use speye to maintain sparsity if A is sparse
        w = (A + lambda * speye(n)) \ b;
        
        % Compute psi(lambda) = ||w||^2 - lambda
        psi_values(k) = w' * w - lambda;
    end
    
    % Generate the plot
    figure;
    plot(lambda_grid, psi_values, 'b-', 'LineWidth', 1.5);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
    
    % Mark the interval boundaries
    xline(-10, 'r--');
    xline(10, 'r--');
end
```

**Note on the specific data:**
When called with the data from sub-problem (3b) ($n=10$, $A = \text{gallery}('poisson', 10)$, $b = \text{ones}(100, 1)$), this function will generate the plot of the scalar non-linear equation over the specified interval. The roots of the plotted function correspond to the valid values of $\lambda$ for the original non-linear system.