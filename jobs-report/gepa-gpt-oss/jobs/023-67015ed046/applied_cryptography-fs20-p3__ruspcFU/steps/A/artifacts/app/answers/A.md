# Problem 3 – Question A

**Public‑key encryption (PKE) scheme** – a triple of probabilistic polynomial‑time algorithms \((\textsf{KGen},\textsf{Enc},\textsf{Dec})\):

1. **Key Generation – `KGen`**
   - Input: a security parameter \(\lambda\) (usually the length of the RSA modulus in bits).
   - Output: a pair \((\mathsf{pk},\mathsf{sk})\) where
     * \(\mathsf{pk}\) is the *public key* that may be distributed to anyone, and
     * \(\mathsf{sk}\) is the *secret (private) key* kept by the owner.
   - For RSA, `KGen` chooses two large safe primes \(p,q\), computes \(N=pq\) and \(\phi(N)=(p-1)(q-1)\), selects an encryption exponent \(e\) with \(\gcd(e,\phi(N))=1\), and derives the decryption exponent \(d\) such that \(ed \equiv 1 \pmod{\phi(N)}\).  The public key is \((N,e)\) and the secret key is \(d\) (often together with \(p,q\) for efficiency).

2. **Encryption – `Enc`**
   - Input: the public key \(\mathsf{pk}\) and a message \(m\) taken from the message space \(\mathcal{M}\) (for RSA, \(\mathcal{M}=\mathbb{Z}_N^{*}\) or a padded representation of a bit string).
   - Output: a ciphertext \(c\).
   - The algorithm is probabilistic: it may use randomness \(r\) (e.g., OAEP padding) so that encrypting the same \(m\) twice yields unrelated ciphertexts.  In the textbook RSA variant, \(c = m^{e} \bmod N\); with secure padding the computation is performed on the padded value.

3. **Decryption – `Dec`**
   - Input: the secret key \(\mathsf{sk}\) and a ciphertext \(c\).
   - Output: a message \(m'\) (or a failure symbol \(\bot\) if the ciphertext is malformed).
   - For RSA, \(m' = c^{d} \bmod N\).  When padding is used, the algorithm also removes the padding and checks its integrity; if the check fails it outputs \(\bot\).

### Correctness of a PKE scheme
The scheme is **correct** if, for every security parameter \(\lambda\) and for every message \(m\) in the allowed message space, a ciphertext produced by `Enc` with the public key can be decrypted with the corresponding secret key to recover the original message with (essentially) probability 1:

\[
\Pr\big[\textsf{Dec}(\mathsf{sk},\;\textsf{Enc}(\mathsf{pk}, m)) = m\big] \ge 1 - \textsf{negl}(\lambda).
\]

* The probability is taken over the randomness used by `KGen` and `Enc` (and, if applicable, any randomness in `Dec`).
* \(\textsf{negl}(\lambda)\) denotes a negligible function in the security parameter; in practice this means the failure probability is smaller than any inverse polynomial in \(\lambda\).
* For textbook RSA without padding the equality holds exactly (probability 1) because modular exponentiation is deterministic and the mathematical relation \( (m^{e})^{d} \equiv m \pmod N\) holds for all \(m \in \mathbb{Z}_N^{*}\).
* When randomized padding is employed, correctness additionally requires that the padding scheme be invertible and that the decryption algorithm reject only malformed ciphertexts, so the success probability remains overwhelming.

Thus, correctness guarantees that honest execution of the three algorithms implements a well‑behaved public‑key encryption primitive: anyone can encrypt with the public key, and only the holder of the matching secret key can recover the original plaintext.
