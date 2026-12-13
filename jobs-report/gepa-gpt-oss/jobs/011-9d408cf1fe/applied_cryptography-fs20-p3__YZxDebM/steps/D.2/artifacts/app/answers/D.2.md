# Problem D – Question D.2

**Relationship between RSA security and the integer factorisation problem**

The textbook RSA scheme is defined by a public modulus \(N = p q\) where \(p\) and \(q\) are large, distinct prime numbers.  The public exponent \(e\) and the private exponent \(d\) satisfy

\[ e d \equiv 1 \pmod{\phi(N)} ,\qquad \phi(N) = (p-1)(q-1).\]

Security of RSA is usually expressed as the difficulty of the **RSA problem**: given \((N,e,C)\) with \(C = M^{e} \bmod N\), compute the plaintext \(M\).  The best known generic attacks (e.g., exhaustive search, lattice attacks on poorly padded messages) run in exponential time, whereas the most successful known method for solving the RSA problem when the public exponent is small is to factor \(N\) and then derive \(d\) via the relation above.

### Reduction from RSA breaking to integer factorisation
Assume there exists a probabilistic polynomial‑time adversary \(\mathcal{A}\) that, on input a public key \((N,e)\) and a ciphertext \(C\), outputs the correct plaintext \(M\) with non‑negligible advantage.  From \(\mathcal{A}\) we can construct a polynomial‑time algorithm \(\mathcal{F}\) that factors \(N\):

1. **Choose a random message** \(M\) in \(\{0,\dots,N-1\}\) and compute its encryption \(C = M^{e} \bmod N\).
2. **Feed** \((N,e,C)\) to \(\mathcal{A}\).  With non‑negligible probability \(\mathcal{A}\) returns \(M\).
3. **Recover \(\phi(N)\)**: from the known pair \((M,C)\) we have
   \[ M^{e} \equiv C \pmod N. \]
   Since we now know both \(M\) and \(C\), we can compute
   \[ g = \gcd(M^{e} - C, N). \]
   If \(M\) is not a multiple of \(p\) or \(q\) (which occurs with overwhelming probability), then \(g\) equals one of the primes \(p\) or \(q\).  This yields a non‑trivial factor of \(N\).
4. **Output the factor** and obtain the other by division.

Because each step runs in polynomial time, a successful RSA‑breaker yields a polynomial‑time factorisation algorithm.  Consequently, **if integer factorisation is hard (i.e., no PPT algorithm can factor a random RSA modulus with non‑negligible probability), then RSA is hard**: any PPT adversary breaking RSA would contradict the assumed hardness of factorisation.

### Converse direction (factorisation ⇒ RSA breaking)
If an algorithm can factor \(N\) into \(p\) and \(q\), it can compute \(\phi(N)\) and then the private exponent \(d = e^{-1} \bmod \phi(N)\).  Knowing \(d\) allows decryption of any ciphertext via \(M = C^{d} \bmod N\).  Hence **factoring directly solves the RSA problem**.

### Security implication
The prevailing belief in cryptography is that **integer factorisation is computationally infeasible for sufficiently large, properly generated RSA moduli** (e.g., 2048‑bit).  Under this assumption the RSA encryption scheme is *IND‑CPA* and, with appropriate padding (e.g., OAEP), *IND‑CCA* secure.  The security reduction shows that breaking RSA (even only recovering a single plaintext) would give an efficient factorisation algorithm, contradicting the hardness assumption.  Therefore the security of RSA is *tightly linked* to the difficulty of the integer factorisation problem.

---

*The answer outlines the reduction from an RSA‑breaker to a factorisation algorithm, the converse reduction, and the consequent security implication.*