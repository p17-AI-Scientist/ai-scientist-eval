# Problem 3D.2 — Textbook RSA Security and the Integer Factorisation Problem

## The Relationship in Brief

The security of textbook RSA is **tightly linked** to the difficulty of the integer factorisation problem, but the relationship is nuanced. Factoring $N = pq$ **fully breaks** RSA, yet whether factoring is **necessary** to break RSA is an open question. Moreover, textbook RSA (without padding) has additional vulnerabilities that go beyond the factorisation assumption.

---

## 1. How Factoring Breaks RSA

The private key is $d$, defined by the congruence:

$$
e \cdot d \equiv 1 \pmod{\varphi(N)}, \quad\text{where } \varphi(N) = (p-1)(q-1).
$$

To compute $d$, one must know $\varphi(N)$, which in turn requires knowing $p$ and $q$ (or at least their values, since $\varphi(N) = N - (p+q) + 1$). Therefore:

**If an adversary can factor $N$ into $p$ and $q$, they can:**
1. Compute $\varphi(N) = (p-1)(q-1)$.
2. Compute $d \equiv e^{-1} \pmod{\varphi(N)}$ using the extended Euclidean algorithm.
3. Decrypt any ciphertext $C$ by computing $C^d \bmod N$.

Thus, **factoring implies breaking RSA.** Formally, if there exists a polynomial-time algorithm for integer factorisation, then textbook RSA is completely insecure.

---

## 2. Is Factoring *Necessary*? The RSA Problem vs Factorisation

The **integer factorisation problem** is: given $N = pq$ (with $p, q$ large primes), find $p$ and $q$.

The **RSA problem** is: given $(N, e)$ and a ciphertext $C = M^e \bmod N$, recover $M$.

It is known that:

- **Factoring ⇒ RSA problem:** As shown above, any factoring algorithm yields an RSA solver.
- **RSA problem ⇒ Factoring:** This is **not known**. No polynomial-time reduction from the RSA problem to factoring is currently known. In other words, it is an **open question** whether one can decrypt RSA messages *without* factoring $N$. It is theoretically possible (though widely believed unlikely) that there exists an efficient method to compute $e$-th roots modulo $N$ that circumvents factorisation entirely.

Nevertheless, decades of cryptanalytic effort have found no such method, and the best known approaches to the RSA problem are either:
- Direct factoring of $N$, or
- Exploits that amount to factoring in all but name.

Consequently, the **standard security assumption** is that textbook RSA is as hard as factoring.

---

## 3. Textbook RSA: Additional Vulnerabilities Beyond Factoring

Even when factoring is computationally infeasible, textbook RSA (with raw $C = M^e \bmod N$) is **insecure in practice** because it suffers from structural weaknesses that do not require factoring:

### 3.1 Deterministic Encryption (Not IND-CPA Secure)
As established in Part C, textbook RSA is deterministic. An adversary can compute $\mathsf{Enc}(pk, m_0)$ and $\mathsf{Enc}(pk, m_1)$ and distinguish which message was encrypted by simple comparison. This breaks confidentiality against passive eavesdropping.

### 3.2 Multiplicative Homomorphic Property (Malleability)
Textbook RSA satisfies $ \mathsf{Enc}(pk, m_1) \cdot \mathsf{Enc}(pk, m_2) \equiv (m_1 m_2)^e \pmod{N} = \mathsf{Enc}(pk, m_1 m_2) $. An adversary can thus forge valid ciphertexts or construct related-ciphertext attacks that may leak information through a decryption oracle.

### 3.3 Small-Exponent and Low-Message Attacks
- If $e$ is small (e.g., $e = 3$) and the message $M$ is short such that $M^e < N$, then $C = M^e$ in the integers and $M$ can be recovered by computing the integer cube root of $C$, **without any knowledge of $N$'s factors**.
- More generally, Hastad's broadcast attack allows recovery of $M$ when the same message is encrypted under the same small $e$ to multiple recipients with distinct moduli.

### 3.4 Chosen-Ciphertext Attacks
The malleability of textbook RSA enables practical CCA attacks (e.g., Bleichenbacher's attack on RSA padding, which targets a real-world variant but highlights how structural weaknesses compound without proper padding).

---

## 4. Summary

| Statement | Truth |
|---|---|
| Factoring $N$ breaks RSA | **Yes** (proven reduction) |
| Breaking RSA requires factoring $N$ | **Open question** (no known reduction; widely conjectured true) |
| Textbook RSA is IND-CPA secure | **No** (deterministic; trivially breakable) |
| Textbook RSA is IND-CCA secure | **No** (malleable; trivially breakable even without factoring) |
| Properly padded RSA (e.g., RSA-OAEP) can be IND-CCA secure | **Yes** (under the RSA assumption, in the random-oracle model) |

**Conclusion:** The security of textbook RSA is *monotonically related* to the hardness of integer factorisation — factoring breaks it, and no better attack is known that avoids factoring. However, textbook RSA is **not considered secure** even against passive adversaries due to its deterministic nature and algebraic structure. In practice, RSA is always used with a probabilistic padding scheme (such as **OAEP** for encryption or **PSS** for signatures), and its security is then formally analysed under the **RSA assumption** (the hardness of computing $e$-th roots modulo $N$) rather than the factorisation assumption alone.
