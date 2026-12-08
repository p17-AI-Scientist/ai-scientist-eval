

### Question C

A Public Key Encryption (PKE) scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ with a deterministic encryption algorithm cannot be IND-CCA secure because deterministic encryption fails the weaker notion of **IND-CPA** (Indistinguishability under Chosen Plaintext Attack). Since IND-CCA implies IND-CPA, a scheme that is not IND-CPA secure cannot be IND-CCA secure.

**Rigorous Reasoning:**
Deterministic encryption means that for any public key $pk$ and message $m$, the encryption algorithm produces the same ciphertext $c$ with probability 1. Formally:
$$
\Pr[Enc_{pk}(m) = c] = 1
$$
This property allows an adversary $\mathcal{A}$ to distinguish between encryptions of two chosen messages without access to a decryption oracle. We construct an adversary $\mathcal{A}$ that wins the IND-CCA game with probability 1:

1.  **Setup:** The challenger $\mathcal{C}$ computes $(pk, sk) \leftarrow \text{KGen}(1^\lambda)$ and sends $pk$ to $\mathcal{A}$.
2.  **Challenge Phase:** $\mathcal{A}$ selects two distinct messages $m_0, m_1 \in \mathcal{M}$ of equal length ($|m_0| = |m_1|$) such that $Enc_{pk}(m_0) \neq Enc_{pk}(m_1)$ and sends them to $\mathcal{C}$.
3.  **Local Computation:** $\mathcal{A}$ computes the deterministic encryptions of these messages locally:
    $$
    c_0 \leftarrow \text{Enc}_{pk}(m_0)
    $$
    $$
    c_1 \leftarrow \text{Enc}_{pk}(m_1)
    $$
4.  **Challenge Ciphertext:** $\mathcal{C}$ chooses a random bit $b \xleftarrow{\$} \{0, 1\}$, computes $c^* \leftarrow \text{Enc}_{pk}(m_b)$, and sends $c^*$ to $\mathcal{A}$.
5.  **Distinguishing:** Since the encryption is deterministic, $c^*$ must be identical to $c_b$. $\mathcal{A}$ compares $c^*$ with its local values:
    *   If $c^* = c_0$, $\mathcal{A}$ outputs $0$.
    *   If $c^* = c_1$, $\mathcal{A}$ outputs $1$.
6.  **Outcome:** $\mathcal{A}$ wins if its guess $b'$ matches $b$. Since $c^* = c_b$, $\mathcal{A}$ always guesses correctly, winning with probability 1.

**Advantage Calculation:**
The advantage of $\mathcal{A}$ is:
$$
\text{Adv}_\Pi^{\text{ind-cca}}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| = \left| 1 - \frac{1}{2} \right| = \frac{1}{2}.
$$
For a scheme to be $(q_d, t, \epsilon)$-secure, the advantage must be negligible ($\epsilon$). Since $\mathcal{A}$ achieves a constant advantage of $1/2$, the scheme is not IND-CCA secure.

**Conclusion:**
Deterministic encryption violates semantic security because ciphertexts act as unique identifiers for plaintexts. To achieve IND-CCA security, encryption must be probabilistic (e.g., using randomized padding) to ensure that re-encryption of the same message yields different ciphertexts, preventing such distinguishing attacks.