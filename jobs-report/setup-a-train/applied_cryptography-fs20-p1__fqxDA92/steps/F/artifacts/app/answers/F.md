Consider a nonce-respecting adversary. The tag for a nonce \(N\) and message \(M\) is
\[
T=F(K_1,N)+H(K_2,M).
\]
The security intuition is obtained by first replacing \(F(K_1,\cdot)\) by a truly random function \(R(\cdot)\). Since the adversary uses each nonce at most once, each value \(R(N)\) used in a tag query is independent and uniform. Hence each returned tag
\[
T_i=R(N_i)+H(K_2,M_i)
\]
is uniformly random and independent of \(H(K_2,\cdot)\) and of the other tags. Thus the random-function version perfectly hides the hash values. The PRF security of \(F\) implies that the real MAC is computationally indistinguishable from this random-function version.

There are two cases for a forgery \((N^*,M^*,T^*)\).

### Case i: \(N^*\) was not used in any tag query

Then \(R(N^*)\) is a fresh uniform value that the adversary has never seen. For verification to succeed we need
\[
T^*=R(N^*)+H(K_2,M^*).
\]
For any fixed view of the adversary, the right-hand side is uniform because of the fresh random \(R(N^*)\). Therefore the probability that the adversary’s chosen \(T^*\) equals this value is at most
\[
\frac{1}{|\mathcal T|},
\]
apart from the negligible PRF distinguishing advantage. Intuitively, a forgery under a new nonce requires guessing a fresh one-time-pad value \(R(N^*)\).

### Case ii: \(N^*\) was already used in a tag query

Because the adversary is nonce-respecting, there is at most one earlier query with nonce \(N^*\). Suppose that query was \((N^*,M_i,T_i)\), so
\[
T_i=F(K_1,N^*)+H(K_2,M_i).
\]
For a strong forgery, the output triple must be new. If \(M^*=M_i\), then the deterministic tag is uniquely \(T_i\): either \(T^*=T_i\), in which case the triple is not new, or \(T^*\neq T_i\), in which case verification fails. Hence a successful strong forgery under a reused nonce must have \(M^*\neq M_i\).

For such a forgery to verify, we would need
\[
T^*=F(K_1,N^*)+H(K_2,M^*).
\]
Subtracting the previous tag equation gives
\[
T^*-T_i
=
H(K_2,M^*)-H(K_2,M_i).
\]
The common PRF term \(F(K_1,N^*)\) cancels. Thus, to forge under the old nonce, the adversary must correctly predict the hash difference
\[
H(K_2,M^*)-H(K_2,M_i).
\]
Since \(H\) is an \(\epsilon\)-DUHF, for any distinct \(M_i,M^*\) and any target difference \(\delta\),
\[
\Pr_{K_2}\!\left[H(K_2,M^*)-H(K_2,M_i)=\delta\right]\le \epsilon.
\]
Therefore the probability of producing a valid new tag under a previously used nonce is at most essentially \(\epsilon\), up to the negligible PRF distinguishing advantage.

In summary, a forgery with a fresh nonce is prevented by the PRF masking with a fresh random \(F(K_1,N^*)\), while a forgery with a reused nonce is prevented by the \(\epsilon\)-DUHF property after the common PRF value cancels out. Thus the Carter–Wegman construction is a secure nonce-based MAC when \(F\) is a secure PRF and \(H\) is an \(\epsilon\)-DUHF.
