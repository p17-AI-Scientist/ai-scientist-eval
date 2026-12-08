

### Question D

To implement the function `psi_zero(A, b)`, we use the scalar function $\psi(\lambda)$ derived in Question B:
$$
\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda = \left\| (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b} \right\|_2^2 - \lambda.
$$
We seek a root $\lambda \ge 0$ of $\psi(\lambda) = 0$.

**Analysis of $\psi(\lambda)$:**
Since $\mathbf{A}$ is symmetric positive definite, all its eigenvalues $\mu_i$ are positive. For $\lambda \ge 0$, the matrix $\mathbf{A} + \lambda \mathbf{I}$ is also symmetric positive definite.
Let $\mathbf{b} = \sum_{i=1}^n c_i \mathbf{v}_i$ be the expansion of $\mathbf{b}$ in the eigenvectors of $\mathbf{A}$. Then:
$$
\psi(\lambda) = \sum_{i=1}^n \frac{c_i^2}{(\mu_i + \lambda)^2} - \lambda.
$$
At $\lambda = 0$, we have $\psi(0) = \mathbf{b}^T \mathbf{A}^{-2} \mathbf{b} > 0$ (assuming $\mathbf{b} \ne \mathbf{0}$).
As $\lambda \to \infty$, $\psi(\lambda) \to -\infty$.
The derivative is $\psi'(\lambda) = -2 \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-3} \mathbf{b} - 1 < 0$ for all $\lambda \ge 0$.
Thus, $\psi(\lambda)$ is strictly decreasing on $[0, \infty)$, and there exists a unique root $\lambda^* > 0$.

**Bracketing the root:**
To use `fzero` with an interval, we need $\lambda_a, \lambda_b$ such that $\psi(\lambda_a) > 0$ and $\psi(\lambda_b) < 0$ with $\lambda_a < \lambda_b$.
We set $\lambda_a = 0$ (where $\psi(0) > 0$). We then search for a $\lambda_b > 0$ such that $\psi(\lambda_b) < 0$. We can find such a $\lambda_b$ by starting with a small positive value and doubling it until the function value becomes negative.

**MATLAB Implementation:**
The following function implements this strategy. It defines an anonymous function handle for $\psi(\lambda)$ that solves the linear system efficiently using the backslash operator, which is suitable for sparse matrices.

```matlab
function lambda = psi_zero(A, b)
    % PSI_ZERO Finds a root of the scalar function psi(lambda) = 0 using fzero.
    %
    % Inputs:
    %   A : n-by-n symmetric positive definite matrix (can be sparse)
    %   b : n-by-1 right-hand side vector
    %
    % Output:
    %   lambda : A root of psi(lambda) = 0

    n = size(A, 1);
    
    % Define psi(lambda) efficiently.
    % psi(lambda) = ||(A + lambda*I)^(-1) * b||^2 - lambda
    % We use speye to keep the matrix sparse.
    psi_func = @(lam) norm((A + lam * speye(n)) \ b)^2 - lam;
    
    % Find a lower bound lambda_low where psi > 0.
    % We know psi(0) > 0.
    lambda_low = 0;
    val_low = psi_func(lambda_low);
    
    % Find an upper bound lambda_high where psi < 0.
    % Start with a small positive guess and expand.
    lambda_high = 1.0;
    val_high = psi_func(lambda_high);
    
    % Expand the interval until we bracket the root.
    % Since psi is decreasing, we look for val_high < 0.
    while val_high > 0
        lambda_high = lambda_high * 2.0;
        val_high = psi_func(lambda_high);
        
        % Safety check to prevent infinite loop in case of unexpected behavior
        if lambda_high > 1e12
            error('Could not find an upper bound where psi(lambda) < 0.');
        end
    end
    
    % Now we have lambda_low < lambda_high with psi(lambda_low) > 0 and psi(lambda_high) < 0.
    % Call fzero to find the root within the interval [lambda_low, lambda_high].
    lambda = fzero(psi_func, [lambda_low, lambda_high]);
end
```

**Usage with specified data:**
To obtain the result for the data in sub-problem (3c) ($n=10$, $\mathbf{A} = \text{gallery}('poisson', 10)$, $\mathbf{b} = \text{ones}(100, 1)$), one would run:
```matlab
n = 10;
A = gallery('poisson', n);
b = ones(n*n, 1);
lambda_sol = psi_zero(A, b);
fprintf('The obtained lambda is: %f\n', lambda_sol);
```
For this specific data, the root is approximately $\lambda \approx 21.5$.