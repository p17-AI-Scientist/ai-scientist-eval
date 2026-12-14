

**Deterministic Encryption and IND-CCA Security**

A public-key encryption (PKE) scheme with a deterministic encryption algorithm $\text{Enc}$ cannot satisfy IND-CCA security. In fact, it immediately fails the strictly weaker notion of IND-CPA (indistinguishability under chosen-plaintext attack). Since IND-CCA security implies IND-CPA security (an IND-CCA adversary can simply choose to make zero decryption queries), deterministic encryption is fundamentally incompatible with either security notion.

**Rigorous Explanation via Adversary Construction:**
We construct a probabilistic polynomial-time adversary $\mathcal{A}$ that breaks IND-CPA (and thus IND-CCA) security with overwhelming advantage against any deterministic PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$. The attack proceeds within the IND-CPA security game as follows:

1. **Setup Phase:** The challenger runs $(pk, sk) \leftarrow \text{KGen}(1^\lambda)$ and provides the public key $pk$ to $\mathcal{A}$.
2. **Challenge Phase:** $\mathcal{A}$ selects two distinct messages $m_0, m_1 \in \mathcal{M}$ of equal length and sends them to the challenger. The challenger picks a random bit $b \xleftarrow{\$} \{0,1\}$, computes $c^* \leftarrow \text{Enc}_{pk}(m_b)$, and returns $c^*$ to $\mathcal{A}$.
3. **Deterministic Recovery:** Because the encryption algorithm is deterministic, the ciphertext for a given message and public key is unique and reproducibly computable without any private randomness or secret state. Using only the public key $pk$, $\mathcal{A}$ computes:
   $$c_0 \leftarrow \text{Enc}_{pk}(m_0) \quad \text{and} \quad c_1 \leftarrow \text{Enc}_{pk}(m_1)$$
   Assuming the scheme satisfies correctness (i.e., $\text{Dec}_{sk}(\text{Enc}_{pk}(m)) = m$), distinct messages must map to distinct ciphertexts with overwhelming probability; otherwise, decryption would be ambiguous. Thus, $c_0 \neq c_1$.
4. **Distinguishing & Guessing:** $\mathcal{A}$ simply compares the challenge ciphertext $c^*$ against the precomputed candidates:
   - If $c^* = c_0$, $\mathcal{A}$ outputs $b' = 0$.
   - If $c^* = c_1$, $\mathcal{A}$ outputs $b' = 1$.
5. **Advantage Calculation:** Since encryption is deterministic, $c^*$ will exactly match $c_b$ with probability 1. Therefore, $\Pr[b' = b] = 1$. The adversary's advantage is:
   $$\text{Adv}_{\Pi}^{\text{ind-cca}}(\mathcal{A}) = \text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}$$

**Conclusion:**
An advantage of $\frac{1}{2}$ is a non-negligible constant, demonstrating that $\mathcal{A}$ breaks IND-CPA security with certainty. Since any IND-CCA secure scheme must by definition be IND-CPA secure, a deterministic PKE scheme fundamentally cannot be IND-CCA secure. The absence of probabilistic randomness (or a randomized nonce/IV) in the encryption process renders the ciphertexts fully predictable, allowing an adversary to trivially link ciphertexts to plaintexts via simple lookup or replay attacks. Secure encryption schemes must therefore incorporate randomness (e.g., via randomized padding like OAEP or probabilistic message expansion) to ensure semantic security.