# Question C: Deterministic Encryption Is Not IND-CCA Secure

## Explanation

A public key encryption scheme in which the encryption algorithm $\text{Enc}$ is **deterministic** — meaning that for a fixed public key $\mathsf{pk}$ and a fixed message $m$, the ciphertext $c = \text{Enc}(\mathsf{pk}, m)$ is always the same, with no randomness involved — **cannot** satisfy IND-CCA security. The reason is that an adversary can trivially break the IND-CCA game by a **direct comparison attack**.

### The Adversary's Strategy

Consider the following PPT adversary $\mathcal{A}$ in the IND-CCA game:

1. **Phase 0 (Setup):** $\mathcal{A}$ receives the public key $\mathsf{pk}$ from the challenger.

2. **Phase 1 (Pre-challenge queries):** $\mathcal{A}$ may issue any decryption queries it likes. Since $\mathcal{A}$ is deterministic, its behavior is fixed; it may issue zero queries, as none are needed.

3. **Phase 2 (Challenge):**
   - $\mathcal{A}$ submits two distinct, equal-length messages $m_0, m_1 \in \mathcal{M}$ of its choice to the challenger.
   - The challenger selects a random bit $b \in \{0, 1\}$ and returns $c^* = \text{Enc}(\mathsf{pk}, m_b)$.

4. **Key step — Self-computation:** Since $\text{Enc}$ is deterministic, $\mathcal{A}$ can independently compute:
   $$c_0 = \text{Enc}(\mathsf{pk}, m_0) \quad\text{and}\quad c_1 = \text{Enc}(\mathsf{pk}, m_1)$$
   without any interaction with the challenger.

5. **Decision:** $\mathcal{A}$ compares the challenge ciphertext $c^*$ with its own computations:
   - If $c^* = c_0$, output $b' = 0$.
   - If $c^* = c_1$, output $b' = 1$.

6. **Phase 3 (Guess):** $\mathcal{A}$ outputs $b'$.

### Correctness and Advantage

Because $\text{Enc}$ is deterministic, we have:
- If $b = 0$, then $c^* = \text{Enc}(\mathsf{pk}, m_0) = c_0$, so $\mathcal{A}$ outputs $b' = 0 = b$.
- If $b = 1$, then $c^* = \text{Enc}(\mathsf{pk}, m_1) = c_1$, so $\mathcal{A}$ outputs $b' = 1 = b$.

Thus:
$$\Pr[b' = b] = 1$$

The advantage is:
$$\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) \;=\; \Big|1 - \tfrac{1}{2}\Big| \;=\; \tfrac{1}{2}$$

This is **not** negligible — it is a constant advantage of $1/2$. Therefore, no deterministic PKE scheme can be $(q_d, t, \epsilon)$-IND-CCA secure for any negligible $\epsilon$.

### Why This Is Not a Loophole

One might wonder whether the adversary's self-computation of $\text{Enc}(\mathsf{pk}, m_0)$ and $\text{Enc}(\mathsf{pk}, m_1)$ is a "cheat." It is not: the adversary has full access to $\mathsf{pk}$, and $\text{Enc}$ is a public algorithm. There is no restriction in the IND-CCA game against the adversary computing encryptions on its own. The only restriction is that the adversary may not query $c^*$ itself to the decryption oracle.

### Relation to IND-CPA

Note that this same attack shows that deterministic encryption is also **not IND-CPA secure**. The distinguishing attack works in both the CPA and CCA settings because the attack never needs the decryption oracle — it only uses the public key and the deterministic nature of encryption. This demonstrates that deterministic encryption is strictly weaker than what is needed for even basic confidentiality in the public key setting.

### Conclusion

For a PKE scheme to achieve any meaningful notion of indistinguishability-based security (IND-CPA or IND-CCA), the encryption algorithm **must be probabilistic** — that is, $\text{Enc}$ must use fresh randomness for each encryption, ensuring that the same message encrypts to different ciphertexts. This is why practical public key encryption schemes (RSA-OAEP, ElGamal, Paillier, Cramer-Shoup, and all lattice-based schemes) incorporate randomness into their encryption procedures.
