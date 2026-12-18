---
name: ode_solution_y_prime_plus_y_over_x_eq_sin_x
description: General solution and boundedness condition for the ODE y' + y/x = sin(x) on (0,∞)
type: project
category: task_summary
keywords:
  - "ODE y'+y/x=sin x"
  - "solution -cos x + sin x / x + C/x"
  - "bounded solution C=0"
  - "integrating factor method"
  - "C/x"
  - "C=0"
usage_scenarios:
  - "Solve similar linear first‑order ODEs with a sine forcing term"
  - "Determine bounded solutions for first‑order linear ODEs"
  - "Provide an example of using integrating factor method in an exam"
---
**General solution**
$$y(x) = -\cos x + \frac{\sin x}{x} + \frac{C}{x},\qquad C\in\mathbb{R},\; x>0.$$
This follows from the integrating‑factor $\mu(x)=x$ and integration by parts.

**Boundedness**
The term $C/x$ diverges as $x\to0^{+}$ unless $C=0$.  The remaining terms $-\cos x$ and $\sin x/x$ are bounded on $(0,\infty)$.  Hence the solution is bounded on the whole interval iff $C=0$, i.e.
$$y_{\text{bounded}}(x) = -\cos x + \frac{\sin x}{x}.$$

**Why:** Needed to answer exam question A3 about this differential equation.
**How to apply:** Use the formula when the ODE $y'+y/x=\sin x$ appears; restrict to $C=0$ when a bounded solution on $(0,\infty)$ is required.
