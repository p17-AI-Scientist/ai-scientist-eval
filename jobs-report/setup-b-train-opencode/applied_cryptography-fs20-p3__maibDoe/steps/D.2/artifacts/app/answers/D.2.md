# Problem D – Question 2

**Relationship between the security of textbook RSA and the integer‑factorisation problem**

---

### 1. What the security claim is
For the textbook RSA encryption scheme the public key is \((N,e)\) where \(N = p q\) is the product of two unknown distinct primes \(p\) and \(q\).  The private key is \(d\) satisfying
\[
 e d \equiv 1 \pmod{\varphi(N)} \qquad \text{with } \varphi(N) = (p-1)(q-1).
\]
Security is usually formalised as *IND‑CCA* (or at least *IND‑CPA*) security: an adversary, given only the public key, should not be able to recover any information about the plaintext from a ciphertext.

The fundamental hardness assumption underlying RSA is **the integer‑factorisation problem**:

> **Factoring Assumption.** Given a random composite integer \(N\) that is the product of two large primes of comparable size, no probabilistic polynomial‑time algorithm can output its prime factors \(p\) and \(q\) with non‑negligible probability.

If an adversary could factor \(N\) efficiently, it could compute \(\varphi(N) = (p-1)(q-1)\) and then the private exponent \(d = e^{-1} \bmod \varphi(N)\).  Possessing \(d\) trivially breaks confidentiality because the adversary can run the decryption algorithm \(M = C^{d} \bmod N\) on any ciphertext.  Hence **factorisation ⇒ breaking RSA**.

---

### 2. Reduction from RSA‑inversion to factoring
The converse direction—showing that breaking RSA (i.e., inverting the encryption function) is at least as hard as factoring—is captured by a *reduction*.  One standard proof (see e.g. Boneh–Shoup, *A Graduate Course in Applied Cryptography*) works as follows.

Assume there exists a probabilistic polynomial‑time algorithm \(\mathcal{A}\) such that, on input a public key \((N,e)\) and a randomly chosen ciphertext \(C = M^{e} \bmod N\), it returns the corresponding plaintext \(M\) with non‑negligible probability \(\epsilon\).  We construct a polynomial‑time algorithm \(\mathcal{B}\) that factors \(N\).

1. **Pick a random exponent.**  Choose a random integer \(k \in \{1,\dots,N-1\}\) and compute \(C' = k^{e} \bmod N\).  Because \(k\) is uniformly random in \(\mathbb{Z}_N^{*}\) (the algorithm can reject non‑invertible \(k\) if necessary), \(C'\) is distributed exactly like a genuine RSA ciphertext.
2. **Run the inverter.**  Feed \((N,e)\) and \(C'\) to \(\mathcal{A}\).  With probability \(\epsilon\) it returns \(k\).
3. **Recover a non‑trivial square root of 1.**  If \(\mathcal{A}\) returns \(k\), compute \(g = \gcd(k - 1, N)\).  Because \(k\) is a random element of \(\mathbb{Z}_N^{*}\), the value \(k\) is uniformly distributed among the units modulo \(N\).  With non‑negligible probability \(k \not\equiv 1 \pmod p\) and \(k \not\equiv 1 \pmod q\), while \(k \not\equiv -1 \pmod p\) and \(k \not\equiv -1 \pmod q\).  In that case \(\gcd(k-1,N)\) yields a non‑trivial factor of \(N\) (either \(p\) or \(q\)).  If the gcd equals 1 or \(N\) we repeat the whole process.
4. **Amplify.**  Repeating the above a polynomial number of times succeeds with overwhelming probability because each trial succeeds with probability at least a constant (e.g., 1/2 for well‑chosen parameters).

Thus any algorithm that inverts RSA with non‑negligible advantage can be turned into a factoring algorithm with comparable running time, establishing the reduction:
\[
 \text{RSA‑inversion} \;\leq_{P}\; \text{Factoring}.
\]
Consequently, if factoring is hard (the standard assumption), RSA inversion—and therefore IND‑CCA breaking—must also be hard.

---

### 3. Summary of the relationship
| Direction | Statement |
|-----------|-----------|
| **Factorisation → break RSA** | A factoriser yields \(p,q\), computes \(\varphi(N)\) and \(d\), and can decrypt any ciphertext. |
| **Break RSA → factorisation** | A polynomial‑time RSA inverter can be turned into a polynomial‑time factoriser (reduction shown above). |

Hence the security of textbook RSA is **exactly equivalent** (up to polynomial‑time reductions) to the difficulty of factoring the modulus \(N\).  In the literature this is often phrased as “the RSA problem is as hard as integer factorisation”, and the widely‑used hardness assumption for RSA‑based schemes is that factoring large semiprimes is computationally infeasible for polynomial‑time adversaries.

---

### 4. Practical implication
Because the security guarantee rests on the factoring assumption, choosing the key size is guided by the best known factoring algorithms (e.g., the General Number Field Sieve).  A modulus that is too small can be factored in feasible time, thereby compromising the encryption scheme.  Modern standards therefore prescribe moduli of at least 2048 bits (and increasingly 3072 or 4096 bits) to keep factoring out of reach of current technology.
