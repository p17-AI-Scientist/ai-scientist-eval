

**Asymptotic Complexity Analysis**

The provided MATLAB implementation `mateqsolve` performs the following computational steps:
1. Two Cholesky factorizations: $\mathbf{A} = \mathbf{R}_A^\top \mathbf{R}_A$ and $\mathbf{S} = \mathbf{R}_S^\top \mathbf{R}_S$.
2. One triangular linear system solve: $\mathbf{R}_A \mathbf{X} = \mathbf{R}_S$ via back-substitution.

We analyze the floating-point operation (flop) count for an $n \times n$ dense matrix:
- **Cholesky Decomposition**: Computing the Cholesky factor of an $n \times n$ symmetric positive definite matrix requires approximately $\frac{1}{3}n^3$ flops. Performing two such decompositions yields $\frac{2}{3}n^3$ flops.
- **Triangular Solve**: Solving an upper triangular system $\mathbf{R}_A \mathbf{X} = \mathbf{R}_S$ where $\mathbf{R}_A$ and $\mathbf{R}_S$ are $n \times n$ requires back-substitution. For each of the $n$ columns of $\mathbf{X}$, solving the triangular system takes $\mathcal{O}(n^2)$ operations. Across all $n$ columns, this step requires approximately $\frac{1}{3}n^3$ to $\frac{2}{3}n^3$ flops, depending on whether the triangular structure of $\mathbf{R}_S$ is explicitly exploited by the solver.

Summing the dominant terms, the total number of arithmetic operations scales as $\frac{2}{3}n^3 + \mathcal{O}(n^3) \approx \Theta(n^3)$. 

Thus, the asymptotic complexity of the implementation is **$\mathcal{O}(n^3)$**.