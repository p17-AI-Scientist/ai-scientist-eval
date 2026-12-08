

### 1. Complete Cubic Spline Interpolant

Let $\mathcal{S}_{3, \mathcal{M}}$ denote the space of cubic splines on the knot set $\mathcal{M}$. A function $S \in \mathcal{S}_{3, \mathcal{M}}$ is a **complete cubic spline interpolant** of $p$ if it satisfies the interpolation conditions:
$$S(t_i) = p(t_i) \quad \text{for } i = 0, \dots, n,$$
$$S'(a) = p'(a) \quad \text{and} \quad S'(b) = p'(b).$$

Since $p$ is a cubic polynomial on $[a, b]$, it is trivially a piecewise cubic polynomial (with a single interval) and is $C^2$ (in fact $C^\infty$) on $[a, b]$. Therefore, $p \in \mathcal{S}_{3, \mathcal{M}}$. Furthermore, $p$ obviously satisfies the interpolation conditions above. Thus, $p$ is a valid complete cubic spline interpolant of itself.

To show that the complete cubic spline interpolant is unique (and hence must be $p$), suppose $S_1, S_2 \in \mathcal{S}_{3, \mathcal{M}}$ are two complete cubic spline interpolants of $p$. Let $D(x) = S_1(x) - S_2(x)$. Then $D \in \mathcal{S}_{3, \mathcal{M}}$, $D(t_i) = 0$ for all $i$, and $D'(a) = D'(b) = 0$.

Consider the integral $I = \int_a^b [D''(x)]^2 \, dx$. Integrating by parts once yields:
$$I = \Big[ D''(x) D'(x) \Big]_a^b - \int_a^b D'''(x) D'(x) \, dx.$$
The boundary term vanishes because $D'(a) = D'(b) = 0$. Since $D$ is a cubic spline, $D'''(x)$ is piecewise constant. Let $D'''(x) = c_i$ for $x \in (t_i, t_{i+1})$. We can evaluate the remaining integral by splitting it over the subintervals:
$$\int_a^b D'''(x) D'(x) \, dx = \sum_{i=0}^{n-1} \int_{t_i}^{t_{i+1}} c_i D'(x) \, dx = \sum_{i=0}^{n-1} c_i \Big( D(t_{i+1}) - D(t_i) \Big) = 0,$$
since $D(t_i) = 0$ for all $i$. Therefore, $I = \int_a^b [D''(x)]^2 \, dx = 0$.

Because $D''$ is continuous on $[a, b]$, $I = 0$ implies $D''(x) = 0$ for all $x \in [a, b]$. Integrating twice, $D'(x)$ is constant and $D(x)$ is constant. Given $D'(a) = 0$ and $D(a) = 0$, we conclude $D'(x) \equiv 0$ and $D(x) \equiv 0$. Hence, $S_1 \equiv S_2$, proving uniqueness. Since $p$ is a complete cubic spline interpolant of $p$, the complete cubic spline interpolant always agrees with $p$.

---

### 2. Natural Cubic Spline Interpolant

A **natural cubic spline interpolant** $N \in \mathcal{S}_{3, \mathcal{M}}$ of $p$ is defined by the conditions:
$$N(t_i) = p(t_i) \quad \text{for } i = 0, \dots, n,$$
$$N''(a) = 0 \quad \text{and} \quad N''(b) = 0.$$

For $N$ to agree with $p$, the polynomial $p$ itself would need to satisfy the natural boundary conditions, i.e., $p''(a) = 0$ and $p''(b) = 0$. However, an arbitrary cubic polynomial does not necessarily have vanishing second derivatives at the endpoints.

**Counterexample:** 
Let $p(x) = x^3$ on the interval $[a, b] = [0, 1]$. The second derivative is $p''(x) = 6x$. Evaluating at the endpoints gives $p''(0) = 0$ but $p''(1) = 6 \neq 0$.
The natural cubic spline interpolant $N$ must satisfy $N''(1) = 0$ by definition, whereas $p''(1) = 6$. Since $N''(1) \neq p''(1)$, it is impossible for $N(x)$ to equal $p(x)$ on $[0, 1]$.

Therefore, the natural cubic spline interpolant need not agree with $p$.