Let the MAC scheme be defined by
\[
\operatorname{Tag}(K,M)=F(K,M),
\qquad
\operatorname{Vrfy}(K,M,T)=1 \iff T=F(K,M),
\]
where \(F:\{0,1\}^k\times \mathcal X\to \mathcal T\). Write \(\tau=|\mathcal T|\).

We prove strong unforgeability under chosen-message attack without a verification oracle. Let \(A\) be a MAC adversary that makes at most \(q\) Tag queries and finally outputs a pair \((M^*,T^*)\). Its strong-unforgeability advantage is
\[
\operatorname{Adv}^{\mathrm{suf\text{-}cma}}_{\mathrm{MAC}}(A)
=
\Pr\bigl[A \text{ outputs a valid pair }(M^*,T^*)\text{ not previously queried}\bigr].
\]

Construct a PRF adversary \(B\) as follows. \(B\) runs \(A\), answering each Tag query \(M\) by querying its own oracle and returning the answer. It records all queried message/tag pairs. When \(A\) outputs \((M^*,T^*)\), \(B\) proceeds as follows:

- If \(M^*\) was already queried by \(A\), then \(B\) outputs \(0\). Indeed, if \(T^*\) equals the previously returned tag, the pair is not new; if \(T^*\) differs, it is invalid because the MAC is deterministic.
- If \(M^*\) was not queried by \(A\), then \(B\) queries its oracle at \(M^*\), obtaining \(y\), and outputs \(1\) iff \(y=T^*\).

Thus \(B\) makes at most \(q+1\) oracle queries.

In the real PRF experiment, where \(B\)'s oracle is \(F(K,\cdot)\), \(B\) outputs \(1\) exactly when \(A\) has produced a valid new pair. Hence
\[
\Pr[B^{F(K,\cdot)}=1]=\operatorname{Adv}^{\mathrm{suf\text{-}cma}}_{\mathrm{MAC}}(A).
\]

In the ideal experiment, where \(B\)'s oracle is a truly random function \(R:\mathcal X\to\mathcal T\), if \(M^*\) was previously queried then \(B\) outputs \(0\). If \(M^*\) was not previously queried, then \(R(M^*)\) is uniform over \(\mathcal T\) and independent of \(A\)'s view, so
\[
\Pr[T^*=R(M^*)]=\frac1{|\mathcal T|}=\frac1\tau.
\]
Therefore
\[
\Pr[B^{R}=1]\le \frac1\tau.
\]

By the definition of PRF advantage,
\[
\operatorname{Adv}^{\mathrm{suf\text{-}cma}}_{\mathrm{MAC}}(A)
=
\Pr[B^{F(K,\cdot)}=1]
\le
\Pr[B^{R}=1]+\operatorname{Adv}^{\mathrm{prf}}_F(B)
\le
\frac1{|\mathcal T|}+\operatorname{Adv}^{\mathrm{prf}}_F(B).
\]

Hence the MAC is strongly unforgeable whenever \(F\) is a secure PRF. Concretely, for every MAC adversary \(A\) making at most \(q\) Tag queries, there exists a PRF adversary \(B\) making at most \(q+1\) queries such that
\[
\boxed{
\operatorname{Adv}^{\mathrm{suf\text{-}cma}}_{\mathrm{MAC}}(A)
\le
\operatorname{Adv}^{\mathrm{prf}}_F(B)+\frac1{|\mathcal T|}.
}
\]
The term \(1/|\mathcal T|\) is the probability that the adversary guesses the random-function value on an unqueried message. If \(F\) is a secure PRF and \(|\mathcal T|\) is large, this advantage is negligible.
