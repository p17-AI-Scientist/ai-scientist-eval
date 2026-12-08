## Question B (15 points)

Implement a Matlab function

```matlab
function [x, res] = newton(n)
```

which uses the damped Newton method

```matlab
function [x, res] = dampnewton(x0, F, DF, rtol, atol)
```

provided in the file `dampnewton.m` to solve (1) for

```matlab
A = gallery('poisson', n); b = ones(n*n, 1);
```

with initial guess $\mathbf{x}^{(0)} := \mathbf{A}^{-1}\mathbf{b}$. Use relative tolerance (rtol) of $10^{-6}$ and absolute tolerance (atol) of $10^{-8}$. Output the norm of the solution vector $\|\mathbf{x}\|_2$ and the final residual `res(end)` for $n = 10$.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
