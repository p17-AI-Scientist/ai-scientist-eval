

# Root Finding for $\psi(\lambda)$ using `fzero`

To solve the scalar non-linear equation $\psi(\lambda) = 0$, we utilize MATLAB's `fzero` function. `fzero` is designed to find a root of a function of one scalar variable. To ensure robust convergence and avoid issues with multiple roots or divergence, it is best practice to provide a bracketing interval $[\lambda_a, \lambda_b]$ such that $\psi(\lambda_a)$ and $\psi(\lambda_b)$ have opposite signs.

## Rigorous Derivation of the Bracketing Interval

The scalar function is defined as:
$$
\psi(\lambda) = \left\|(\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}\right\|_2^2 - \lambda.
$$
We seek $\lambda^* \in \mathbb{R}$ such that $\psi(\lambda^*) = 0$. We analyze the properties of $\psi(\lambda)$ for $\lambda \ge 0$ to determine a valid interval.

### 1. Analysis at $\lambda = 0$
At $\lambda = 0$, the function evaluates to:
$$
\psi(0) = \left\|\mathbf{A}^{-1} \mathbf{b}\right\|_2^2.
$$
Since $\mathbf{A}$ is a symmetric positive definite (s.p.d.) matrix, it is invertible. Given that $\mathbf{b} = \mathbf{1} \neq \mathbf{0}$, the vector $\mathbf{A}^{-1}\mathbf{b}$ is non-zero. Therefore:
$$
\psi(0) > 0.
$$
We set the lower bound of our interval to $\lambda_a = 0$.

### 2. Monotonicity and Existence of a Root
Let us examine the derivative of the term $\|(\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}\|_2^2$ with respect to $\lambda$. Using the chain rule and the fact that $\frac{d}{d\lambda}(\mathbf{A} + \lambda \mathbf{I})^{-1} = -(\mathbf{A} + \lambda \mathbf{I})^{-2}$:
$$
\frac{d}{d\lambda} \left( \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} \right) = \mathbf{b}^T \left( -2(\mathbf{A} + \lambda \mathbf{I})^{-3} \right) \mathbf{b} = -2 \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-3} \mathbf{b}.
$$
Since $\mathbf{A}$ is s.p.d., $\mathbf{A} + \lambda \mathbf{I}$ is s.p.d. for all $\lambda \ge 0$, which implies $(\mathbf{A} + \lambda \mathbf{I})^{-3}$ is also s.p.d. Thus, the quadratic form $\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-3} \mathbf{b}$ is strictly positive (as $\mathbf{b} \neq \mathbf{0}$). Consequently:
$$
\frac{d}{d\lambda} \psi(\lambda) = -2 \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-3} \mathbf{b} - 1 < 0.
$$
The function $\psi(\lambda)$ is strictly decreasing. Since $\psi(0) > 0$ and $\lim_{\lambda \to \infty} \psi(\lambda) = -\infty$, there exists a unique root $\lambda^* \in (0, \infty)$.

### 3. Derivation of the Upper Bound $\lambda_b$
We need to find $\lambda_b > 0$ such that $\psi(\lambda_b) < 0$. The condition $\psi(\lambda_b) < 0$ is equivalent to:
$$
\left\|(\mathbf{A} + \lambda_b \mathbf{I})^{-1} \mathbf{b}\right\|_2^2 < \lambda_b.
$$
Using the property of the spectral norm for an s.p.d. matrix $\mathbf{M}$, $\|\mathbf{M}^{-1}\mathbf{b}\|_2 \le \|\mathbf{M}^{-1}\|_2 \|\mathbf{b}\|_2 = \frac{1}{\lambda_{\min}(\mathbf{M})} \|\mathbf{b}\|_2$. For $\mathbf{M} = \mathbf{A} + \lambda_b \mathbf{I}$, the smallest eigenvalue is $\mu_{\min}(\mathbf{A}) + \lambda_b > \lambda_b$. Thus:
$$
\left\|(\mathbf{A} + \lambda_b \mathbf{I})^{-1} \mathbf{b}\right\|_2 \le \frac{\|\mathbf{b}\|_2}{\lambda_b}.
$$
Squaring both sides, we get:
$$
\left\|(\mathbf{A} + \lambda_b \mathbf{I})^{-1} \mathbf{b}\right\|_2^2 \le \frac{\|\mathbf{b}\|_2^2}{\lambda_b^2}.
$$
A sufficient condition for $\psi(\lambda_b) < 0$ is therefore:
$$
\frac{\|\mathbf{b}\|_2^2}{\lambda_b^2} < \lambda_b \iff \lambda_b^3 > \|\mathbf{b}\|_2^2 \iff \lambda_b > \|\mathbf{b}\|_2^{2/3}.
$$
We can choose $\lambda_b = \|\mathbf{b}\|_2^{2/3} + 1$ to strictly satisfy this condition.

## MATLAB Implementation

Based on the derived interval $[0, \|\mathbf{b}\|_2^{2/3} + 1]$, we implement the function `psi_zero`. We use a function handle to wrap `psi_ref`, passing the matrix $\mathbf{A}$ and vector $\mathbf{b}$ fixed for the call.

```matlab
function lambda = psi_zero(A, b)
    % PSI_ZERO Finds the root of psi(lambda) = 0 using fzero.
    %
    % Input:
    %   A - Sparse symmetric positive definite matrix
    %   b - Right-hand side vector
    % Output:
    %   lambda - The scalar root satisfying psi(lambda) = 0
    
    % Define the scalar function using the reference implementation
    % psi_ref(A, b, x) computes ||(A + x*I)^(-1)*b||^2 - x
    f = @(x) psi_ref(A, b, x);
    
    % Determine the bracketing interval [lambda_a, lambda_b]
    % lambda_a = 0 is guaranteed to have psi(0) > 0
    lambda_a = 0;
    
    % lambda_b is chosen such that psi(lambda_b) < 0.
    % Sufficient condition: lambda_b > ||b||^(2/3)
    % We add a small margin to ensure strict inequality.
    norm_b = norm(b);
    lambda_b = norm_b^(2/3) + 1;
    
    % Call fzero with the bracketing interval.
    % fzero requires f(lambda_a) and f(lambda_b) to have opposite signs.
    % Our choice of interval guarantees this property due to the 
    % strict monotonicity of psi and the derived bound.
    lambda = fzero(f, [lambda_a, lambda_b]);
end
```