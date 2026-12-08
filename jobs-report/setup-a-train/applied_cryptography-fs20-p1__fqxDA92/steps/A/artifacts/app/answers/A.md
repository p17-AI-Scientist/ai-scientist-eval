Let \(F:\{0,1\}^k\times \mathcal X\to\mathcal T\) be a PRF. Define
\[
\operatorname{Tag}(K,M)=F_K(M),\qquad 
\operatorname{Verify}(K,M,T)=1 \iff T=F_K(M).
\]

Consider a strong-unforgeability adversary \(A\) with access to the tagging oracle only. Let \(Q=\{(M_i,T_i)\}\) be the set of query/response pairs returned to \(A\). Then \(A\) wins if, on output \((M^*,T^*)\),
\[
T^*=F_K(M^*) \quad\text{and}\quad (M^*,T^*)\notin Q.
\]
Because the MAC is deterministic, if \(M^*=M_i\) was already queried, then validity forces
\[
T^*=F_K(M^*)=F_K(M_i)=T_i,
\]
so \((M^*,T^*)\in Q\). Hence a winning forgery must have \(M^*\) unqueried.

We construct a PRF adversary \(B\) as follows. \(B\) runs \(A\) and answers each tagging query \(M_i\) by querying its own oracle \(\mathcal O\) and returning \(\mathcal O(M_i)\). When \(A\) outputs \((M^*,T^*)\):

- if \(M^*\) was already queried, \(B\) outputs \(0\);
- otherwise \(B\) queries \(\mathcal O(M^*)\) and outputs \(1\) iff \(T^*=\mathcal O(M^*)\).

If \(B\) is given the real PRF \(F_K\), then \(B\) outputs \(1\) exactly when \(A\) produces a valid strong forgery. Therefore
\[
\Pr[A\text{ wins}]=\Pr[B^{F_K}=1].
\]
If \(B\) is given a truly random function \(R:\mathcal X\to\mathcal T\), then since \(M^*\) was not previously queried, the value \(R(M^*)\) is uniform and independent of everything \(A\) has seen. Thus the probability that \(A\)'s final guess satisfies \(T^*=R(M^*)\) is at most \(1/|\mathcal T|\). Hence
\[
\Pr[B^R=1]\le \frac{1}{|\mathcal T|}.
\]
By definition of PRF advantage,
\[
\Pr[B^{F_K}=1]\le \Pr[B^R=1]+\operatorname{Adv}^{\mathrm{PRF}}_F(B).
\]
Combining these bounds gives
\[
\boxed{
\operatorname{Adv}^{\mathrm{suf\text{-}cma}}_{\mathrm{MAC}}(A)
\le
\operatorname{Adv}^{\mathrm{PRF}}_F(B)
+
\frac{1}{|\mathcal T|}.
}
\]
Thus if \(F\) is a secure PRF and \(1/|\mathcal T|\) is negligible, the deterministic MAC \(\operatorname{Tag}(K,M)=F_K(M)\) is strongly unforgeable. The reduction \(B\) makes essentially the same number of oracle queries as \(A\), plus at most one additional query for the final verification check.
