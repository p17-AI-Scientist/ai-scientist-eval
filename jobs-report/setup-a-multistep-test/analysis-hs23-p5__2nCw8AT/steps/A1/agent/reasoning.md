We need to produce answer in Markdown, file path /app/answers/A1.md. Provide rigorous solution: solving ODE y' + x^α y = 0 on (0,∞), real-valued solutions depending on α.

Equation linear first-order, integrating factor: μ(x) = exp(∫ x^α dx) = exp( x^{α+1}/(α+1) ) for α ≠ -1, otherwise μ = exp(∫ x^{-1}dx) = exp(ln x) = x.

General solution: y(x) = C * exp( -∫ x^α dx ) = C * exp( -x^{α+1}/(α+1) ) for α ≠ -1. For α = -1: equation y' + (1/x) y =0 => solution y = C / x.

Need to discuss existence at 0? Interval (0,∞). For α > -1, integral yields finite exponent as x→0: x^{α+1} tends to 0, exponent →0, solution tends to C. For α < -1, exponent term x^{α+1} diverges as x→0, because exponent is negative (α+1<0). Then exp(-x^{α+1}/(α+1)) behaves like exp(-∞) maybe zero or infinite depending sign. Compute sign: α+1 negative => denominator negative; x^{α+1} → ∞ as x→0+. Then -x^{α+1}/(α+1) = - (∞)/negative = +∞, so exponent goes to +∞, solution tends to ∞ unless C=0. So only trivial solution extends continuously to 0? but domain is (0,∞) open, so no need to extend.

All real-valued solutions: for any constant C∈ℝ, the formula above gives solution on (0,∞). Also the zero solution for C=0 works for all α.

We may note that for α = -1, solution y = C/x.

Thus answer.

Provide rigorous reasoning: show integrating factor, integration constant.

Edge cases: α = -1.

Thus produce Markdown file.

