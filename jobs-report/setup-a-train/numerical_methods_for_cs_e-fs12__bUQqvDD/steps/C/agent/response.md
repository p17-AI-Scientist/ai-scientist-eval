

# Complexity Analysis

The asymptotic complexity of the implemented `mateqsolve` function is **$O(n^3)$**.

## Justification

1. **Cholesky Decomposition**: 
   Computing the Cholesky decomposition $\mathbf{A} = \mathbf{U}_A^\top \mathbf{U}_A$ and $\mathbf{S} = \mathbf{U}_S^\top \mathbf{U}_S$ each requires approximately $\frac{1}{3}n^3$ floating-point operations (flops). Thus, both decomposition steps individually have a time complexity of $O(n^3)$.

2. **Back-Substitution**: 
   The core operation `X = U_A \ U_S` solves the linear system $\mathbf{U}_A \mathbf{X} = \mathbf{U}_S$. Since $\mathbf{U}_A$ is an $n \times n$ upper triangular matrix and the right-hand side $\mathbf{U}_S$ is also $n \times n$ (effectively providing $n$ right-hand sides), solving the system via back-substitution requires approximately $n^3$ flops (specifically, $\frac{1}{2}n^2$ flops per column across $n$ columns). This step also has a time complexity of $O(n^3)$.

3. **Total Complexity**: 
   Adding the costs of the Cholesky factorizations and the linear solve gives:
   $$ O(n^3) + O(n^3) + O(n^3) = O(n^3). $$
   Consequently, the overall asymptotic time complexity of the algorithm in terms of the problem size parameter $n$ is cubic, **$O(n^3)$**.