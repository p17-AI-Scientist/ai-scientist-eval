# Problem D.2 – Relationship between RSA Security and the Integer Factorisation Problem

**Statement**

The security of the textbook RSA encryption scheme rests on the difficulty of recovering the private key \((N,d)\) from the public key \((N,e)\).  The private key is derived from the prime factorisation of the modulus \(N = pq\).  Consequently, breaking RSA (i.e., decrypting a ciphertext without knowledge of \(d\) or forging a valid ciphertext) is at least as hard as the *integer factorisation problem* (IFP): given a composite integer \(N\), find its non‑trivial prime factors \(p\) and \(q\).

---

### How a factorisation yields the private key

1. **Public parameters** – The public key consists of \(N \in \mathbb{N}\) and an exponent \(e\) with \(\gcd(e,\varphi(N)) = 1\), where \(\varphi(N) = (p-1)(q-1)\).
2. **Factorisation step** – If an adversary can factor \(N\) into its two primes \(p\) and \(q\), they can compute \(\varphi(N) = (p-1)(q-1)\).
3. **Computing the secret exponent** – Knowing \(\varphi(N)\) the adversary can compute the modular inverse of \(e\) modulo \(\varphi(N)\):
   \[ d \equiv e^{-1} \pmod{\varphi(N)}. \]
   This yields the exact decryption exponent used by the legitimate holder of the private key.
4. **Decrypting any ciphertext** – With \(d\) the adversary can apply the RSA decryption algorithm \(M = C^{d}\bmod N\) for any intercepted ciphertext \(C\).

Thus a polynomial‑time factorisation algorithm directly gives a polynomial‑time algorithm for breaking RSA.

---

### Reduction in the opposite direction (security ⇒ factorisation)

The converse reduction—showing that breaking RSA necessarily yields a factorisation algorithm—is more subtle.  For the textbook RSA scheme, under the *standard model* and assuming the public exponent \(e\) is small (e.g., 65537) and the messages are uniformly random, one can prove the following implication:

> If there exists a probabilistic polynomial‑time adversary \(\mathcal{A}\) that, given \((N,e)\), can compute the plaintext of a randomly chosen ciphertext with non‑negligible advantage, then there exists a probabilistic polynomial‑time algorithm that factorises \(N\) with comparable probability.

The reduction typically works by using \(\mathcal{A}\) as a *decrypting oracle* on carefully crafted ciphertexts that encode information about \(p\) or \(q\).  For instance, the classic *Euclidean‑gcd* technique: choose a random \(x\) and compute \(C = x^{e} \bmod N\).  If an oracle returns the corresponding plaintext \(M = x\), then the adversary can compute \(\gcd(x^{e} - C, N)\) to obtain a non‑trivial factor.  More elaborate reductions (e.g., using the *RSA‑padding oracle* or the *Coppersmith* method) show that any algorithm that inverts RSA on a noticeable fraction of inputs leads to an algorithm that recovers a factor of \(N\).

Therefore, under widely accepted hardness assumptions, the *computational indistinguishability* of RSA ciphertexts (IND‑CPA/IND‑CCA) is equivalent to the hardness of factoring.

---

### Practical implications

* **Key size selection** – The security parameter \(\lambda\) is typically the bit‑length of \(N\).  To keep the factorisation problem intractable for the best known algorithms (e.g., the General Number Field Sieve), modern standards require \(|N| \ge 2048\) bits for long‑term security.
* **Assumption hierarchy** – Factoring is believed to be a strictly harder problem than the RSA problem (recovering \(M\) from \((C,N,e)\) without factoring).  Consequently, many proofs treat RSA security *relative* to factoring: they prove that an RSA‑based scheme is *as hard as* factoring, which is a conservative assumption.
* **Quantum considerations** – Shor's algorithm can factor integers in polynomial time on a quantum computer, breaking the factoring assumption and therefore RSA.  This highlights that RSA's security is tightly coupled to the classical hardness of integer factorisation.

---

**In summary**, RSA’s confidentiality relies on the infeasibility of factoring the modulus \(N\).  Knowing the factorisation yields the private exponent \(d\) and instantly breaks the scheme, while any algorithm that can break RSA can be transformed (via a reduction) into a factorisation algorithm.  Hence the security of textbook RSA is *equivalent* to the hardness of the integer factorisation problem under standard cryptographic assumptions.
