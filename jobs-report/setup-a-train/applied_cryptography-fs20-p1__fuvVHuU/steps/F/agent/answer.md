# Problem 1F: Security intuition for the Carter–Wegman nonce-based MAC

The scheme has
\[
\mathsf{Tag}\bigl((K_1,K_2),N,M\bigr)
=
F(K_1,N)+H(K_2,M),
\]
where \(F\) is a PRF and \(H\) is an \(\epsilon\)-DUHF. We consider a nonce-respecting adversary: it never asks the tagging oracle for two different messages under the same nonce.

Suppose the adversary outputs a forgery \((N^*,M^*,T^*)\).

## Case i: \(N^*\) was not used in any tag-oracle query

Because \(N^*\) is a fresh nonce, the value \(F(K_1,N^*)\) has never been revealed. Since \(F\) is a PRF, this value is computationally indistinguishable from a uniformly random, independent group element \(\rho\in\mathcal T\). Thus, from the adversary’s point of view, the correct tag for \((N^*,M^*)\) is
\[
\rho+H(K_2,M^*),
\]
which is uniformly distributed in \(\mathcal T\), independently of \(H(K_2,M^*)\). Therefore the adversary can guess the exact correct tag with probability at most approximately
\[
\frac{1}{|\mathcal T|},
\]
up to the PRF advantage of distinguishing \(F(K_1,\cdot)\) from a truly random function. So a forgery on a fresh nonce is prevented by the PRF security of \(F\).

## Case ii: \(N^*\) was used in a previous tag-oracle query

Since the adversary is nonce-respecting, the nonce \(N^*\) was used in exactly one earlier query, say for message \(M\). The adversary received
\[
T
=
F(K_1,N^*)+H(K_2,M).
\]
To forge on the same nonce with a different message \(M^*\neq M\), the adversary must output \(T^*\) satisfying
\[
T^*
=
F(K_1,N^*)+H(K_2,M^*).
\]
Subtracting the known tag \(T\), this is equivalent to
\[
T^*-T
=
H(K_2,M^*)-H(K_2,M).
\]
The PRF term \(F(K_1,N^*)\) cancels. Thus the forgery succeeds exactly when the adversary guesses the difference
\[
H(K_2,M^*)-H(K_2,M).
\]
By the \(\epsilon\)-DUHF property, for any fixed nonzero target difference \(\delta\), the probability over the random key \(K_2\) that
\[
H(K_2,M^*)-H(K_2,M)=\delta
\]
is at most \(\epsilon\). Equivalently, the observed tag \(T\) masks \(H(K_2,M)\) with the pseudorandom one-time value \(F(K_1,N^*)\), so it gives no useful information about \(K_2\) or about the hash difference; under an ideal random \(F\), the transcript is independent of \(K_2\). Hence the adversary can succeed in this case with probability at most about \(\epsilon\), plus the PRF distinguishing advantage.

If \(M^*=M\) and \(T^*\neq T\), verification fails because the tag is deterministic; and if \(T^*=T\), the triple was already obtained from the oracle and hence is not a valid strong forgery.

Therefore, the MAC is strongly unforgeable with advantage bounded roughly by
\[
\mathsf{Adv}^{\mathrm{prf}}_F(B)+\max\left\{\frac{1}{|\mathcal T|},\epsilon\right\}.
\]
Intuitively, a fresh nonce is protected by the PRF pad, while a reused nonce is protected because any change of message requires predicting an \(\epsilon\)-DUHF difference after the PRF pad has been canceled.
