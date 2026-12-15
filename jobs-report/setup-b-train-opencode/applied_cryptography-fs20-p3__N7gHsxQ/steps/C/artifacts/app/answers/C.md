# Question C — Deterministic Encryption Is Not IND-CCA Secure

## Claim

A public key encryption scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ in which the encryption algorithm is **deterministic** (i.e., for every public key $pk$ and every message $m \in \mathcal{M}$, $\text{Enc}_{pk}(m)$ is uniquely determined with no internal randomness) **cannot** be IND-CCA secure.

More precisely, any such scheme is trivially broken in the IND-CCA2 game with advantage $1$ (i.e., the adversary wins with probability $1$). This actually shows the stronger result that deterministic PKE is not even IND-CPA secure.

## Proof

Let $\Pi$ be a PKE scheme where $\text{Enc}$ is deterministic. We construct a PPT adversary $\mathcal{A}$ that breaks IND-CCA security with advantage $1$.

### The Adversary's Strategy

$\mathcal{A}$ interacts with the challenger $\mathcal{C}$ in the IND-CCA game as follows:

1. **Phase 1.** $\mathcal{A}$ receives the public key $pk$ from the challenger. At this point, $\mathcal{A}$ may optionally make decryption oracle queries, though none are needed.

2. **Challenge.** $\mathcal{A}$ selects two distinct messages $m_0, m_1 \in \mathcal{M}$ of equal length and sends them to the challenger.

3. The challenger flips a random bit $b \xleftarrow{\$} \{0, 1\}$ and returns the challenge ciphertext $c^* \leftarrow \text{Enc}_{pk}(m_b)$.

4. **Decryption of the challenge ciphertext.** Since $\text{Enc}$ is deterministic, $\mathcal{A}$ can independently compute both candidate ciphertexts:

   $$\widehat{c}_0 = \text{Enc}_{pk}(m_0) \quad \text{and} \quad \widehat{c}_1 = \text{Enc}_{pk}(m_1).$$

   These computations are valid because $\text{Enc}$ takes only $pk$ and $m$ as inputs (with no randomness), and $\mathcal{A}$ knows both $pk$, $m_0$, and $m_1$.

5. **Decision.** $\mathcal{A}$ compares $c^*$ against the two independently computed values:

   - If $c^* = \widehat{c}_0$, then $\mathcal{A}$ outputs $b' = 0$.
   - If $c^* = \widehat{c}_1$, then $\mathcal{A}$ outputs $b' = 1$.
   - If $c^*$ equals neither, $\mathcal{A}$ outputs an arbitrary bit (e.g., $0$). (This case has probability $0$ under honest execution, since $c^*$ must be $\text{Enc}_{pk}(m_b)$ for some $b \in \{0, 1\}$.)

6. **Phase 2.** $\mathcal{A}$ may continue making decryption oracle queries if desired, but this is unnecessary.

### Analysis

The adversary $\mathcal{A}$ wins when $b' = b$. We show this happens with probability $1$:

- If $b = 0$, then $c^* = \text{Enc}_{pk}(m_0) = \widehat{c}_0$ (by determinism). Hence $\mathcal{A}$ outputs $b' = 0 = b$.
- If $b = 1$, then $c^* = \text{Enc}_{pk}(m_1) = \widehat{c}_1$ (by determinism). Hence $\mathcal{A}$ outputs $b' = 1 = b$.

Therefore, $\Pr[b' = b] = 1$, and the adversary's advantage is:

$$\text{Adv}^{\text{ind-cca}}_{\Pi}(\mathcal{A}) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}.$$

This is the **maximum possible advantage**, meaning $\mathcal{A}$ breaks the scheme perfectly.

### Key Observations

1. **The decryption oracle is irrelevant.** This attack does not require any decryption oracle queries. It breaks the scheme even under IND-CPA, where the adversary has no access to a decryption oracle at all. Since IND-CCA implies IND-CPA, any scheme that is not IND-CPA is automatically not IND-CCA.

2. **The root cause is ciphertext malleability via reproducibility.** In a deterministic scheme, the adversary can reproduce the challenge ciphertext by re-encrypting its own challenge messages. This means the adversary can always identify which plaintext was encrypted, rendering the ciphertext completely indistinguishable from random to the adversary.

3. **Contrast with randomized encryption.** In a properly secured IND-CCA scheme, $\text{Enc}$ must be randomized so that even when the same message is encrypted twice under the same public key, the resulting ciphertexts are computationally indistinguishable (and in fact, with overwhelming probability, entirely different). This prevents the adversary from reproducing the challenge ciphertext.

## Conclusion

Deterministic encryption schemes fail the fundamental requirement of semantic security: they allow an adversary to identify which of two messages was encrypted, even against a passive adversary. Since IND-CCA security subsumes IND-CPA (semantic security against chosen plaintext attacks), a deterministic PKE scheme is provably insecure under the IND-CCA notion. This is why all practical PKE schemes use **randomized encryption** (e.g., RSA-OAEP, ElGamal) to ensure that each encryption produces a fresh, unpredictable ciphertext.
