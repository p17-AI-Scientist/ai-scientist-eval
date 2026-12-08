

### Reasoning for the Root-Finding Strategy

From Question B, the scalar non-linear equation is given by $\psi(\lambda) = \|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 - \lambda = 0$. 
Since $\mathbf{A}$ is symmetric positive definite (s.p.d.), all its eigenvalues are strictly positive. For $\lambda \geq 0$, the matrix $\mathbf{A} + \lambda \mathbf{I}$ remains s.p.d. and invertible.

We analyze the behavior of $\psi(\lambda)$ at the boundaries of the domain $\lambda \geq 0$:
1. At $\lambda = 0$, $\psi(0) = \|\mathbf{A}^{-1}\mathbf{b}\|_2^2 > 0$ because $\mathbf{b} \neq \mathbf{0}$.
2. As $\lambda \to \infty$, the norm $\|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2$ decays as $\mathcal{O}(1/\lambda^2)$. Therefore, $\psi(\lambda) \approx -\lambda \to -\infty$.

By the Intermediate Value Theorem, there exists at least one root $\lambda^* \in (0, \infty)$ where $\psi(\lambda^*) = 0$. 
MATLAB's `fzero` requires an initial interval $[\lambda_a, \lambda_b]$ where the function values have opposite signs, i.e., $\psi(\lambda_a) \cdot \psi(\lambda_b) < 0$. Although the hint mentions $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$, the exact ordering of signs is interchangeable for bracketing methods; we simply need a sign change. We can find such an interval by starting with $\lambda_a = 0$ (where $\psi > 0$) and incrementally searching for $\lambda_b$ until $\psi(\lambda_b) < 0$.

### MATLAB Implementation

The function below implements this bracketing strategy and calls `fzero` to compute the root to machine precision.

```matlab
function lambda = psi_zero(A, b)
    % Define the scalar function psi(lambda) using the provided reference code
    psi_fun = @(lam) psi_ref(A, b, lam);
    
    % Initialize bracketing interval [la, lb]
    la = 0;
    lb = 1;
    
    % Incrementally expand the interval until a sign change is found.
    % We know psi(0) > 0, so we look for lb where psi(lb) < 0.
    while psi_fun(la) * psi_fun(lb) > 0
        la = lb;
        lb = lb * 2;  % Exponential search to quickly reach the root's vicinity
    end
    
    % Call fzero with the bracketed interval [la, lb]
    % This guarantees convergence to a root where the sign changes
    lambda = fzero(psi_fun, [la, lb]);
end
```

**Explanation of the Code:**
- `psi_fun` creates an anonymous function handle that wraps `psi_ref`, capturing $\mathbf{A}$ and $\mathbf{b}$ from the workspace.
- The `while` loop performs an exponential search to efficiently locate a point $\lambda_b$ where $\psi(\lambda_b)$ becomes negative, ensuring `la * lb` brackets a root.
- `fzero` uses a combination of bisection, secant, and inverse quadratic interpolation to converge to $\lambda^*$ within the guaranteed sign-changing interval $[\lambda_a, \lambda_b]$.
- The final scalar $\lambda$ is returned as the output.