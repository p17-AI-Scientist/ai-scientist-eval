We need to answer question A3: solve ODE y' + y / x = sin(x) on (0,∞). Provide general solution, then determine which solutions are bounded.

Equation: y' + (1/x) y = sin x. Linear first-order. Use integrating factor μ(x)=exp(∫1/x dx)=exp(ln x)=x. So multiply both sides: x y' + y = x sin x. Left side derivative of x y: (x y)' = x sin x. Integrate: x y = ∫ x sin x dx + C.

Compute integral: ∫ x sin x dx. Use integration by parts: u = x, dv = sin x dx => du=dx, v = -cos x. So integral = -x cos x + ∫ cos x dx = -x cos x + sin x + const. So x y = -x cos x + sin x + C. Hence y(x) = -cos x + (sin x)/x + C / x.

Thus the general solution: y(x) = -cos x + sin x / x + C / x, for arbitrary constant C ∈ ℝ.

Now we need to determine which solutions are bounded on (0,∞). We examine each term:

- -cos x is bounded (between -1 and 1).
- sin x / x: as x→∞, sin x / x → 0, bounded overall (max magnitude ≤ 1/x, for x≥1, also near 0 need to check). As x→0+, sin x ≈ x, so sin x / x → 1. So term bounded (continuous extension at 0 gives 1). On (0,∞) it's bounded by maybe 1 from near zero and decreasing afterwards, magnitude ≤1.

- C / x: As x→∞, C/x → 0, bounded. As x→0+, C/x → ±∞ unless C=0. So boundedness on entire interval (0,∞) requires that term not blow up at 0. Since interval is (0,∞), we consider behavior as x→0+. If we require bounded on entire (0,∞), need limit finite as x→0+. So C must be zero. If C=0, solution reduces to y(x) = -cos x + sin x / x, which is bounded (cos bounded, sin x/x bounded). So only solution for which C=0 is bounded.

But also check if any other C could produce bounded function? Since term C/x diverges as x→0. No. So only bounded solution is y(x) = -cos x + sin x / x.

One might also argue that if we consider boundedness on (a,∞) for any a>0, all solutions bounded, but they ask on (0,∞). So answer: the unique bounded solution corresponds to C=0.

Thus answer in Markdown with reasoning.

Let's craft final answer, referencing earlier parts maybe not needed.

Write in /app/answers/A3.md.