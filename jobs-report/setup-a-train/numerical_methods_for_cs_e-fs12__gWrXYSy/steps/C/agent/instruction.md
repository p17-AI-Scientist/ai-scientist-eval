## Question C (3 points)

Implement a Matlab function

```matlab
function plot_psi(A, b)
```

which plots $\Psi$ for a given matrix $\mathbf{A}$ and right hand side vector $\mathbf{b}$. Plot the function in interval $[-10, 10]$ for the concrete data

```matlab
A = gallery('poisson', n); b = ones(n*n, 1);
```

with $n = 10$, as in sub-problem (3b).

HINT: A scrambled implementation of the function $\Psi$ is available in the file `psi_ref.p`, which provides the function `psi_ref(A, b, x)`.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
