Although the composite trapezoidal rule converges for every \(f\in C^2([0,1])\), the statement \(E(n)=O(n^{-2})\) is only an asymptotic statement and does not imply that it is the most efficient method for a given accuracy.

For the composite trapezoidal rule we have, for some \(\xi\in(0,1)\),
\[
E_T(n)=-\frac{1}{12n^2}f''(\xi),
\qquad
|E_T(n)|\le \frac{\|f''\|_\infty}{12n^2}.
\]
Thus to guarantee an error \(\le \varepsilon\), one needs roughly
\[
n_T(\varepsilon)\approx \sqrt{\frac{\|f''\|_\infty}{12\varepsilon}}
=O(\varepsilon^{-1/2})
\]
subintervals. A higher-order rule of order \(p>2\) has an error of the form
\[
|E_p(n)|\le \frac{C}{n^p},
\]
provided \(f\) has the required smoothness. Then the number of subintervals needed is
\[
n_p(\varepsilon)=O(\varepsilon^{-1/p}),
\]
which grows much more slowly as \(\varepsilon\to0\). For example, for a \(C^4\) function, composite Simpson’s rule satisfies
\[
E_S(n)=-\frac{1}{180n^4}f^{(4)}(\xi),
\]
so its error is \(O(n^{-4})\). For the same number of subintervals, it can be dramatically more accurate than the trapezoidal rule, and for small tolerances it requires far fewer function evaluations. This saving becomes even larger for higher-order Gaussian quadrature, whose composite error is \(O(n^{-2m})\) for sufficiently smooth \(f\).

The advantage is particularly important when function evaluations are expensive, e.g. when each evaluation requires a numerical simulation. Fewer evaluations mean less computation time and less accumulated roundoff. In floating-point arithmetic, the exact mathematical limit \(n\to\infty\) cannot be taken; summing very many terms also accumulates roundoff error. A higher-order rule can reach the same accuracy with a smaller \(n\), reducing both cost and numerical error. High-order Gaussian rules also have positive weights, which gives good numerical stability, unlike very high-order Newton–Cotes rules with many negative weights.

Furthermore, many practical integrands are not merely \(C^2\); they are \(C^\infty\) or analytic. Higher-order methods exploit this additional regularity. For analytic functions, high-order/spectral quadrature can converge exponentially fast, making it vastly superior to the \(O(n^{-2})\) trapezoidal rule. In higher dimensions the gain in computational work is even more pronounced, since reducing the required number of subdivisions in each coordinate can reduce a tensor-product cost by a large factor.

Finally, higher-order rules are not always superior: for functions with only limited smoothness, or with singularities, their formal high order may not be attained, and lower-order or adaptive methods may be preferable. But for smooth integrands and demanding accuracy, higher-order composite quadrature rules are relevant because they give much greater efficiency, smaller roundoff, and better exploitation of available smoothness.
