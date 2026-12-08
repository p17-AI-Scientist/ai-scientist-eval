

# Derivation of the Scalar Function $\psi(\lambda)$

Starting from the augmented system (2):
$$
\begin{cases}
(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b}, \\
\|\mathbf{x}\|_2^2 - \lambda = 0.
\end{cases}
$$
Since $\mathbf{A}$ is symmetric positive definite (s.p.d.) and any solution to (2) must satisfy $\lambda = \|\mathbf{x}\|_2^2 \ge 0$, the shifted matrix $\mathbf{A} + \lambda \mathbf{I}$ is strictly positive definite and therefore invertible for all $\lambda \ge 0$. 

Solving the first equation for $\mathbf{x}$ yields:
$$
\mathbf{x}(\lambda) = (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}.
$$
Substituting this expression into the second equation eliminates $\mathbf{x}$ and gives a scalar equation in the single unknown $\lambda$:
$$
\|(\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}\|_2^2 - \lambda = 0.
$$
Thus, we define the scalar nonlinear function $\psi: \mathbb{R} \to \mathbb{R}$ as:
$$
\boxed{\psi(\lambda) = \left\|(\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}\right\|_2^2 - \lambda}.
$$
The roots of $\psi(\lambda) = 0$ are exactly the values of $\lambda$ that satisfy the non-linear system (2). Once a root $\lambda^*$ is found, the corresponding solution vector is recovered via $\mathbf{x}^* = (\mathbf{A} + \lambda^* \mathbf{I})^{-1} \mathbf{b}$.

---

# MATLAB Implementation

Following the requested function signature, note that the prompt uses $\mathbf{x}$ as the scalar argument name in the signature. In this context, it represents the scalar parameter $\lambda$. For numerical stability and efficiency (especially with large sparse matrices), the backslash operator `\` is preferred over explicit matrix inversion, as it solves the linear system without explicitly forming the inverse.

```matlab
function y = psi(A, b, x)
% PSI Evaluates the scalar residual function psi(lambda)
%   y = psi(A, b, x) returns ||(A + x*I)^(-1)*b||^2 - x
%   Note: The input 'x' represents the scalar lambda in this context.
%         A is expected to be n-by-n, b is n-by-1.
    
    % Compute x_vec = (A + x*I)^(-1) * b using backslash for stability
    x_vec = (A + x * speye(size(A))) \ b;
    
    % Evaluate the scalar function
    y = norm(x_vec)^2 - x;
end
```

**Remark on sparsity:** Since $\mathbf{A}$ is large and sparse, using `speye(size(A))` preserves the sparse structure during the shift $\mathbf{A} + \lambda \mathbf{I}$. MATLAB's backslash operator automatically routes sparse positive definite systems to efficient sparse direct solvers (like `chol` or sparse LU), making this implementation suitable for large-scale problems.