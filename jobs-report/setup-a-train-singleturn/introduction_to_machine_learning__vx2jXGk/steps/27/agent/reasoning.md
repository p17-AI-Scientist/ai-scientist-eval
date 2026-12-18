We need to determine MAP estimation for Bayesian linear regression with Laplace prior (L1 regularization). Model: y_i = h_\theta(x_i) + epsilon, epsilon ~ N(0, sigma^2). Prior: each theta_i ~ Laplace(0, s). Laplace density: p(theta_i) = (1/(2s)) exp(-|theta_i|/s). Prior independent across i, so p(theta) = (1/(2s))^3 exp(- (1/s) sum_i |theta_i|).

MAP maximizes posterior: p(theta|data) ∝ p(y|theta) p(theta). Likelihood: product over i N(y_i | h_theta(x_i), sigma^2) => proportional to exp( - (1/(2 sigma^2)) sum_i (y_i - h_theta(x_i))^2 ). So the negative log-posterior (ignoring constants) = (1/(2 sigma^2)) sum_i (y_i - h_theta(x_i))^2 + (1/s) sum_j |theta_j|.

Thus MAP = arg min over theta of (1/(2 sigma^2)) sum_i (y_i - h_theta(x_i))^2 + (1/s) sum_j |theta_j|. Multiply whole objective by 2 sigma^2 to get standard form sum squares + lambda * C.

Given they wrote as arg min sum (y_i - hθ)^2 + λ C(θ). So we need to match.

We have original cost: (1/(2 sigma^2)) SSE + (1/s) L1. Multiply by 2 sigma^2: SSE + (2 sigma^2)/s * L1. So λ = (2 sigma^2)/s and C(θ) = sum_i |θ_i|. That matches option C.

Check sign: C is positive sum of abs. Option C has λ = 2σ^2 / s, C = sum |θ|. Yes.

Thus answer: ["C"].

Return JSON file.

