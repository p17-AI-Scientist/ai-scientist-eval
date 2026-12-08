# Question C

A public-key encryption scheme with deterministic encryption cannot be IND-CCA secure. In fact, it cannot even be IND-CPA secure.

Suppose \(\mathsf{Enc}\) is deterministic. In the IND-CCA game, the adversary receives the public key \(pk\), chooses two distinct messages \(m_0\neq m_1\) of equal length, and receives a challenge ciphertext
\[
c^*=\mathsf{Enc}(pk,m_b)
\]
for a uniformly random hidden bit \(b\in\{0,1\}\).

Because \(\mathsf{Enc}\) is deterministic and \(pk\) is public, the adversary can compute
\[
c_0=\mathsf{Enc}(pk,m_0), \qquad c_1=\mathsf{Enc}(pk,m_1)
\]
itself. Since the scheme is correct and \(m_0\neq m_1\), we must have
\[
c_0\neq c_1.
\]
Indeed, if \(c_0=c_1\), then decryption of that common ciphertext would have to output both \(m_0\) and \(m_1\), contradicting correctness.

The adversary then simply compares \(c^*\) with \(c_0\) and \(c_1\):

- if \(c^*=c_0\), output \(b'=0\);
- if \(c^*=c_1\), output \(b'=1\).

Since \(c^*\) is exactly one of \(c_0,c_1\), this guess is always correct. Thus
\[
\Pr[b'=b]=1
\]
and the IND-CCA advantage is
\[
\mathsf{Adv}^{\mathrm{ind\text{-}cca}}(\lambda)
=
2\Pr[b'=b]-1
=
1.
\]

Therefore no deterministic public-key encryption scheme can be IND-CCA secure. Randomized encryption is necessary so that the same plaintext can produce many possible ciphertexts, preventing the adversary from recomputing and recognizing the challenge ciphertext from the public key alone.
