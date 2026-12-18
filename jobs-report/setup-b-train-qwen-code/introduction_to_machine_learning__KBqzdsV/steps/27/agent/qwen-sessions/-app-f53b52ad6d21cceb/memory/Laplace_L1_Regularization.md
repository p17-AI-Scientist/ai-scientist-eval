---
name: Laplace prior maps to L1 regularization λ expression
description: MAP estimation with a Laplace(0, s) prior and Gaussian noise variance σ² leads to a regularized least‑squares problem with λ = 2σ² / s and C(θ)=∑|θ_i|.
type: project
category: important_decision
keywords:
  - "Laplace prior L1 regularization"
  - "λ = 2σ² / s"
  - "quadratic regression MAP"
  - "regularized least squares λ expression"
  - "exam question 27"
  - "project‑specific ML exam"
usage_scenarios:
  - "Deriving MAP regularization for Laplace prior"
  - "Explain λ in L1‑regularized regression"
  - "Solve similar exam questions on Bayesian regularization"
---
**Rule:** For the Bayesian regression model with Gaussian noise variance σ² and independent Laplace(0, s) priors on the coefficients, the MAP estimate is equivalent to minimizing

\[ \sum_{i=1}^n (y_i - h_\theta(x_i))^2 + \lambda \sum_{j=0}^2 |\theta_j| \]

with \( \lambda = \frac{2\sigma^2}{s} \) and \( C(\theta) = \sum_{j=0}^2 |\theta_j| \).

**Why:** The negative log‑likelihood contributes \( \frac{1}{2\sigma^2}\) times the squared residuals, while the negative log‑prior contributes \( \frac{1}{s}\) times the L1 norm of the parameters. Multiplying the objective by \(2\sigma^2\) yields the above λ.

**How to apply:** Use this λ value whenever you replace a Laplace prior with an L1 regularization term in a quadratic regression (or similar linear models). Adjust λ according to the known σ² and s values.
