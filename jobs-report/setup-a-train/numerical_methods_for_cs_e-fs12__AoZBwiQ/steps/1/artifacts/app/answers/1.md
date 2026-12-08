Although the composite trapezoidal rule converges for every \(f\in C^2([0,1])\), the statement
\[
E_T(n)=O(n^{-2})
\]
is only asymptotic. It says nothing about the size of the constant multiplying \(n^{-2}\), nor about the computational cost required to reach a prescribed tolerance. Higher-order quadrature rules are therefore relevant for several reasons.

### 1. Higher accuracy per function evaluation

For the composite trapezoidal rule, if \(M_2=\|f''\|_{\infty}\), then
\[
|E_T(n)|\le \frac{M_2}{12n^2}.
\]
Thus, to guarantee an error at most \(\varepsilon>0\), it is enough to choose
\[
n_T\ge \sqrt{\frac{M_2}{12\varepsilon}},
\]
so the number of function evaluations behaves like
\[
N_T=\Theta(\varepsilon^{-1/2}).
\]
For a higher-order rule such as composite Simpson, assuming \(f\in C^4\) and \(n\) even,
\[
|E_S(n)|\le \frac{M_4}{180n^4},
\]
so to achieve error \(\varepsilon\) it suffices to take
\[
n_S\ge \left(\frac{M_4}{180\varepsilon}\right)^{1/4},
\qquad
N_S=\Theta(\varepsilon^{-1/4}).
\]
Since \(\varepsilon^{-1/4}\ll \varepsilon^{-1/2}\) for small \(\varepsilon\), the higher-order rule requires dramatically fewer evaluations to reach the same tolerance. For example, with \(M_2=M_4=1\) and \(\varepsilon=10^{-10}\), the trapezoidal rule needs roughly \(3\cdot 10^4\) subintervals, while Simpson’s rule needs fewer than \(100\) panels.

More generally, a stable composite rule of order \(r>2\), under sufficient smoothness, has error \(O(n^{-r})\). Then the cost to reach tolerance \(\varepsilon\) grows like \(\Theta(\varepsilon^{-1/r})\), which is asymptotically smaller than the trapezoidal cost \(\Theta(\varepsilon^{-1/2})\).

### 2. Exploiting smoothness of the integrand

The trapezoidal rule uses only the fact that \(f\in C^2\). Many integrands are much smoother, e.g. \(C^\infty\) or analytic. Higher-order rules exploit this additional regularity: Simpson’s rule uses \(f^{(4)}\), Gaussian quadrature can achieve much higher polynomial order per node, and for analytic functions the convergence can even be exponential. Using a second-order rule on a highly smooth function wastes the available smoothness and may require enormous \(n\) to obtain high accuracy.

### 3. Computational cost and finite precision

In practice, \(f\) may be expensive to evaluate, and a very large \(n\) may be prohibitively slow or memory-intensive. Moreover, floating-point summation of \(n\) terms accumulates roundoff roughly proportional to \(n u\), where \(u\) is the unit roundoff. The theoretical statement “arbitrary accuracy” is therefore limited by finite precision: if the trapezoidal rule requires an enormous number of terms, roundoff may dominate before the desired accuracy is reached. Higher-order rules attain the same tolerance with much smaller \(n\), reducing both cost and accumulated roundoff.

### 4. Adaptivity and error estimation

Higher-order rules, especially paired quadratures such as Gauss–Kronrod or adaptive Simpson methods, provide efficient local error estimates. These are essential for automatic and adaptive quadrature algorithms, which concentrate function evaluations where the integrand is difficult. Such algorithms are usually far more efficient than a uniform second-order rule.

### 5. Important caveat

The advantage of higher order is conditional on sufficient smoothness. If \(f\) is only known to be \(C^2\), then a high-order error estimate such as \(O(n^{-4})\) is not justified, and the trapezoidal rule may be more robust. Very high-degree Newton–Cotes rules may also suffer from negative weights and ill-conditioning. Therefore, in practice one chooses between orders adaptively, using higher-order rules when the integrand is smooth and stable, and lower-order or adaptive/graded rules when regularity is limited.

In summary, the trapezoidal rule is theoretically sufficient for \(C^2\)-integrands, but higher-order composite quadrature rules are practically important because they exploit smoothness, require far fewer function evaluations for a given tolerance, reduce computational cost and roundoff accumulation, and enable efficient adaptive error control.
