

### Derivation of the Scalar Function $\psi(\lambda)$

From the first equation of the augmented system (2), we can solve for $\mathbf{x}$ explicitly in terms of the scalar parameter $\lambda$, assuming $\mathbf{A} + \lambda \mathbf{I}$ is nonsingular (which holds for $\lambda \geq 0$ since $\mathbf{A}$ is s.p.d.):
$$
(\mathbf{A} + \lambda \mathbf{I})\mathbf{x} = \mathbf{b} \quad \Rightarrow \quad \mathbf{x}(\lambda) = (\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}.
$$
Substituting this expression into the second equation of (2), $\|\mathbf{x}\|_2^2 - \lambda = 0$, eliminates $\mathbf{x}$ and yields a scalar non-linear equation solely in $\lambda$:
$$
\|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 - \lambda = 0.
$$
Thus, the required scalar function $\psi : \mathbb{R} \mapsto \mathbb{R}$ is defined as:
$$
\boxed{\psi(\lambda) = \|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 - \lambda}.
$$
The zeros of $\psi(\lambda)$ correspond exactly to the valid $\lambda$-components of the solutions to the original non-linear system (1).

---

### MATLAB Implementation

Although the mathematical definition explicitly uses a matrix inverse, computing $(\mathbf{A} + \lambda \mathbf{I})^{-1}$ is numerically unstable and computationally wasteful. Since $\mathbf{A}$ is large and sparse, we instead solve the linear system $(\mathbf{A} + \lambda \mathbf{I})\mathbf{v} = \mathbf{b}$ for $\mathbf{v}$ (where $\mathbf{v} = \mathbf{x}$), and then evaluate the scalar residual. 

Following the exact function signature requested (noting that the third argument `x` in the signature corresponds to the scalar $\lambda$ in the derivation):

```matlab
function y = psi(A, b, x)
    % x represents the scalar lambda in the derivation
    n = size(A, 1);
    
    % Solve (A + lambda*I) * v = b using the backslash operator.
    % speye ensures the identity matrix preserves sparsity for large n.
    v = (A + x * speye(n)) \ b;  
    
    % Evaluate the scalar residual psi(lambda) = ||v||^2 - lambda
    y = norm(v)^2 - x;
end
```

**Numerical Reasoning:**
1. **Avoiding Explicit Inversion:** The backslash operator `\` performs a numerically stable solve (via LU/Cholesky factorization or sparse symbolic analysis) rather than forming the inverse matrix, which is both more accurate and significantly faster.
2. **Sparsity Exploitation:** `speye(n)` constructs a sparse identity matrix. Adding a scaled sparse identity to a sparse matrix `A` preserves the sparsity pattern, allowing the linear solver to use optimized sparse routines.
3. **Input Mapping:** The prompt's signature uses `x` as the third argument. In the context of the reduced scalar equation, this input parameter plays the role of $\lambda$.