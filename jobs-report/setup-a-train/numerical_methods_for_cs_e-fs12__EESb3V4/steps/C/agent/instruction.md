## Question C (10 points)

Implement a Matlab function

```matlab
function order = lforder(f, y0, T)
```

which determines and outputs the order of convergence of the error $\|\mathbf{y}(T) - \mathbf{y}^{(N)}\|_2$ for the timestepping scheme (3) by comparing with the result from `lfode45`. Use numbers N of time steps N equal to $2^{4, \ldots, 9}$.

Compute the order for $d=1$, $\mathbf{f}(y) = \sin(y)$, $\mathbf{y}(0) = 1$, and $T=1$.

HINT: Scrambled implementations of `lf(f,y0,T,N)` and `lfode45(f,y0,T,N)` are available through `lf_ref.p` and `lfode45_ref.p`.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
