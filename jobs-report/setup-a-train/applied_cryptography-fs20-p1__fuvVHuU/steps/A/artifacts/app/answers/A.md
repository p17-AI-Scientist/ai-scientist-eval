# Problem 1A: PRF-based MAC is strongly unforgeable

Let \(F:\{0,1\}^k\times\mathcal X\to\mathcal T\) be a PRF. Define the MAC scheme \(\mathsf{MAC}\) by
\[
\mathsf{Tag}(K,M)=F(K,M),
\qquad
\mathsf{Vrfy}(K,M,T)=1 \iff T=F(K,M).
\]

Consider the strong unforgeability game \(\mathrm{SuF\text{-}CMA}\) without a verification oracle:

1. Sample \(K\leftarrow\{0,1\}^k\).
2. The adversary \(A\) may query \(\mathsf{Tag}(K,\cdot)\) on messages of its choice. For each query \(M\), it receives \(T=F(K,M)\); record \((M,T)\) in a set \(Q\).
3. At the end, \(A\) outputs \((M^*,T^*)\) and wins if
   \[
   \mathsf{Vrfy}(K,M^*,T^*)=1
   \quad\text{and}\quad
   (M^*,T^*)\notin Q.
   \]
Let
\[
\mathsf{Adv}^{\mathrm{suf\text{-}cma}}_{\mathsf{MAC}}(A)
=
\Pr[A\text{ wins}].
\]

We prove
\[
\boxed{
\mathsf{Adv}^{\mathrm{suf\text{-}cma}}_{\mathsf{MAC}}(A)
\le
\mathsf{Adv}^{\mathrm{prf}}_{F}(B)
+
\frac{1}{|\mathcal T|}
}
\]
for an efficient PRF adversary \(B\) constructed from \(A\).

Because \(\mathsf{Tag}\) is deterministic, if \(M^*\) was queried, then the only valid tag for \(M^*\) is the tag already returned by the oracle, namely \(F(K,M^*)\). That pair is in \(Q\), so it cannot be a winning strong forgery. Hence any winning output must satisfy that \(M^*\) was never queried.

Construct the PRF adversary \(B\) as follows. Given an oracle
\[
\mathcal O:\mathcal X\to\mathcal T,
\]
run \(A\), answering each tag query \(M\) with \(\mathcal O(M)\), and recording \((M,\mathcal O(M))\) in \(Q\). When \(A\) outputs \((M^*,T^*)\):

- If \(M^*\) was queried, output \(0\).
- Otherwise, query \(T'\leftarrow\mathcal O(M^*)\) and output \(1\) if and only if \(T'=T^*\).

This \(B\) is efficient because it just simulates \(A\) and makes at most one additional oracle query.

Let \(\mathrm{Real}\) be the experiment where \(\mathcal O=F(K,\cdot)\), and let \(\mathrm{Rand}\) be the experiment where \(\mathcal O=R\) for a truly random function \(R:\mathcal X\to\mathcal T\).

In \(\mathrm{Real}\), \(B\) outputs \(1\) exactly when \(A\) produces a valid strong forgery: if \(M^*\) was queried, \(A\) cannot win, and if \(M^*\) was unqueried, then
\[
T^*=F(K,M^*)=\mathcal O(M^*).
\]
Thus
\[
\Pr[B^{F(K,\cdot)}=1]=\Pr[A\text{ wins in }\mathrm{Real}].
\]

Similarly, in \(\mathrm{Rand}\), \(B\) outputs \(1\) exactly when \(A\) wins against the random-function MAC:
\[
\Pr[B^{R}=1]=\Pr[A\text{ wins in }\mathrm{Rand}].
\]

Therefore, writing \(\mathsf{Adv}^{\mathrm{prf}}_F(B)=
\left|\Pr[B^{F(K,\cdot)}=1]-\Pr[B^R=1]\right|\), we get
\[
\mathsf{Adv}^{\mathrm{suf\text{-}cma}}_{\mathsf{MAC}}(A)
=
\Pr[A\text{ wins in }\mathrm{Real}]
\le
\mathsf{Adv}^{\mathrm{prf}}_F(B)
+
\Pr[A\text{ wins in }\mathrm{Rand}].
\]

It remains to bound the random-function experiment. As argued, a winning output must have \(M^*\) unqueried. Conditional on all answers given to \(A\), the value \(R(M^*)\) is independent and uniformly distributed over \(\mathcal T\). Thus for any \(T^*\) chosen by \(A\),
\[
\Pr[T^*=R(M^*)]=\frac{1}{|\mathcal T|}.
\]
Hence
\[
\Pr[A\text{ wins in }\mathrm{Rand}]
\le
\frac{1}{|\mathcal T|}.
\]

Combining the two bounds gives
\[
\boxed{
\mathsf{Adv}^{\mathrm{suf\text{-}cma}}_{\mathsf{MAC}}(A)
\le
\mathsf{Adv}^{\mathrm{prf}}_{F}(B)
+
\frac{1}{|\mathcal T|}.
}
\]
In particular, if \(\mathcal T=\{0,1\}^n\), then
\[
\mathsf{Adv}^{\mathrm{suf\text{-}cma}}_{\mathsf{MAC}}(A)
\le
\mathsf{Adv}^{\mathrm{prf}}_{F}(B)
+
2^{-n}.
\]

Thus, assuming \(F\) is a secure PRF, the constructed deterministic PRF-based MAC is strongly unforgeable under chosen-message attack without a verification oracle.
