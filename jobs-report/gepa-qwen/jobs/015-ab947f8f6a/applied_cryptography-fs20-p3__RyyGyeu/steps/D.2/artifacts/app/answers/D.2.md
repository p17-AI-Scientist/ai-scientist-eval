# Problem 3D.2 — Textbook RSA Security and Integer Factorisation

## The Central Relationship

The security of textbook RSA is **conditional on the hardness of the integer factorisation problem**, but the two problems are **not known to be equivalent**. There are two distinct directions to consider:

---

## 1. Factoring Breaks RSA

If an adversary can factor $N = pq$, then the security of textbook RSA is **completely destroyed**.

### Reduction

Given the factorisation of $N$, the adversary can:

1. Compute $\phi(N) = (p-1)(q-1)$.
2. Compute the decryption exponent $d \equiv e^{-1} \bmod{\phi(N)}$ using the extended Euclidean algorithm.
3. With $(N, d)$ in hand, the adversary can decrypt **any** ciphertext $C$ by computing $C^d \bmod N$, recovering the plaintext $M$.

Thus, **factoring $N$ is a sufficient condition** for breaking RSA. In complexity-theoretic terms:

\[
\text{Factoring} \;\leq_{\text{P}}\; \text{Breaking RSA},
\]

i.e., there is a polynomial-time reduction from integer factorisation to the problem of decrypting arbitrary RSA ciphertexts.

### Practical Impact

Once $N$ is factored, the adversary recovers the full secret key. Every ciphertext sent to the key owner can be decrypted, and the adversary can forge valid encryptions (since they can compute $d$ and encrypt any message). This is a total break of the scheme.

---

## 2. Is Factoring Necessary to Break RSA?

This is the critical subtlety. While factoring breaks RSA, **it is not known whether factoring is necessary**. In other words, it is **not proven** that:

\[
\text{Breaking RSA} \;\leq_{\text{P}}\; \text{Factoring}.
\]

This means two possibilities remain open:

- **Possibility A:** Factoring is the **only** known way to break RSA. Breaking RSA (even just recovering a single plaintext from a ciphertext) might be computationally as hard as factoring, even though no formal proof exists.
- **Possibility B:** There may be a **shorter cut** to breaking RSA that does not require factoring. For example, one might be able to compute $d$ directly, or recover the plaintext $M$ from $C = M^e \bmod N$, without ever knowing $p$ and $q$ individually.

### The RSA Problem vs. the Factorisation Problem

Two distinct computational problems are at play:

| Problem | Description |
|---|---|
| **Integer Factorisation** | Given $N = pq$, find $p$ and $q$. |
| **RSA Problem** | Given $N, e$ and $C = M^e \bmod N$, recover $M$. |

It is straightforward to show that the RSA problem is **polynomial-time reducible** to factoring (as shown above). The **converse** — that the RSA problem is as hard as factoring — remains an **open problem** in cryptography and complexity theory.

---

## 3. Textbook RSA Is Not Secure Even If Factoring Is Hard

Even assuming that factoring $N$ is intractable, **textbook RSA is insecure** under any standard encryption security notion, including IND-CPA. This is because textbook RSA is **deterministic** and **malleable**:

### Determinism ⇒ Not IND-CPA Secure

As shown in Question D.1, an adversary can:
1. Choose two equal-length messages $m_0, m_1$.
2. Receive the challenge ciphertext $c^* = m_b^{\,e} \bmod N$.
3. Independently compute $c_0 = m_0^{\,e} \bmod N$ and $c_1 = m_1^{\,e} \bmod N$.
4. Compare $c^*$ to $c_0$ and $c_1$ to determine $b$ with probability 1.

This attack requires **no factorisation** and **no decryption oracle** — it works against the strongest notion of security against passive adversaries.

### Malleability ⇒ Vulnerable to CCA Attacks

Textbook RSA has **multiplicative homomorphism**:

\[
\mathsf{Enc}(m_1) \cdot \mathsf{Enc}(m_2) \bmod N \;=\; m_1^{\,e} \cdot m_2^{\,e} \bmod N \;=\; (m_1 m_2)^{\,e} \bmod N \;=\; \mathsf{Enc}(m_1 m_2).
\]

An adversary in a CCA game can:
1. Receive challenge ciphertext $c^* = m_b^{\,e} \bmod N$.
2. Compute $c' = c^2 \cdot c^* \bmod N = \mathsf{Enc}(2^2 \cdot m_b) = \mathsf{Enc}(4 \cdot m_b)$.
3. Query $c'$ as a decryption oracle query (since $c' \neq c^*$).
4. Receive $M' = (4 \cdot m_b) \bmod N$ and compute $m_b = M' \cdot 4^{-1} \bmod N$.

This shows that textbook RSA is **not even CCA-secure**, regardless of the hardness of factoring.

---

## 4. The Best Known Attacks (Assuming Factoring Is Hard)

Assuming that factoring $N$ is infeasible, the known attacks on textbook RSA are:

- **Exhaustive search on small messages:** If $M$ is small (specifically, $M < N^{1/e}$), then $M^e < N$, so $C = M^e \bmod N = M^e$ in the integers. The adversary can simply compute the $e$-th root of $C$ in $\mathbb{Z}$ to recover $M$. This is known as the **low-encryption-exponent attack**.

- **Common-modulus attack:** If the same message is encrypted under the same modulus $N$ with two different coprime exponents $e_1, e_2$ (i.e., $C_1 = M^{e_1} \bmod N$ and $C_2 = M^{e_2} \bmod N$), then by Bézout's identity, $s_1 e_1 + s_2 e_2 = 1$ for integers $s_1, s_2$ computable via the extended Euclidean algorithm, and the adversary can recover $M = C_1^{s_1} \cdot C_2^{s_2} \bmod N$.

- **Broadcast attack (Hastad's attack):** If the same message is encrypted with a small exponent $e$ under $e$ or more distinct moduli using the Chinese Remainder Theorem, the message can be recovered.

None of these attacks require factoring, but all exploit **specific weaknesses of the textbook scheme** rather than breaking the core RSA assumption.

---

## Summary

| Direction | Relationship | Status |
|---|---|---|
| Factoring ⇒ Breaking RSA | Polynomial-time reduction | **Proven** (straightforward) |
| Breaking RSA ⇒ Factoring | Polynomial-time reduction | **Open problem** |
| Textbook RSA security | Even with hard factorisation, textbook RSA is insecure (deterministic + malleable) | **Proven** (by explicit attack) |
| RSA-OAEP security | When RSA is used with proper padding (OAEP), security in the random oracle model is reducible to the RSA problem | **Proven** in ROM |

The practical takeaway is that **textbook RSA should never be used directly**. Instead, RSA is combined with secure padding schemes (such as OAEP) and used within a KEM/DEM framework to achieve IND-CCA2 security, where the relationship to factoring is better understood within the random oracle model.
