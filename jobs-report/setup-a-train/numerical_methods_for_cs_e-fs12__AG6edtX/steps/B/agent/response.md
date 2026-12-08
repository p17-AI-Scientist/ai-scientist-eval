

### Solution to Question B

#### Reasoning

To compute the solution $\mathbf{X}$ of the non-linear matrix equation $\mathbf{X}^\top \mathbf{A} \mathbf{X} = \mathbf{S}$, we rely on the result established in Question A. The unique upper triangular solution $\mathbf{X}$ with positive diagonal entries is given by:
$$ \mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S $$
where $\mathbf{U}_A$ and $\mathbf{U}_S$ are the upper triangular Cholesky factors of $\mathbf{A}$ and $\mathbf{S}$, respectively. That is:
$$ \mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A \quad \text{and} \quad \mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S $$
with $\mathbf{U}_A, \mathbf{U}_S$ having strictly positive diagonal entries.

**Verification of the Solution:**
We substitute $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$ into the left-hand side of the equation:
$$
\begin{aligned}
\mathbf{X}^\top \mathbf{A} \mathbf{X} &= (\mathbf{U}_A^{-1} \mathbf{U}_S)^\top (\mathbf{U}_A^\top \mathbf{U}_A) (\mathbf{U}_A^{-1} \mathbf{U}_S) \\
&= \mathbf{U}_S^\top (\mathbf{U}_A^\top)^{-1} \mathbf{U}_A^\top \mathbf{U}_A \mathbf{U}_A^{-1} \mathbf{U}_S \\
&= \mathbf{U}_S^\top (\mathbf{U}_A^\top)^{-1} \mathbf{U}_A^\top \mathbf{I} \mathbf{U}_S \\
&= \mathbf{U}_S^\top \mathbf{I} \mathbf{U}_S \\
&= \mathbf{U}_S^\top \mathbf{U}_S = \mathbf{S}.
\end{aligned}
$$
Thus, $\mathbf{X}$ is indeed a solution. Since $\mathbf{A}$ and $\mathbf{S}$ are s.p.d., $\mathbf{U}_A$ and $\mathbf{U}_S$ exist and are unique (with positive diagonals), ensuring $\mathbf{X}$ is unique.

**Implementation Details:**
1.  **Cholesky Decomposition**: In MATLAB, the function `chol(M)` computes the Cholesky factorization of a symmetric positive definite matrix `M`. By definition, `R = chol(M)` returns an upper triangular matrix `R` such that `R' * R == M`. This allows us to set `U_A = chol(A)` and `U_S = chol(S)`.
2.  **Solving for X**: The equation $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$ is equivalent to solving the linear system $\mathbf{U}_A \mathbf{X} = \mathbf{U}_S$. Since $\mathbf{U}_A$ is upper triangular, this system is solved efficiently using back substitution. MATLAB's left division operator `\` automatically detects the triangular structure and applies the appropriate algorithm.

#### MATLAB Implementation

```matlab
function X = mateqsolve(A, S)
    % Compute the Cholesky decomposition of A: A = U_A' * U_A
    % MATLAB's chol returns the upper triangular factor R such that R'*R = A
    U_A = chol(A);
    
    % Compute the Cholesky decomposition of S: S = U_S' * U_S
    U_S = chol(S);
    
    % Solve the linear system U_A * X = U_S for X.
    % Since U_A is upper triangular, the backslash operator uses back substitution.
    X = U_A \ U_S;
end
```