# Question C — Why Deterministic Encryption Cannot Be IND-CCA Secure

## Proof That Deterministic PKE Is Not IND-CCA Secure

Let $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ be a public key encryption scheme in which the encryption algorithm is **deterministic**, i.e., for every public key $pk$ and every plaintext $m \in \mathcal{M}$, there is a unique ciphertext $c = \text{Enc}_{pk}(m)$ such that no randomness is involved in the encryption process.

We show that no such scheme can be IND-CCA secure by constructing an explicit adversary $\mathcal{A}$ that breaks the IND-CCA game with advantage $1$.

### The Adversary

Consider the following adversary $\mathcal{A}$ in the IND-CCA security game:

1. **Receive $pk$:** $\mathcal{A}$ obtains the public key from the challenger.

2. **Choose challenge messages:** $\mathcal{A}$ selects two distinct messages $m_0, m_1 \in \mathcal{M}$ of equal length and submits them to the challenger.

3. **Receive challenge ciphertext:** The challenger picks a bit $b \xleftarrow{\$} \{0, 1\}$ and returns $c^* \leftarrow \text{Enc}_{pk}(m_b)$.

4. **Decide:** Since encryption is deterministic, $\mathcal{A}$ can independently compute:
   - $c_0 \leftarrow \text{Enc}_{pk}(m_0)$, and
   - $c_1 \leftarrow \text{Enc}_{pk}(m_1)$.

   $\mathcal{A}$ then checks:
   - If $c^* = c_0$, output $b' = 0$.
   - If $c^* = c_1$, output $b' = 1$.

### Analysis

Because $\text{Enc}$ is deterministic, for any $b \in \{0, 1\}$:

$$c^* = \text{Enc}_{pk}(m_b) = c_b \quad \text{(with probability 1)}$$

Therefore:

$$\Pr[b' = b] = 1$$

and the adversary's advantage is:

$$\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) = \Bigl| \Pr[b' = b] - \tfrac{1}{2} \Bigr| = \Bigl| 1 - \tfrac{1}{2} \Bigr| = \tfrac{1}{2}$$

This advantage is **maximal** and **non-negligible** in the security parameter. Hence, $\Pi$ is not IND-CCA secure.

### Why the Decryption Oracle Restriction Does Not Help

One might wonder whether the restriction in Phase 2 of the IND-CCA game (forbidding $\mathcal{A}$ from querying $c^*$ on the decryption oracle) saves the scheme. It does not, because:

- $\mathcal{A}$ never needs to query the decryption oracle at all. The attack works purely by computing deterministic encryptions of $m_0$ and $m_1$ and comparing them to $c^*$.
- The adversary breaks indistinguishability *without* any oracle queries whatsoever (i.e., even in the simpler IND-CPA game).

### Remark: IND-CCA Implies IND-CPA

It is a general fact in cryptographic definitions that **IND-CCA security implies IND-CPA security** (since an IND-CCA adversary is a strictly more powerful adversary who also has access to a decryption oracle, but any adversary against IND-CPA can be viewed as an IND-CCA adversary who simply does not use its oracle). Since deterministic encryption fails IND-CPA (as shown above by an adversary with advantage $1/2$), it automatically fails IND-CCA.

### Conclusion

Any PKE scheme with deterministic encryption is trivially insecure against the IND-CCA notion because an adversary can precompute encryptions of both challenge messages and identify the challenge ciphertext by direct comparison. For a PKE scheme to be IND-CCA secure, its encryption algorithm must be **randomized** (probabilistic), so that the same message under the same key produces different ciphertexts, preventing such a comparison attack.
