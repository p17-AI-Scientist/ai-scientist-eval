# Problem 3C — Why Deterministic Encryption Cannot Be IND-CCA Secure

## Short Answer

A deterministic encryption scheme is **not even IND-CPA secure**, and therefore cannot be IND-CCA secure (since IND-CCA is strictly stronger than IND-CPA). The attack is trivial and does not even require access to the decryption oracle.

## Formal Attack

Let $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ be a deterministic PKE scheme. We construct an adversary $\mathcal{A}$ that breaks IND-CCA with advantage $1$ (i.e., succeeds with certainty).

### The Adversary's Strategy

**Setup and Phase 1:** $\mathcal{A}$ receives $pk$ from the challenger. Since $\mathcal{A}$ has the public key and encryption is deterministic, $\mathcal{A}$ can compute the encryption of *any* plaintext it wishes, without needing the challenger's help. $\mathcal{A}$ makes zero decryption queries (or makes arbitrary ones — they are irrelevant).

**Challenge:**
1. $\mathcal{A}$ chooses two distinct messages $m_0, m_1 \in \mathcal{M}$ of equal length and sends them to the challenger.
2. The challenger selects $b \xleftarrow{\$} \{0, 1\}$ and returns $c^* \leftarrow \mathsf{Enc}(pk, m_b)$.

**Guess (Phase 2 is unnecessary, but $\mathcal{A}$ may run trivial steps):**
1. $\mathcal{A}$ independently computes both candidate encryptions:
   $$
   c_0 \leftarrow \mathsf{Enc}(pk, m_0) \quad\text{and}\quad c_1 \leftarrow \mathsf{Enc}(pk, m_1).
   $$
   (This is possible because $\mathsf{Enc}$ is **deterministic** — the same message and key always produce the same ciphertext.)
2. $\mathcal{A}$ compares $c^*$ with $c_0$ and $c_1$:
   - If $c^* = c_0$, output $b' = 0$.
   - If $c^* = c_1$, output $b' = 1$.
   - (If neither matches, this means the scheme is not perfectly correct, which is another failure.)

Since $\mathsf{Enc}$ is deterministic, $c^*$ will equal either $c_0$ (when $b = 0$) or $c_1$ (when $b = 1$), so $\mathcal{A}$ always guesses correctly.

### Advantage Calculation

$$
\mathsf{Adv}^{\mathsf{ind-cca}}_\Pi(\mathcal{A}) = \Big|\, \Pr[b' = b] - \tfrac{1}{2} \,\Big| = \Big|\, 1 - \tfrac{1}{2} \,\Big| = \tfrac{1}{2}
$$

This advantage is **constant** (and maximal), not negligible. Therefore, for any reasonable choice of $t$ and $q_d$, the scheme is **not** $(q_d, t, \epsilon)$-IND-CCA secure for any negligible $\epsilon$.

## Additional Remark: Malleability in the CCA Setting

Even if one imagines a contrived deterministic scheme with a very small message space where the brute-force attack above is not directly applicable (e.g., the message space has only two elements), the adversary can still exploit **malleability** in Phase 2 of the CCA game. The adversary receives $c^* = \mathsf{Enc}(pk, m_b)$, and because encryption is deterministic, the structure of $c^*$ encodes $m_b$ without any hiding randomness. An adversary could submit a related ciphertext $c'$ (e.g., derived from $c^*$ via some operation that preserves a relationship with the plaintext) to the decryption oracle, learn $\mathsf{Dec}(sk, c')$, and use that information to infer $b$. This malleability is inherent to deterministic encryption and is why all modern PKE schemes incorporate **randomized encryption** (e.g., OAEP padding for RSA, or probabilistic schemes like ElGamal).
