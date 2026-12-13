# Problem 3D.2 — Relationship Between RSA Security and Integer Factorization

## 1. The Two Core Computational Problems

To understand the security relationship, we must distinguish two problems:

### 1.1 The Integer Factorization Problem

**Given:** A composite integer $N = pq$, where $p$ and $q$ are large unknown primes of roughly equal bit length.

**Goal:** Recover the prime factors $p$ and $q$.

The best known classical algorithm (the General Number Field Sieve) runs in sub-exponential time:

$$
L_N\left[\tfrac{1}{3}, \sqrt[3]{64/9}\right] \;=\; \exp\left( \left( \sqrt[3]{\tfrac{64}{9}} + o(1) \right) (\ln N)^{1/3} (\ln \ln N)^{2/3} \right).
$$

No polynomial-time algorithm is known for factorization, and it is widely believed to be intractable for sufficiently large $N$ (e.g., $N$ with 2048 or more bits).

### 1.2 The RSA Problem

**Given:** A public key $(N, e)$ and a ciphertext $C \equiv M^e \pmod{N}$, where $M$ is unknown.

**Goal:** Recover the plaintext $M$ (equivalently, compute the $e$-th root of $C$ modulo $N$).

This is the **RSA problem**. The security of textbook RSA hinges on the assumption that this problem is computationally infeasible for appropriate choices of $N$ and $e$.

## 2. Factoring Implies Breaking RSA (Known Reduction)

There is a **proven** relationship: if one can efficiently factor $N$, one can efficiently break RSA. The reduction is straightforward and constructive:

1. **Given** the public key $(N, e)$ and the ability to factor $N$.
2. **Factor** $N$ to obtain $p$ and $q$.
3. **Compute** Euler's totient $\phi(N) = (p - 1)(q - 1)$.
4. **Compute** the private exponent $d \equiv e^{-1} \pmod{\phi(N)}$ using the extended Euclidean algorithm.
5. **Decrypt** any ciphertext $C$ by computing $M = C^d \bmod N$.

This reduction shows that the **factoring problem is at least as hard as the RSA problem**, or equivalently, the **RSA problem is no harder than factoring**:

$$
\text{Factoring } \leq_{P}^{\text{red}} \text{ RSA Problem}.
$$

If integer factorization can be solved in polynomial time (e.g., by a future quantum algorithm such as Shor's algorithm), then RSA can be broken in polynomial time as well.

## 3. The Converse Is Not Known

The **reverse direction**—that breaking RSA implies factoring $N$—is **not known to be true** in general. That is, we do **not** have a proof that:

$$
\text{RSA Problem} \leq_{P}^{\text{red}} \text{ Factoring}.
$$

It is *conceivable* that there exists an efficient algorithm to compute $e$-th roots modulo $N$ (or to recover the plaintext from a ciphertext) that does **not** reveal the factorization of $N$. No such algorithm is known, but no reduction ruling it out exists either.

In complexity-theoretic terms, the RSA problem is in **TFNP** (total function NP), but it has not been shown to be **Turing-equivalent** to integer factorization. It is a major open problem in cryptography whether the RSA problem is of **equivalent hardness** to factoring.

### Partial Results

- **Rabin (1979)** proved that for the special case $e = 2$, the RSA problem is **Turing-equivalent** to factoring: there exists a polynomial-time reduction in both directions. Computing square roots modulo a composite $N = pq$ is equivalent to factoring $N$.
- For general (arbitrary) $e$, no such equivalence has been established. However, empirical evidence and extensive cryptanalysis over decades have found no distinguishable weakness, supporting the **RSA assumption** (that the RSA problem is hard for all suitable $e$).

## 4. Additional Security Concerns Beyond Factoring

Even if integer factorization remains hard, textbook RSA has several additional vulnerabilities that are **unrelated to factorization**:

### 4.1 Deterministic Encryption (Already Covered in Part C)

Textbook RSA encryption is deterministic, which trivially breaks semantic security and IND-CPA security as described in Part C. This is a fundamental flaw independent of factoring.

### 4.2 Homomorphic/Malleable Properties

The multiplicative homomorphism $C_1 \cdot C_2 \equiv (M_1 \cdot M_2)^e \pmod{N}$ allows an adversary to craft related ciphertexts, enabling chosen-ciphertext attacks (see Part B). This is independent of factorization.

### 4.3 Small-Exponent and Small-Message Attacks

- **Hastad's broadcast attack**: If the same message is encrypted under the same small exponent $e$ (e.g., $e = 3$) across $e$ or more different recipients, the plaintext can be recovered via the Chinese Remainder Theorem **without factoring $N$**.
- **Coppersmith's attack**: If the plaintext $M$ is small relative to $N$ (specifically, $M < N^{1/e}$), then $C = M^e \bmod N = M^e$ as an integer, and $M$ can be recovered by taking the ordinary real $e$-th root of $C$ **without factoring**.

### 4.4 Side-Channel and Implementation Attacks

Timing attacks, power analysis, fault injection attacks, and padding oracle attacks (e.g., Bleichenbacher's attack) can break RSA implementations without any progress on the mathematical hard problems. These are engineering failures, not failures of the underlying number-theoretic assumption.

## 5. Summary

| Direction | Status |
|-----------|--------|
| Factoring $\Rightarrow$ break RSA | **Proven** (constructive reduction) |
| Break RSA $\Rightarrow$ factor $N$ | **Not known** for general $e$; true for $e = 2$ (Rabin) |
| Textbook RSA is semantically secure | **False** regardless of factorization hardness |
| Textbook RSA is IND-CCA secure | **False** regardless of factorization hardness |

**Conclusion:** The security of textbook RSA *depends* on the hardness of integer factorization (since factoring trivially breaks it), but factoring is not the *only* threat. Textbook RSA as defined is fundamentally insecure due to determinism and malleability, even assuming factoring is intractable. In practice, RSA is always used with proper padding (e.g., RSA-OAEP for encryption) to achieve IND-CCA security, and security is then believed to rest on the RSA assumption (hardness of the RSA problem), which is in turn supported by its equivalence to facturing in the best known cases and the absence of any known attacks independent of facturing for large $e$.
