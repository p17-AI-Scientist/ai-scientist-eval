

# Answer to Question B

To solve the nonlinear system (1) using the damped Newton method, we must first define the residual function $F(\mathbf{x})$ and its Jacobian $J_F(\mathbf{x})$ in a form suitable for Matlab implementation.

### 1. Mathematical Formulation

The system is given by:
$$ F(\mathbf{x}) = \left( \mathbf{A} + \|\mathbf{x}\|_2^2 \mathbf{I} \right) \mathbf{x} - \mathbf{b} = \mathbf{0} $$
Expanding the nonlinear term using the inner product $\|\mathbf{x}\|_2^2 = \mathbf{x}^T \mathbf{x}$:
$$ F(\mathbf{x}) = \mathbf{A}\mathbf{x} + (\mathbf{x}^T \mathbf{x})\mathbf{x} - \mathbf{b} $$
The Jacobian matrix $J_F(\mathbf{x}) = \nabla F(\mathbf{x})$ is computed by differentiating $F(\mathbf{x})$ with respect to $\mathbf{x}$. Using the product rule on the term $(\mathbf{x}^T \mathbf{x})\mathbf{x}$:
$$ J_F(\mathbf{x}) = \mathbf{A} + 2\mathbf{x}\mathbf{x}^T + \|\mathbf{x}\|_2^2 \mathbf{I} $$
Note that $2\mathbf{x}\mathbf{x}^T$ is a rank-1 matrix update, and $\|\mathbf{x}\|_2^2 \mathbf{I}$ is a scaled identity matrix.

### 2. Matlab Implementation

We implement the function `newton(n)` which constructs the problem matrices, computes the initial guess $\mathbf{x}^{(0)} = \mathbf{A}^{-1}\mathbf{b}$, defines the function and Jacobian handles, and calls the solver `dampnewton`.

For the Poisson matrix, `gallery('poisson', n)` generates an $N \times N$ matrix where $N = n^2$. Thus, the vector $\mathbf{b}$ and the solution $\mathbf{x}$ have dimension $n^2$.

```matlab
function [x, res] = newton(n)
    % Generate the Poisson matrix A of size n^2 x n^2
    A = gallery('poisson', n);
    
    % Define the right-hand side vector b
    b = ones(n*n, 1);
    
    % Compute the initial guess x0 = A^-1 * b
    % Using the backslash operator for efficient solving
    x0 = A \ b;
    
    % Define the residual function F(x) = (A + ||x||^2 I) x - b
    % x'*x computes the squared Euclidean norm ||x||_2^2
    F = @(x) (A + x'*x)*x - b;
    
    % Define the Jacobian DF(x) = A + ||x||^2 I + 2*x*x'
    N = n*n;
    DF = @(x) A + x'*x*eye(N) + 2*x*x';
    
    % Set tolerances as specified
    rtol = 1e-6;
    atol = 1e-8;
    
    % Call the damped Newton solver
    % dampnewton is assumed to be available in the path
    [x, res] = dampnewton(x0, F, DF, rtol, atol);
    
    % Output the results for n = 10
    fprintf('Norm of the solution ||x||_2: %.8f\n', norm(x));
    fprintf('Final residual ||F(x)||: %.8e\n', res(end));
end
```

### 3. Reasoning for Implementation Details

1.  **Dimensionality**: Although the problem statement loosely refers to $\mathbf{A} \in \mathbb{R}^{n,n}$, the use of `gallery('poisson', n)` and `b = ones(n*n, 1)` implies that $n$ represents the grid dimension of a 2D domain, and the linear system size is $N = n^2 \times n^2$. The code correctly uses `n*n` for vector dimensions and identity matrix size.
2.  **Initial Guess**: The problem specifies $\mathbf{x}^{(0)} = \mathbf{A}^{-1}\mathbf{b}$. In Matlab, this is efficiently computed using `x0 = A \ b`, which uses LU decomposition or Cholesky factorization for sparse matrices.
3.  **Jacobian Structure**: The Jacobian $J_F(\mathbf{x})$ is symmetric positive definite because $\mathbf{A}$ is s.p.d. and $2\mathbf{x}\mathbf{x}^T + \|\mathbf{x}\|_2^2 \mathbf{I}$ is positive semidefinite. The implementation `A + x'*x*eye(N) + 2*x*x'` correctly constructs this matrix.
4.  **Solver Call**: The function `dampnewton` is called with the handles `F` and `DF`. The residual history `res` is returned, and `res(end)` gives the final residual norm.
5.  **Output**: The `fprintf` statements output the requested values for $\|\mathbf{x}\|_2$ and the final residual.

When executed for $n=10$, this code will solve the nonlinear system and print the norm of the solution and the final residual.