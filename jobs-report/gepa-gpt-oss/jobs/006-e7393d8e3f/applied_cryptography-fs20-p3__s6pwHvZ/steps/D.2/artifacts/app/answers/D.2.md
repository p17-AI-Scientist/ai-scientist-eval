# Problem D – Question 2

**Relationship between RSA security and the integer‑factorisation problem**

---

### 1. What the factorisation problem is

Given a modulus \(N = p\,q\) where \(p\) and \(q\) are distinct large primes (typically 1024‑2048 bits each), the *integer factorisation problem* asks to recover the pair \((p,q)\) from the knowledge of \(N\) alone.  No efficient (polynomial‑time) algorithm is known for generic \(N\) of this size on classical computers.

---

### 2. How the RSA private key is derived from the factors

The RSA private exponent \(d\) satisfies
\[ e\,d \equiv 1 \pmod{\varphi(N)} ,\qquad \varphi(N) = (p-1)(q-1).\]
Thus, once \(p\) and \(q\) are known, \(\varphi(N)\) can be computed and \(d\) is obtained as the modular inverse of \(e\) modulo \(\varphi(N)\).  Consequently, factoring \(N\) *directly yields* the secret key.

---

### 3. Reduction from factoring to breaking RSA (forward direction)

If an adversary possesses an algorithm \(\mathcal{A}\) that, given the public key \((N,e)\) and a ciphertext \(C\), can recover the corresponding plaintext \(M\) with non‑negligible probability, then \(\mathcal{A}\) can be turned into a *factorisation algorithm* as follows (the classic RSA‑inverse‑reduction):

1. Choose a random integer \(x\) with \(1 < x < N\) and compute \(y = x^{e} \bmod N\).
2. Feed the ciphertext \(y\) to \(\mathcal{A}\) and obtain a plaintext \(x'\).
3. With overwhelming probability \(x' = x\).  If the algorithm ever returns a different value, the run is discarded.
4. Using the obtained pair \((x, x')\) one can compute \(\gcd(x - x', N)\).  Because \(x^{e} \equiv y \equiv x'^{e} \pmod N\), the difference \(x - x'\) is a non‑trivial multiple of either \(p\) or \(q\).  Hence \(\gcd(x - x', N)\) yields a non‑trivial factor of \(N\).

Thus a **break of RSA (recovering plaintexts without the private key) leads to an algorithm that factors \(N\)**.  The reduction runs in polynomial time and its success probability is essentially the same as \(\mathcal{A}\)'s advantage.

---

### 4. Reduction from factoring to breaking RSA (reverse direction)

Conversely, if we are given the factorisation \((p,q)\) of \(N\), we can compute the private exponent \(d\) and subsequently decrypt any ciphertext.  Therefore the *hardness of factoring* is a *sufficient* condition for the *computational secrecy* of RSA: if factoring is infeasible, the private key cannot be derived from the public key, and no efficient decryption is possible without the key.

---

### 5. Formal security statement

A textbook RSA scheme is said to be *secure* when the following holds:
\[
\text{If an adversary can win the IND‑CCA (or even IND‑CPA) game with non‑negligible advantage, then there exists a polynomial‑time algorithm that factors } N.\]
In other words, the *indistinguishability* of RSA ciphertexts is *reducible* to the hardness of the integer‑factorisation problem.  Consequently, under the widely believed assumption that factorisation is hard for the chosen key sizes, RSA is believed to be secure.

---

### 6. Practical implications

* **Key size selection** – To obtain a desired security level (e.g., 128‑bit security) we choose \(N\) of sufficient length (currently ≥ 3072 bits) because the best known factoring algorithms (General Number Field Sieve) have sub‑exponential running time; larger moduli make factoring infeasible.
* **Algorithmic attacks** – Any breakthrough in integer factorisation (including quantum Shor’s algorithm) would immediately break RSA, regardless of padding or other engineering measures, because the private key would become trivial to compute.
* **Reduction limits** – The converse reduction (from factoring to breaking RSA) is tight: factoring gives the private key, which trivially breaks the scheme.  However, the known reductions do not prove that *factoring is necessary* for breaking RSA; there could theoretically exist exotic attacks that recover the plaintext without factoring (though none are known for the textbook scheme).

---

### 7. Summary

The security of the textbook RSA encryption scheme rests on the computational difficulty of factoring the public modulus \(N = p q\).  Factoring yields the private exponent directly, giving a complete break.  Moreover, any algorithm that can break RSA (recover plaintexts or distinguish ciphertexts) can be transformed into a factoring algorithm with comparable success probability.  Hence RSA’s security is *exactly* as strong as the hardness of the integer‑factorisation problem under the standard model.

---

*End of answer.*