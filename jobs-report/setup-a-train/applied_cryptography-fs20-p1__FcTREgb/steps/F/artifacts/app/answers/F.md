Let
\[
\operatorname{Tag}(K_1,K_2,N,M)=F(K_1,N)+H(K_2,M).
\]
We consider a nonce-respecting adversary: it may query the Tag oracle on pairs \((N_i,M_i)\) with distinct nonces \(N_i\), and finally outputs a fresh forgery \((N^*,M^*,T^*)\).

First replace \(F(K_1,\cdot)\) by a truly random function \(R(\cdot)\). This costs at most the PRF advantage of a suitable adversary. Then the values \(R(N_i)\) are independent and uniform over \(\mathcal T\), so each observed tag
\[
T_i=R(N_i)+H(K_2,M_i)
\]
is a uniformly random element of \(\mathcal T\), independent of \(H(K_2,M_i)\). Hence the Tag answers do not leak information about \(K_2\) or about the hash values.

### Case i: \(N^*\) was not used in any Tag query

Then \(R(N^*)\) is fresh and uniform, independent of the adversary’s view. For any fixed message \(M^*\),
\[
T^*=R(N^*)+H(K_2,M^*)
\]
is uniformly distributed over \(\mathcal T\). Therefore the probability that the adversary guesses a valid tag is at most
\[
\frac{1}{|\mathcal T|}.
\]
Intuitively, the fresh nonce gives a fresh one-time pad that completely masks the hash value.

### Case ii: \(N^*\) was previously used in a Tag query

Since the adversary is nonce-respecting, there is at most one previous query with nonce \(N^*\), say \((N^*,M_j)\), which received tag
\[
T_j=F(K_1,N^*)+H(K_2,M_j).
\]
For a forgery with the same nonce, the \(F(K_1,N^*)\) term cancels:
\[
T^*-T_j
=
H(K_2,M^*)-H(K_2,M_j).
\]
If \(M^*=M_j\), then correctness and determinism force \(T^*=T_j\), so this is not a fresh forgery. Thus the interesting case is \(M^*\neq M_j\). The adversary must predict the difference
\[
H(K_2,M^*)-H(K_2,M_j).
\]
But \(H\) is an \(\epsilon\)-DUHF, so for every \(\delta\in\mathcal T\),
\[
\Pr_{K_2}\bigl[H(K_2,M^*)-H(K_2,M_j)=\delta\bigr]\le \epsilon.
\]
Since the earlier Tag answers do not reveal \(K_2\) (they are masked by the random \(R(N_i)\) values), the adversary cannot predict this difference with probability larger than about \(\epsilon\). Taking a union bound over the at most \(q\) previously queried nonces gives at most \(q\epsilon\) for this case.

Combining the two cases, the MAC is secure as long as \(F\) is a secure PRF, \(|\mathcal T|\) is large, and \(\epsilon\) is small. A typical bound is
\[
\operatorname{Adv}^{\mathrm{suf\text{-}cma}}_{\mathrm{MAC}}(A)
\le
\operatorname{Adv}^{\mathrm{prf}}_F(B)
+
\frac{1}{|\mathcal T|}
+
q\epsilon,
\]
which is negligible for a secure PRF, a large tag space, and a suitable \(\epsilon\)-DUHF.
