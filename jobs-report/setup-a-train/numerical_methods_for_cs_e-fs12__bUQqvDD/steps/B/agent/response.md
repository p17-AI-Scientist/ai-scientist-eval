

# Solution B

## MATLAB Implementation

```matlab
function X = mateqsolve(A, S)
    % Compute the unique upper triangular Cholesky factors with positive diagonal entries.
    % chol(A) returns R such that A = R' * R.
    U_A = chol(A); 
    U_S = chol(S); 
    
    % Solve the linear system U_A * X = U_S for X.
    % Since U_A is upper triangular, the backslash operator uses efficient back-substitution.
    X = U_A \ U_S; 
end
```

## Reasoning

1.  **Closed-Form Solution**: As proven in Question A, the non-linear matrix equation $\mathbf{X}^\top \mathbf{A} \mathbf{X} = \mathbf{S}$ can be linearized by substituting the Cholesky decompositions $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$ and $\mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S$. This yields $(\mathbf{U}_A \mathbf{X})^\top (\mathbf{U}_A \mathbf{X}) = \mathbf{U}_S^\top \mathbf{U}_S$. Due to the uniqueness of the Cholesky factorization for s.p.d. matrices with positive diagonal entries, we deduce $\mathbf{U}_A \mathbf{X} = \mathbf{U}_S$. Consequently, the unique upper triangular solution is $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$.

2.  **Cholesky Factorization**: MATLAB's built-in `chol` function computes the Cholesky decomposition of a symmetric positive definite matrix. By default, `chol(A)` returns an upper triangular matrix $R$ such that $A = R^\top R$, with strictly positive diagonal entries. Thus, `U_A = chol(A)` and `U_S = chol(S)` correctly compute the factors $\mathbf{U}_A$ and $\mathbf{U}_S$ required by the derived solution.

3.  **Numerical Solving Strategy**: The relation $\mathbf{X} = \mathbf{U}_A^{-1} \mathbf{U}_S$ represents a linear system of the form $\mathbf{U}_A \mathbf{X} = \mathbf{U}_S$. Since $\mathbf{U}_A$ is upper triangular, this system is solved via back-substitution. In MATLAB, using the backslash operator (`X = U_A \ U_S`) is the standard and rigorous practice for solving linear systems. It automatically detects the triangular structure of the coefficient matrix and employs back-substitution, which is computationally efficient ($O(n^3)$) and numerically stable. Explicitly computing the inverse (e.g., `inv(U_A) * U_S`) is discouraged as it is less stable and more computationally expensive.