We need answer A only. Need formulate Newton iteration for system (2). Need rigorous. Need maybe derive Jacobian, solve linear system. Need note unknowns z=(x,lambda). F(x,lambda)= [ (A+λI)x - b ; ||x||_2^2 - λ ] =0. Newton: J_F(z_k) δ = -F(z_k); z_{k+1}=z_k+δ. Jacobian block [[A+λ_k I, x_k],[2 x_k^T, -1]] (depending dimensions; derivative first w.r.t x A+λI, w.r.t λ x; second w.r.t x 2x^T, w.r.t λ -1). Then solve
[(A+λ_k I), x_k; 2x_k^T, -1] [Δx_k; Δλ_k] = - [ (A+λ_k I)x_k - b; ||x_k||^2 - λ_k].
Equivalent equations:
(A+λ_k I) Δx_k + x_k Δλ_k = -((A+λ_k I)x_k - b)
2 x_k^T Δx_k - Δλ_k = -(||x_k||^2 - λ_k)
x_{k+1}=x_k+Δx, λ_{k+1}=λ_k+Δλ. Initial guess x_0, λ_0 maybe λ0=||x0||^2 or arbitrary.

Could simplify in terms of next iterate. Newton for (x,λ) solve:
(A+λ_k I) x_{k+1} + x_k(λ_{k+1}-λ_k)= b? Let's derive: (A+λ)x + (A+λ)Δx + x Δλ = b. Since x_{k+1}=x+Δx. A x_{k+1}+λ_k x_{k+1}+ x_k(λ_{k+1}-λ_k)=b. Second: ||x_k||^2 +2 x_k^T Δx - (λ_k+Δλ)=0 => λ_{k+1}= λ_k+Δλ =? 2x_k^T x_{k+1}-||x_k||^2 ? Let's see: ||x||^2 + 2x^T(x_{next}-x) - λ_next=0 => ||x||^2 +2x^Tx_next-2||x||^2 - λ_next=0 => 2x^T x_next - ||x||^2 - λ_next=0 => λ_next=2x^T x_next - ||x||^2. Could present standard.

Need ensure if A+λI singular possible; Newton requires solve bordered system. If nonsingular. Could give block solve. Since problem asks "Formulate Newton iteration for (2)." We can just give F, J, update.

Need perhaps mention Newton method: Start with initial (x^0, λ^0). For k=0,1,... solve:
\begin{pmatrix} A+\lambda^k I & x^k \\ (2x^k)^T & -1\end{pmatrix}
\begin{pmatrix} d_x^k \\ d_\lambda^k \end{pmatrix} = -
\begin{pmatrix} (A+\lambda^k I)x^k - b \\ \|x^k\|_2^2-\lambda^k\end{pmatrix}.
Then update.

Need if λ is scalar, x vector. Verify derivative row second -1 for w.r.t lambda. Yes.

Potential subtlety: Since A spd and λ maybe negative? no.

Need final file content only. Markdown with explanation. Should include notation.

Need be careful with sign: If solve J d = -F. Some may solve J d = F? Write correctly.

Let's formulate:

Let z_k=(x_k,λ_k), define
F(z)= [ (A+λI)x - b ; ||x||^2 - λ].
Then J_F(z)= [ A+λI, x; 2x^T, -1].
Newton update:
J_F(z_k) Δz_k = -F(z_k), z_{k+1}=z_k+Δz_k.
Componentwise as above.

Could mention initial guess e.g. x_0=0, λ_0=0 not necessary. "where the linear system is assumed nonsingular; if singular use damped/least squares not asked." Maybe not.

Need maybe "Newton iteration for (2)" could also use "solve for x_{k+1}, λ_{k+1}" linearization. Provide both to be safe.

Let's produce concise but rigorous. Ensure markdown answer only.