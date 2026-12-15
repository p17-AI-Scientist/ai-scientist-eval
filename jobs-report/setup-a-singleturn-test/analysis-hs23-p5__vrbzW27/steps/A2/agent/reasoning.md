We need to answer: For which α ∈ ℝ there exists a bounded nontrivial solution y: (0, ∞) → ℝ of y' + x^α y = 0.

We previously found general solutions: Solve ODE: y' = -x^α y ⇒ dy/y = -x^α dx ⇒ integrate: ln|y| = -(1/(α+1)) x^{α+1} + C when α ≠ -1. So y(x) = C exp( - x^{α+1} / (α+1) ). For α = -1: equation y' + x^{-1} y = 0 ⇒ dy/y = -dx/x ⇒ ln|y| = -ln x + C ⇒ y = C x^{-1}. So general solutions: 

- α ≠ -1: y(x) = C exp( - x^{α+1} / (α+1) ) . 
- α = -1: y(x) = C x^{-1} .

Now need bounded nontrivial solution on (0,∞). Nontrivial means C≠0.

We examine boundedness as x→0+ and x→∞.

Case α ≠ -1: y(x) = C exp( - x^{α+1}/ (α+1) ). Behavior: exponent is - (1/(α+1)) x^{α+1}. Consider sign of denominator.

Let β = α+1.

Then y = C exp( - x^{β} / β ).

We need to see if exp(- x^{β} / β) remains bounded for all x>0. As x → ∞: if β>0 (α > -1), then x^{β} → ∞, exponent → -∞ if 1/β >0, so exponent → -∞, exp→0, bounded. If β<0 (α< -1), then x^{β} = x^{negative} → 0 as x→∞, exponent → -0/β = 0 (since numerator →0), so exponent → 0, exp→1, bounded (tends to 1). So at infinity both cases bounded (0 or 1). At x → 0+: If β>0, x^{β} → 0, exponent → 0, exp→1, bounded. If β<0, x^{β} = x^{negative} → ∞, exponent = -∞ / β . Since β negative, then -∞ / negative = +∞, exponent → +∞, exp → ∞, unbounded. So for α < -1 (β negative), the solution blows up near 0 (unless C=0). So bounded solution only possible if α ≥ -1? At α = -1, separate case: y = C x^{-1}. Bounded near zero? As x→0+, x^{-1} → ∞, unbounded. As x→∞, x^{-1}→0, bounded. So not bounded on (0,∞). So α = -1 excluded.

Now for α > -1, we have bounded for all x? For α > -1, β>0, exponent negative or zero. The function is continuous and positive, bounded between 0 and C (if C>0). But if C negative, magnitude similar. So bounded.

Edge case α = -1? already excluded.

What about α < -1? Bounded fails near zero. Could there be some C making it bounded? Since exponent diverges to +∞, exp diverges to ∞, any nonzero C leads to infinite magnitude. So not bounded.

Thus bounded nontrivial solution exists iff α > -1.

But need to consider α = -1 maybe with C=0? That's trivial, not allowed.

Thus answer: for α > -1.

Provide rigorous reasoning.

Write in markdown.