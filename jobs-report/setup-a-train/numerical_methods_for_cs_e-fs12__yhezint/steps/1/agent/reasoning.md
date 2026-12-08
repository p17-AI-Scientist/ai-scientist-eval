We need answer exam style. Need explain why higher-order composite quadrature rules relevant despite trapezoid O(n^-2) and can achieve arbitrary accuracy for C2. Need rigorous reasoning. Need discuss computational efficiency, error constants, smoothness, convergence order, number of evaluations, dimension, singularities, non-smooth, stability maybe. 7 points. Need write complete answer to /app/answers/1.md but we cannot write files; final must be exact content. We can present markdown. Need only answer file content. Let's craft.

Need answer why higher order composite quadrature rules relevant. Key points:
- O(n^-2) means to achieve tolerance ε need n ≈ C ε^-1/2 evaluations, cost huge. Higher order p: E=O(n^-p) (or h^p) requires n ≈ (C/ε)^{1/p}; for smooth f higher p dramatically fewer evaluations.
- Error constants: asymptotic order doesn't say for given n; higher-order may have smaller constants. For smooth integrands, Gauss/Simpson outperform.
- Trapezoidal requires C^2 but if f smoother, can exploit. For analytic functions Euler-Maclaurin shows trapezoid actually has spectral-like correction? But composite higher order and Gaussian better. Need be careful: trapezoidal on periodic analytic is exponentially accurate, but general interval has error series due endpoints. Higher-order help.
- In multiple dimensions curse of dimensionality: n^d; higher order reduces n per dimension for tolerance, huge.
- If f not C2, trapezoid order degrades; higher-order rules assume more smoothness so not always appropriate. But for smooth integrands relevant. Conversely adaptivity, singularity handling. Higher order can reduce roundoff? Actually higher-order quadrature may have positive weights stable, Abel? Simpson? Need discuss tradeoff: high order not universally better because smoothness, stability, roundoff, nonuniform.
- Cheaper than refining n due to function eval expensive / expensive integrand. Also memory etc.
- Composite Simpson requires only modest extra? Actually Simpson evaluations at nodes plus midpoint, 2n+1; error O(h^4) for C4.

Question wording: It is known for f∈C2, trapezoidal error O(n^-2). Thus trapezoidal could be used to solve any numerical quadrature problem with C2 integrand arbitrary accuracy. Explain why higher-order composite quadrature rules relevant nevertheless.

Need rigorous reasoning. Maybe mention for C2, trapezoid is optimal-ish among simple rules? But higher order require more smoothness; for merely C2 not benefit asymptotically. Yet many integrands smoother than C2; can exploit extra regularity. We can state not relevant for worst-case C2? But in practice.

Let's structure:
1. Accuracy vs work: define cost W(n). For trapezoid need n_T(ε) ≤ C ε^{-1/2}. A composite rule order q has error ≤ C_q n^{-q} (h^q), so n_q ≤ C_q^{1/q} ε^{-1/q}; for small ε and q>2, ε^{-1/q} much smaller than ε^{-1/2}. Number of f evaluations roughly n or mn; asymptotic dependence on ε. Example: ε=1e-8, trapezoid n~1e4 times constant, 4th order n~100, etc.
2. Error constants and moderate n: Big-O only asymptotic. For fixed n, higher order can be much smaller if f smooth and derivatives bounded. Thus "arbitrary accuracy" doesn't mean efficient.
3. Smoothness exploitation: C2 is minimum. If f C4/C6/analytic, trapezoid cannot exploit higher derivatives; Simpson/Gauss can. For C∞/analytic, Gauss-Legendre converges superalgebraically/faster, can reach machine precision with small n. (Composite Gauss p nodes etc.)
4. Multidimensional: d-dimensional quadrature with tensor product n^d points. Error O(n^{-p}) per dim, cost to tolerance ε ~ ε^{-d/p}; increasing p from 2 to 4 changes exponent d/2 to d/4 huge.
5. Practical issues: expensive function evaluations, time limits; high-order reduces number of evaluations/roundoff accumulation, stability if positive weights. Also adaptive/hybrid. However not free: need extra smoothness; near singularities high-order may be poor, so use adaptive/lower order. Smooth integrands common.
6. Maybe mention higher-order rules can also help with noise? Actually high-order may amplify noise; but positive Gaussian weights stable. Composite high-order with positive weights good.
7. Rigorous claim: For f∈C^q, composite Newton-Cotes/Gauss error bound. Example Simpson composite: for f∈C4, E_S(n)= -(1/180) h^4 (b-a) f^{(4)}(ξ)? with h? Need formula maybe. Simpsons composite error: -(b-a)/180 h^4 f^(4)(ξ), h? If n subinterval length h, composite Simpson with n subintervals? Usually error -(b-a)/180 h^4 max|f4| where h=(b-a)/n and n even? Actually composite Simpson with n subintervals h=(b-a)/n: E = -(b-a)/180 h^4 f^(4)(ξ). That gives O(n^-4). Trapezoid E= -(b-a)/12 h^2 f''(ξ). For same number? Simpsons uses n+1 nodes? Composite Simpson n subintervals uses n+1 nodes if nodes every h including endpoints and Simpson over pairs? Let's not overdo. State.

Need answer to /app/answers/1.md. Since final is saved verbatim. Use Markdown with math.

Need "rigorous reasoning for each claim". Could include equations. Exam context 7 points. Keep concise but complete.

Potential nuance: "higher-order composite quadrature rules" in numerical methods. They may expect: Although trapezoid converges, for smooth f higher order faster and fewer function evals. Also if higher derivatives bounded, better. If f only C2, higher order not necessarily applicable; but if f smoother, use. Need maybe explain "could be used to solve any C2 problem arbitrary accuracy" but requires increasing n; for high dimensions impossible. Higher order reduce computational cost. Also in finite precision, n too large causes roundoff, so higher-order can achieve tolerance without massive n; but high order may have roundoff due weights? For positive weights less. The trapezoid with huge n accumulates roundoff O(n eps), so arbitrary accuracy in exact arithmetic but limited in floating point. Higher-order can reduce n and roundoff. This is a good point.

Need mention "higher-order composite quadrature rules" maybe Newton-Cotes. For analytic functions, Gauss quadrature. Need clarify order: Composite rule with local degree m has error O(h^p) for p=m+1 (if m odd? Newton Cotes). Higher p.

Let's draft final with headings.

Potential exact phrase: "A higher order rule is relevant not because trapezoidal fails in exact arithmetic, but because it may be prohibitively expensive or numerically unreliable." Good.

Let's final only content.