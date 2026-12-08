You are taking a written university "Numerical Methods for CS(E)" exam.

# Topic: The leapfrog single step method for 2nd-order ODEs (30 points)

## Problem context

Somebody claims that the following timestepping scheme (with uniform timestep $h > 0$)
$$\begin{cases} \frac{\mathbf{v}_{j+\frac{1}{2}} - \mathbf{v}_{j-\frac{1}{2}}}{h} = \mathbf{f}(\mathbf{y}_j) \\ \frac{\mathbf{y}_{j+1} - \mathbf{y}_j}{h} = \mathbf{v}_{j+\frac{1}{2}} \end{cases} \quad \text{with} \quad \frac{1}{2}\left(\mathbf{v}_{\frac{1}{2}} + \mathbf{v}_{-\frac{1}{2}}\right) = \dot{\mathbf{y}}(0), \quad (3)$$
can be used to solve the initial value problem for the 2nd-order ODE
$$\ddot{\mathbf{y}} = \mathbf{f}(\mathbf{y}), \quad \mathbf{y}(0) = \mathbf{y}_0, \quad \dot{\mathbf{y}}(0) = \mathbf{v}_0, \quad (4)$$
where $\mathbf{f}: \mathbb{R}^d \rightarrow \mathbb{R}^d$ is supposed to be a continuous function.

## Question A (10 points)

Implement an efficient (memory usage must not depend on the parameter N) Matlab function

```matlab
function yfinal = lf(f, y0, T, N)
```

that uses N uniform timesteps of (3) to solve (4) with $\mathbf{v}_0 = 0$ on the time interval $[0, T]$, and returns an approximation for $\mathbf{y}(T)$. Here f passes a handle of type `@(y)` to the function $\mathbf{f}$.

HINT: For the first sub-step (i.e. to obtain $\mathbf{v}_{\frac{1}{2}}$), use (3) to derive $\mathbf{v}_{\frac{1}{2}} = \mathbf{v}_0 + \frac{h}{2}\mathbf{f}(\mathbf{y}_0)$.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
