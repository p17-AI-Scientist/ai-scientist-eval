We need to solve a constrained optimization: maximize f = x + y subject to constraint g(x,y)= x^2 + (1/3) y^2 = 1 (ellipse). Use Lagrange multipliers.

Set ∇f = λ ∇g.

∇f = (1,1). ∇g = (2x, (2/3) y).

Equations: 1 = λ 2x → (1) ; 1 = λ (2/3) y → (2).

Thus λ = 1/(2x) = 3/(2y). So 1/(2x) = 3/(2y) → cross multiply: y = 3 x.

Plug into constraint: x^2 + (1/3) ( (3x)^2 ) = 1 → x^2 + (1/3) * 9 x^2 = 1 → x^2 + 3 x^2 = 1 → 4 x^2 = 1 → x^2 = 1/4 → x = ± 1/2.

Corresponding y = 3x → y = ± 3/2. Need to evaluate f = x + y = x + 3x = 4x.

Thus for x = 1/2 → f = 4 * 1/2 = 2. For x = -1/2 → f = -2. Max is 2 at point (1/2, 3/2). Check boundary (ellipse is closed, smooth). Max found.

Thus answer: maximal value 2, attained at (1/2, 3/2). Provide explanation.

Add note about verifying that this is maximum, not minimum; you can also note that the other critical point gives minimum -2.

Write in markdown with LaTeX.

