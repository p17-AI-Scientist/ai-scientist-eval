# Problem 3C — Deterministic Encryption Cannot Be IND-CCA Secure

## Explanation

A public-key encryption scheme in which the encryption algorithm $\text{Enc}_{\mathsf{pk}}$ is **deterministic** — i.e., for the same public key $\mathsf{pk}$ and the same plaintext $m$, the ciphertext is always identical — cannot satisfy IND-CCA security. In fact, it cannot even satisfy the weaker notion of IND-CPA.

## The Attack

Consider any PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ where $\text{Enc}$ is deterministic. We construct an adversary $\mathcal{A}$ that breaks IND-CCA security with **advantage 1** (winning with certainty).

### Step-by-step attack in the IND-CCA game:

1. **Setup:** The challenger generates $(\mathsf{pk}, \mathsf{sk}) \xleftarrow{\ } \text{KGen}(1^\lambda)$ and gives $\mathsf{pk}$ to $\mathcal{A}$.

2. **Challenge preparation:** $\mathcal{A}$ chooses any two distinct, equal-length messages $m_0 \neq m_1 \in \mathcal{M}$ and sends them to the challenger.

3. **Challenge:** The challenger selects $b \xleftarrow{\ } \{0, 1\}$ uniformly at random and returns $c^* = \text{Enc}_{\mathsf{pk}}(m_b)$.

4. **Re-encryption:** Since $\mathcal{A}$ knows $\mathsf{pk}$ and the encryption algorithm is deterministic, $\mathcal{A}$ computes:
   $$
   c_0 = \text{Enc}_{\mathsf{pk}}(m_0) \quad\text{and}\quad c_1 = \text{Enc}_{\mathsf{pk}}(m_1)
   $$
   independently, without needing any oracle access.

5. **Comparison and decision:** Because encryption is deterministic, $c^*$ must equal **exactly one** of $c_0$ or $c_1$ (since $m_0 \neq m_1$):
   - If $c^* = c_0$, then $b = 0$, so $\mathcal{A}$ outputs $b' = 0$.
   - If $c^* = c_1$, then $b = 1$, so $\mathcal{A}$ outputs $b' = 1$.

   $\mathcal{A}$ wins with probability 1.

6. **The decryption oracle is irrelevant:** This attack does not use the decryption oracle at all. The adversary wins even without making any queries. Since IND-CCA is strictly stronger than IND-CPA, and the scheme fails IND-CPA, it necessarily fails IND-CCA.

## Advantage Calculation

The advantage of $\mathcal{A}$ is:
$$
\text{Adv}^{\text{ind-cca}}_{\Pi, \mathcal{A}}(\lambda) = \Big| \Pr[b' = b] - \tfrac{1}{2} \Big| = \Big| 1 - \tfrac{1}{2} \Big| = \tfrac{1}{2}
$$

This is a constant (non-negligible) advantage regardless of the security parameter, so no deterministic PKE scheme can be IND-CCA-secure.

## Key Insight

The fundamental problem is that deterministic encryption makes ciphertexts **distinguishable**: identical plaintexts always produce identical ciphertexts, violating **semantic security**. An adversary can always verify its guess by re-encrypting its candidate message and checking for a match. This is why all practical PKE schemes that claim strong security (IND-CPA, IND-CCA) use **probabilistic encryption** — each encryption invocation incorporates fresh randomness, so the same message encrypted twice yields different ciphertexts, preventing re-encryption-based attacks.

## Summary

| Property | Deterministic | Probabilistic |
|----------|:----------:|:------------:|
| $\text{Enc}(m)$ same every time? | Yes | No |
| Can adversary re-encrypt & compare? | Yes → breaks security | No → secure |
| IND-CPA / IND-CCA secure? | **No** | **Potentially yes** |
