---
name: solution_ivp_y_prime_plus_y_eq_x3
description: Solution of the initial‑value problem y' + y = x^3 with y(1)=1 on (0,∞)
type: project
category: task_summary
keywords:
  - "solution y' + y = x^3"
  - "initial condition y(1)=1"
  - "C = 3e"
  - "exponential decay term"
  - "linear ODE constant coefficient"
  - "IVP solution"
usage_scenarios:
  - "provide exam answer for a linear ODE IVP"
  - "reference similar IVP when teaching integrating factor method"
---
**General solution**
\[
 y(x)=x^{3} - 3x^{2} + 6x - 6 + C e^{-x},\qquad C\in\mathbb{R}.
\]
**Applying the initial condition** $y(1)=1$ gives $C=3e$, so the unique solution is
\[
 \boxed{y(x)=x^{3} - 3x^{2} + 6x - 6 + 3e^{,1-x}},\qquad x>0.
\]
The term $3e^{1-x}=3e\,e^{-x}$ decays exponentially as $x\to\infty$; the polynomial part dominates for large $x$.
