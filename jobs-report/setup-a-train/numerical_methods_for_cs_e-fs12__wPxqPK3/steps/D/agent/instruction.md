## Question D (20 points)

Implement an efficient Matlab function

```matlab
function y = multA(n, f, x)
```

which computes the matrix vector product $\mathbf{y} = \mathbf{A}\mathbf{x}$ with an asymptotic computational effort of $O(n \log(n))$. Here f passes a handle to the function $f$.

Compute the norm $\|\mathbf{y}\|_2$ of the vector $\mathbf{y}$ from `multA` for $n=10$, $\mathbf{x} = (1, 2, \ldots, 10)^\top$ and $f(x) = \sin(x)$.

HINT: Multiplication with a Toeplitz matrix can be realized by a multiplication with a circulant matrix.

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
