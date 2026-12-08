

**MATLAB Implementation**
```matlab
function X = mateqsolve(A, S)
    % Compute upper Cholesky factors: A = R_A' * R_A, S = R_S' * R_S
    % MATLAB's chol(A) returns an upper triangular matrix with positive diagonals.
    R_A = chol(A);
    R_S = chol(S);
    
    % Solve the triangular system R_A * X = R_S via back-substitution.
    % Since R_A is non-singular, the solution X is unique and upper triangular.
    X = R_A \ R_S;
end
```

**Rigorous Justification**

1. **Cholesky Decomposition Step:** 
   Since $\mathbf{A}$ and $\mathbf{S}$ are symmetric positive definite (s.p.d.), the Cholesky factorization theorem guarantees the existence of unique upper triangular matrices with strictly positive diagonal entries, denoted $\mathbf{R}_A$ and $\mathbf{R}_S$, such that
   $$ \mathbf{A} = \mathbf{R}_A^\top \mathbf{R}_A \quad \text{and} \quad \mathbf{S} = \mathbf{R}_S^\top \mathbf{R}_S. $$
   MATLAB's built-in `chol` function implements this algorithm efficiently and is guaranteed to succeed for s.p.d. inputs, returning exactly these upper triangular factors.

2. **Reduction to a Linear System:**
   Substituting the Cholesky factors into the original equation (5) yields:
   $$ \mathbf{X}^\top (\mathbf{R}_A^\top \mathbf{R}_A) \mathbf{X} = \mathbf{R}_S^\top \mathbf{R}_S. $$
   By associativity of matrix multiplication, this can be rewritten as:
   $$ (\mathbf{R}_A \mathbf{X})^\top (\mathbf{R}_A \mathbf{X}) = \mathbf{R}_S^\top \mathbf{R}_S. $$
   Let $\mathbf{Y} = \mathbf{R}_A \mathbf{X}$. Because $\mathbf{R}_A$ and the unknown solution $\mathbf{X}$ are both upper triangular, their product $\mathbf{Y}$ is necessarily upper triangular. The equation thus states that $\mathbf{Y}$ and $\mathbf{R}_S$ share the same Cholesky decomposition with respect to $\mathbf{S}$.

3. **Uniqueness Argument:**
   From Question A, we proved that the upper triangular solution to $\mathbf{Y}^\top \mathbf{Y} = \mathbf{S}$ is unique under the constraint of positive diagonal entries. Since MATLAB's `chol` produces factors with strictly positive diagonals, $\mathbf{R}_S$ satisfies this constraint. Therefore, by the uniqueness result established in (A), we must have $\mathbf{Y} = \mathbf{R}_S$. Substituting back $\mathbf{Y} = \mathbf{R}_A \mathbf{X}$ gives the linear matrix equation:
   $$ \mathbf{R}_A \mathbf{X} = \mathbf{R}_S. $$

4. **Numerical Solution:**
   The coefficient matrix $\mathbf{R}_A$ is upper triangular and non-singular (its diagonal entries are strictly positive). The backslash operator `\` in MATLAB is specifically optimized for triangular systems, employing numerically stable back-substitution. Solving $\mathbf{R}_A \mathbf{X} = \mathbf{R}_S$ recovers $\mathbf{X}$ in $\mathcal{O}(n^2)$ floating-point operations. The structural properties are preserved: since $\mathbf{R}_A^{-1}$ and $\mathbf{R}_S$ are both upper triangular, their product $\mathbf{X} = \mathbf{R}_A^{-1} \mathbf{R}_S$ is guaranteed to be upper triangular, satisfying all problem constraints. Using `\` instead of explicit matrix inversion avoids unnecessary computational overhead and improves numerical stability.