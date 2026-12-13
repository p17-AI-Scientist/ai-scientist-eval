# Problem D.2 – Relationship between RSA Security and Integer Factorisation

**Statement**
The textbook RSA encryption scheme uses a modulus \(N = p\,q\) where \(p\) and \(q\) are large distinct primes.  The public key is \((N,e)\) and the private key is \(d\) such that \(e d \equiv 1 \pmod{\varphi(N)}\) with \(\varphi(N) = (p-1)(q-1)\).

**Key observation**
Knowing the factorisation of \(N\) directly yields the private key:
1. From \(p\) and \(q\) we compute \(\varphi(N) = (p-1)(q-1)\).
2. Using the public exponent \(e\) we compute the modular inverse \(d = e^{-1}\bmod \varphi(N)\).
Thus, *factoring* \(N\) is sufficient to break RSA.

---
### Reduction: Factoring ⇒ RSA breakability
If an adversary possesses an algorithm \(\mathcal{F}\) that, given \(N\), returns its prime factors \(p,q\) in polynomial time, then the adversary can construct the secret exponent \(d\) and decrypt any ciphertext \(C\) by computing \(C^{d}\bmod N\).  Consequently, the existence of an efficient factoring algorithm directly implies that RSA is insecure.

---
### Reduction: RSA breakability ⇒ Factoring (under standard assumptions)
The converse reduction is more subtle but holds for the textbook RSA scheme (without padding) under the *RSA inversion* problem:
- **RSA‐inversion problem**: Given \((N,e,C)\) with \(C = M^{e}\bmod N\), compute \(M\).
- If there exists a probabilistic polynomial‑time algorithm \(\mathcal{A}\) that solves RSA‑inversion with non‑negligible success probability, one can build a polynomial‑time factoring algorithm \(\mathcal{B}\) as follows (the classic *random‑self‑reduction*):
  1. Choose a random \(r \in \mathbb{Z}_N^{*}\) and compute \(C' = (C \cdot r^{e}) \bmod N\).
  2. Feed \(C'\) to \(\mathcal{A}\) to obtain a candidate \(M'\).
  3. Compute \(M = M' \cdot r^{-1} \bmod N\).  With probability equal to \(\mathcal{A}\)’s success probability, \(M\) equals the original plaintext.
  4. Repeating the process and using the recovered plaintexts, one can apply the Euclidean algorithm to the pair \((M^{e} - C, N)\) to obtain a non‑trivial factor of \(N\).

A more direct reduction (Bleichenbacher, 1998) shows that an adversary that can break RSA *with chosen‑ciphertext* access can compute \(\gcd(C - M^{e}, N)\) for suitably crafted ciphertexts, revealing a factor of \(N\).  Hence, *breaking RSA in the IND‑CCA sense* (or even weaker IND‑CPA) implies an algorithm for factoring, up to negligible loss in advantage.

---
### Implications for security assumptions
- **Hardness assumption**: The standard security foundation for RSA is the *Integer Factorisation Assumption* (IFA): factoring a random RSA modulus of size \(\lambda\) bits is computationally infeasible for any probabilistic polynomial‑time adversary.
- **Security equivalence**: Under the IFA, the RSA cryptosystem is believed to be semantically secure (IND‑CPA) when a randomized padding scheme such as OAEP is used.  Conversely, any proof that RSA is IND‑CCA secure without padding would imply a polynomial‑time reduction from RSA‑breaking to factoring, thereby proving the IFA.
- **Practical consequence**: Cryptographic implementations choose key lengths (e.g., 2048‑bit, 3072‑bit) that make the best known factoring algorithms (general‑number‑field‑sieve, GNFS) require super‑polynomial time, ensuring that an attacker cannot feasibly obtain \(p\) and \(q\) and thus cannot compute \(d\).

---
### Summary
1. **If you can factor \(N\)**, you can instantly compute the private exponent \(d\) and decrypt any ciphertext – RSA is broken.
2. **If you can break RSA** (recover plaintexts from ciphertexts with non‑negligible probability), standard reductions allow you to extract a non‑trivial factor of \(N\); therefore factoring is no harder than breaking RSA.
3. Consequently, the *security of textbook RSA* is **equivalent** (up to polynomial‑time reductions) to the difficulty of the integer factorisation problem.  The prevailing belief that factoring large semiprimes is hard underpins the confidence in RSA‑based encryption schemes.
