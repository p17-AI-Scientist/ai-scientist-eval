We need to solve linear ODE y' + (1/x) y = sin x on (0,∞). Use integrating factor μ = e^{∫1/x dx}= e^{ln x}= x. Multiply: (x y)' = x sin x. Integrate: x y = ∫ x sin x dx + C. Compute integral: ∫ x sin x dx = -x cos x + sin x + const (integration by parts). So x y = -x cos x + sin x + C. Hence y = -cos x + (sin x)/x + C/x.

Thus general solution: y(x)= -cos x + (sin x)/x + C/x.

Now boundedness: Need to examine behavior as x→0+ and x→∞.

As x→∞: cos bounded, sin x/x →0, C/x →0, so y ~ -cos x, which is bounded between -1 and 1. So all solutions bounded at infinity.

As x→0+: need series expansions: sin x = x - x^3/6 + O(x^5). So (sin x)/x = 1 - x^2/6 + O(x^4). Also -cos x = -(1 - x^2/2 + O(x^4)) = -1 + x^2/2 + O(x^4). Sum gives: -1 + 1 =0 + (x^2/2 - x^2/6) = x^2*(1/2 - 1/6)= x^2*(1/3)= x^2/3 + O(x^4). Then plus C/x term. So near 0, y ≈ C/x + O(x^2). Therefore bounded iff C=0. Then y behaves like (x^2/3)+…, bounded (tends to 0). So bounded solutions are those with C=0, i.e., y(x)= -cos x + (sin x)/x.

Check that for C=0 this function has limit 0 at 0? Actually limit 0 as derived. So bounded on (0,∞). For any C≠0, near 0 blow up like C/x, unbounded.

Thus answer. Provide rigorous reasoning, maybe mention continuity extended to 0.

Now produce answer in Markdown.