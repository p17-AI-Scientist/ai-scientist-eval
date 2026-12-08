## Question D (10 points)

Implement a Matlab function

```matlab
function lambda = psi_zero(A, b)
```

which uses Matlab's function `fzero` to solve the scalar non-linear problem from the previous sub-problem. Output the obtained $\lambda$ for the data $\mathbf{A}$ and $\mathbf{b}$ as specified in sub-problem (4c).
HINT: You have to find two values $0 \le \lambda_a \le \lambda_b$ such that $\psi(\lambda_a) < 0$ and $\psi(\lambda_b) > 0$.
HINT: A scrambled implementation of the function $\Psi$ is available in the file `psi_ref.p`, which provides the function `psi_ref(A, b, x)`.

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
