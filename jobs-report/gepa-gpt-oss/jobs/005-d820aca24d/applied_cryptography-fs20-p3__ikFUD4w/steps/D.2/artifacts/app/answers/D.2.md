# Question D.2 – Relationship Between RSA Security and Integer Factorisation

The textbook RSA scheme is defined by a modulus \(N = p q\) where \(p\) and \(q\) are distinct large primes.  The public key is \((N, e)\) and the private key is the exponent \(d\) satisfying
\[
 e d \equiv 1 \pmod{\phi(N)} \qquad \text{with } \phi(N) = (p-1)(q-1).
\]
Security of RSA is usually expressed as the difficulty of **recovering the private key** (or equivalently, decrypting a ciphertext) given only the public key.  This difficulty is tightly linked to the **integer factorisation problem** (IFP): given \(N\), compute its prime factors \(p\) and \(q\).  We discuss both directions of the reduction.

---

## 1. From factorisation to breaking RSA (forward reduction)

Assume we have an algorithm \(\mathcal{F}\) that, on input \(N\), outputs its prime factors \(p\) and \(q\).  Using \(\mathcal{F}\) we can efficiently compute the private exponent \(d\) and therefore decrypt any RSA ciphertext:

1. Run \(\mathcal{F}(N)\) to obtain \(p\) and \(q\).
2. Compute \(\phi(N) = (p-1)(q-1)\).
3. Given the public exponent \(e\), compute the modular inverse \(d = e^{-1} \bmod \phi(N)\) using the extended Euclidean algorithm (polynomial time).
4. Decrypt a ciphertext \(C\) by evaluating \(M = C^{d} \bmod N\).

All steps are polynomial in \(\log N\).  Hence **if integer factorisation were easy, RSA decryption would be easy**, contradicting the claim that RSA is secure.  Therefore the security of RSA *implies* that factoring \(N\) must be hard.

---

## 2. From breaking RSA to factorisation (converse reduction)

Conversely, suppose there exists a probabilistic polynomial‑time adversary \(\mathcal{A}\) that can break RSA in a standard sense (e.g., given a ciphertext \(C\) it can recover the corresponding plaintext \(M\), or it can compute the private exponent \(d\)).  From such an adversary we can build an algorithm \(\mathcal{G}\) that factors \(N\).  A classic reduction proceeds as follows (the *RSA‑to‑Factoring* reduction):

1. Choose a random integer \(x \in \{2,\dots,N-1\}\) and compute the ciphertext \(C = x^{e} \bmod N\).  Because RSA encryption is a permutation on the multiplicative group \(\mathbb{Z}_N^{*}\), the only two plaintexts that map to \(C\) are \(x\) and \(N - x\) (they are distinct unless \(x \equiv -x \pmod N\), which occurs with probability negligible for large \(N\)).
2. Feed \(C\) to the adversary \(\mathcal{A}\).  The adversary returns a plaintext \(M\) such that \(M^{e} \equiv C \pmod N\).
3. If \(M \neq x\) then we have discovered the other root \(M = N - x\).  Compute \(g = \gcd(x - M, N)\).  Since \(x\) and \(M\) differ by a multiple of one of the prime factors, the greatest common divisor will be a non‑trivial factor of \(N\) with probability at least 1/2.
4. Output \(g\) as a factor; the complementary factor is \(N/g\).

The reduction runs in polynomial time and succeeds with non‑negligible probability whenever \(\mathcal{A}\) succeeds with non‑negligible advantage.  Therefore **the ability to break RSA implies an ability to factor \(N\)**.

---

## 3. Implications for security assessments

- **Equivalence (up to polynomial‑time reductions):**  RSA security and integer factorisation are polynomial‑time equivalent under the standard hardness assumptions.  In practice, we rely on the widely believed conjecture that factoring a 2048‑bit RSA modulus is computationally infeasible for any known algorithm running on realistic hardware.
- **Parameter selection:**  To achieve a desired security level we choose the modulus size so that the best known factoring algorithms (the General Number Field Sieve) would require more work than the acceptable security budget.  For example, a 2048‑bit modulus currently corresponds to roughly 112 bits of security.
- **Caveats:**  The reductions described above refer to the *textbook* RSA scheme without padding.  When proper padding (e.g., RSA‑OAEP) is added, the relationship still holds: breaking the padded scheme also yields a way to factor \(N\) (or compute \(d\)), because the padding does not change the underlying mathematical problem.

---

### Summary
The security of the textbook RSA encryption scheme is fundamentally tied to the hardness of the integer factorisation problem.  If an attacker could factor the modulus \(N\), they could compute the private exponent \(d\) and decrypt any ciphertext.  Conversely, any algorithm that can recover plaintexts or the private key from the public key can be turned into a factoring algorithm.  Consequently, RSA is considered secure **as long as** factoring sufficiently large RSA moduli remains computationally infeasible.