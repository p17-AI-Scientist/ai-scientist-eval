## Question B (10 points)

Use the adaptive Matlab built-in integrator `ode45` with absolute tolerance $10^{-10}$ and relative tolerance $10^{-8}$ in a Matlab function

```matlab
function yfinal = lfode45(f, y0, T)
```

that also computes an approximation of $\mathbf{y}(T)$ for the solution $\mathbf{y}(t)$ of (4) with $\mathbf{v}_0 = 0$ and $\mathbf{y}_0$ passed in `y0`.

HINT: Rewrite (4) as system of first order ordinary differential equations.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
