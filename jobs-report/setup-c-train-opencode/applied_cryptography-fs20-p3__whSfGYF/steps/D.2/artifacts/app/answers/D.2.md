# Answer to Problem D.2

## Relationship between RSA security and integer factorisation

The textbook RSA scheme is based on the hardness of the **integer factorisation problem** (IFP): given a composite integer \(N = p\,q\) where \(p\) and \(q\) are unknown distinct primes, recover \(p\) and \(q\).  The security of RSA is tightly linked to the infeasibility of this problem for suitably chosen key sizes.

### 1. From the private key to the factorisation of \(N\)
The private key consists of the exponent \(d\) satisfying
\[
    e\,d \equiv 1 \pmod{\phi(N)}\quad\text{with }\phi(N) = (p-1)(q-1).
\]
If an adversary knows \(d\) (or any value that allows the computation of \(\phi(N)\)), then the factorisation of \(N\) can be recovered efficiently:

1. Compute \(k = e d - 1\).  By definition \(k = m \cdot \phi(N)\) for some integer \(m\).
2. Write \(k\) as \(2^{s} t\) with \(t\) odd.
3. Choose a random integer \(a \in \{2,\dots,N-2\}\) and compute \(g = \gcd(a^{t} - 1, N)\).
4. With non‑negligible probability \(g\) is a non‑trivial factor of \(N\) (this is the classic *RSA‑key‑recovery* routine).

Thus, knowledge of the private key directly yields a factorisation of \(N\).  Consequently, an algorithm that breaks RSA (recovers \(d\) from \((N,e)\) or decrypts arbitrary ciphertexts) can be turned into an algorithm that factors \(N\) in polynomial time.

### 2. From the factorisation of \(N\) to breaking RSA
Conversely, if an adversary can factor \(N\) into \(p\) and \(q\) then they can compute \(\phi(N) = (p-1)(q-1)\) and subsequently derive the private exponent \(d = e^{-1} \bmod \phi(N)\).  With \(d\) the adversary can decrypt any ciphertext \(C\) by computing \(C^{d} \bmod N\).

Hence, **factoring \(N\) is sufficient to break RSA**.

### 3. Formal security reduction
The above two directions give a *tight* reduction:

- **If** there exists a probabilistic polynomial‑time (PPT) adversary \(\mathcal{A}\) that defeats RSA with non‑negligible advantage (e.g., distinguishes encryptions, recovers plaintexts, or obtains \(d\)),
- **Then** we can construct a PPT algorithm \(\mathcal{B}\) that, using \(\mathcal{A}\) as a subroutine, factors any RSA modulus \(N\) of comparable size with comparable success probability.

This reduction is the standard security claim: *RSA is as hard as integer factorisation*.

### 4. Implications for parameter selection
Because the best known classical algorithms (e.g., the General Number Field Sieve) solve IFP in sub‑exponential time, RSA key sizes must be chosen large enough that factoring a random \(N\) of that size is computationally infeasible.  Current recommendations (2026) are at least 3072‑bit moduli for long‑term security; smaller keys would make factoring—and thus RSA breaking—practical.

### 5. Limitations of the reduction
The reduction shows *computational equivalence* under the assumption that the RSA instance is generated honestly (i.e., \(N = p q\) with random primes).  It does not prove that *every* attack on RSA must factor \(N\); side‑channel or padding‑oracle attacks can break RSA without factorising the modulus.  Nevertheless, in the standard model of *chosen‑plaintext* or *chosen‑ciphertext* security, factoring remains the underlying hard problem.

---
**Conclusion**
The security of the textbook RSA encryption scheme rests on the difficulty of the integer factorisation problem: factoring \(N\) yields the private key and breaks RSA, while any algorithm that breaks RSA can be transformed into a factorisation algorithm.  Therefore, RSA is considered secure only as long as factoring suitably large RSA moduli remains computationally infeasible.