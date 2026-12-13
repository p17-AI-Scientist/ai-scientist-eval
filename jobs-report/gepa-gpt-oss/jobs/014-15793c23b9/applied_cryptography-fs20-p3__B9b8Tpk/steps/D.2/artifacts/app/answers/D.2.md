# Problem 3 – Question D.2 (2 points)

**Relationship between RSA security and the integer factorisation problem**

The textbook RSA encryption scheme is defined by a modulus \(N = p\,q\) where \(p\) and \(q\) are distinct large primes.  The public key is \((N, e)\) and the private key is the decryption exponent \(d\) satisfying
\[ e\,d \equiv 1 \pmod{\varphi(N)} ,\qquad \varphi(N) = (p-1)(q-1). \]

The *security* claim for RSA (in its basic, textbook form) is that an adversary who is given only the public key \((N, e)\) and a ciphertext \(C = M^{e}\bmod N\) cannot recover the plaintext \(M\) with any non‑negligible advantage.  The standard reduction shows that **breaking RSA (i.e., computing \(M\) from \(C\) and \((N,e)\)) is at least as hard as factoring \(N\) into its prime components**.  The relationship can be described in two directions.

---
### 1. From a factorisation algorithm to an RSA‑breaker (forward reduction)
Assume we have an algorithm \(\mathcal{F}\) that, on input \(N\), outputs its prime factors \(p\) and \(q\) with overwhelming probability.  Using \(\mathcal{F}\) we can compute the private exponent \(d\) as follows:
1. Run \(\mathcal{F}(N)\) to obtain \(p, q\).
2. Compute \(\varphi(N) = (p-1)(q-1)\).
3. Compute the modular inverse \(d = e^{-1} \bmod \varphi(N)\).
4. Decrypt any ciphertext \(C\) by calculating \(M = C^{d} \bmod N\).
Thus a polynomial‑time factorisation algorithm immediately yields a polynomial‑time adversary that breaks RSA.  Consequently, if factoring is easy, RSA cannot be secure.

---
### 2. From an RSA‑breaker to a factorisation algorithm (converse reduction)
The converse direction is more delicate.  The most common statement is:
> **If there exists a probabilistic polynomial‑time algorithm that, given \((N,e)\) and a random ciphertext \(C\), recovers the corresponding plaintext \(M\) with non‑negligible probability, then there exists a probabilistic polynomial‑time algorithm that factors \(N\).**
The reduction works by using the RSA‑breaker as a *decryption oracle* on carefully chosen ciphertexts.  One classic construction (the *Rabin‑Shamir* reduction) proceeds as follows:
1. Choose a random \(x \in \mathbb{Z}_N^{*}\) and compute \(C = x^{e}\bmod N\).
2. Feed \(C\) to the RSA‑breaker, obtaining a purported plaintext \(M = \mathcal{A}(C)\).
3. With high probability \(M\) equals \(x\) (or \(x\) multiplied by a known factor).  By repeating the process with different random \(x\) and checking the relation \(M^{e} \equiv C\), one can obtain two distinct values \(x_{1}, x_{2}\) such that \(x_{1} \equiv \pm x_{2}\pmod p\) but not modulo \(q\) (or vice‑versa).  Computing \(\gcd(x_{1} - x_{2}, N)\) yields a non‑trivial factor of \(N\).
Because the reduction runs in polynomial time and only requires the RSA‑breaker as a subroutine, the existence of a successful IND‑CCA or even IND‑CPA adversary against textbook RSA would imply a polynomial‑time factoring algorithm.

---
### 3. Security implication
Putting the two directions together we obtain the following equivalence (up to polynomial‑time reductions):
\[ \text{RSA is breakable } \Longleftrightarrow \text{ factoring } N \text{ is easy. } \]
In practice this is interpreted as:
* **Assumption.** Factoring a random RSA modulus of size 2048 bits (or larger) is computationally infeasible for any polynomial‑time adversary.
* **Consequences.** Under this assumption the private key \(d\) remains hidden, and consequently the encryption operation \(M \mapsto M^{e} \bmod N\) is one‑way.  Hence an adversary cannot recover plaintexts from ciphertexts, nor compute \(d\) to forge signatures.

If a breakthrough algorithm were discovered that factors large semiprimes efficiently, the security of all RSA‑based schemes that rely solely on the hardness of the integer factorisation problem would collapse.  Conversely, the lack of such an algorithm is the foundational hardness assumption underlying RSA.

---
**In summary**, the security of the textbook RSA scheme is tightly linked to the integer factorisation problem: a polynomial‑time algorithm for factoring the modulus \(N\) directly yields the private key and breaks RSA, and any algorithm that can break RSA with non‑negligible advantage can be turned (via a standard reduction) into a polynomial‑time factoriser.  Therefore RSA is considered secure *as long as* factoring large semiprime integers remains computationally hard.