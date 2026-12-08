Although the composite trapezoidal rule converges for every \(f\in C^2([0,1])\), its error decreases only like \(O(n^{-2})\). Hence, to reduce a given error tolerance \(\varepsilon\) to zero in exact arithmetic, one must usually take
\[
n=\Omega(\varepsilon^{-1/2})
\]
subintervals, i.e. the cost grows quite rapidly as \(\varepsilon\to0\). Since each function evaluation may be expensive, this can be impractical.

Higher-order composite quadrature rules are relevant for the following reasons.

1. **Faster convergence for smoother integrands.**  
   If \(f\) is smoother than \(C^2\), e.g. \(f\in C^4\), then composite Simpson-type rules satisfy an error bound of the form
   \[
   |E(n)|\le C n^{-4}\max_{[0,1]}|f^{(4)}|,
   \]
   and more generally a rule of order \(p\) has an error \(O(n^{-p})\). For a prescribed tolerance \(\varepsilon\), this requires only
   \[
   n=O(\varepsilon^{-1/p})
   \]
   intervals instead of \(O(\varepsilon^{-1/2})\). For small \(\varepsilon\) and \(p>2\), this is a substantial saving in the number of function evaluations.

2. **Big-\(O\) does not capture the constants.**  
   The trapezoidal error is \(O(n^{-2})\), but the actual error may still be large for moderate \(n\), depending on the constant involving \(f''\). A higher-order rule can be much more accurate at the same or only slightly larger number of nodes when \(f\) is smooth. Thus “arbitrary accuracy is possible” does not mean “efficiently attainable” for a practical tolerance.

3. **Exploitation of extra smoothness.**  
   The trapezoidal rule cannot take advantage of the fact that many integrands are \(C^\infty\) or analytic. Gaussian quadrature, for instance, converges very rapidly for analytic integrands and can reach near machine precision with relatively few nodes. Ignoring higher derivatives when they are available wastes information about the integrand.

4. **High-dimensional quadrature.**  
   In \(d\) dimensions, a tensor-product composite rule with \(n\) subintervals in each direction uses on the order of \(n^d\) evaluations. The cost to achieve tolerance \(\varepsilon\) with an order-\(p\) rule behaves roughly like
   \[
   \varepsilon^{-d/p}.
   \]
   Increasing the order from \(p=2\) to \(p=4\) changes the exponent from \(d/2\) to \(d/4\), which is enormous in higher dimensions. The “curse of dimensionality” makes higher-order rules especially important.

5. **Floating-point limitations.**  
   In finite precision arithmetic, taking extremely large \(n\) to reduce the discretization error can lead to excessive accumulation of rounding errors and large computational cost. A higher-order rule can often achieve the same accuracy with far fewer nodes, avoiding unnecessarily large sums and potential cancellation effects.

6. **Stability and efficiency trade-offs.**  
   Well-chosen high-order rules, such as composite Gaussian quadrature, often have positive weights and good stability properties. They can provide high accuracy without the very large number of evaluations that a low-order composite rule would require.

Higher-order rules are not universally superior: they require additional smoothness, and near singularities or for merely \(C^2\) integrands their theoretical advantage may disappear. In such cases adaptive or lower-order methods are preferable. Nevertheless, whenever the integrand is sufficiently smooth—which is common in practice—higher-order quadrature rules can achieve the same accuracy far more efficiently, and are therefore essential in numerical integration.
