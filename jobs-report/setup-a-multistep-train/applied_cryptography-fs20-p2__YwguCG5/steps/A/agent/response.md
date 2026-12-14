

## IND-CPA Security

Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme. The IND-CPA (Indistinguishability under Chosen Plaintext Attack) experiment $\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

1. **Key Generation:** The challenger generates a key $K \leftarrow \text{Gen}(1^\lambda)$.
2. **Encryption Oracle:** $\mathcal{A}$ is given access to an encryption oracle $\mathcal{O}_{\text{enc}}(M) = \text{Enc}(K, M)$. $\mathcal{A}$ may issue a sequence of adaptive queries $M_1, M_2, \dots, M_{q_e}$ and receives the corresponding ciphertexts $C_i = \mathcal{O}_{\text{enc}}(M_i)$.
3. **Challenge:** $\mathcal{A}$ outputs two messages $M_0, M_1$ of equal length. The challenger chooses a uniform bit $b \in \{0, 1\}$, computes the challenge ciphertext $C^* = \text{Enc}(K, M_b)$, and returns $C^*$ to $\mathcal{A}$.
4. **Guess:** $\mathcal{A}$ may continue to query $\mathcal{O}_{\text{enc}}(\cdot)$ and eventually outputs a bit $b'$.
5. **Output:** The experiment outputs $1$ if $b' = b$, and $0$ otherwise.

**Advantage:** The IND-CPA advantage of $\mathcal{A}$ against $\Pi$ is defined as the absolute difference in the probability that the adversary correctly guesses the bit in the two possible worlds:
$$ \text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1 \mid b=0] - \Pr[\text{Exp}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = 1 \mid b=1] \right| $$
Equivalently, this can be expressed as $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| 2\Pr[b' = b] - 1 \right|$.

---

## INT-CTXT Security

The INT-CTXT (Integrity of Ciphertexts) experiment $\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$ proceeds as follows:

1. **Key Generation:** The challenger generates a key $K \leftarrow \text{Gen}(1^\lambda)$.
2. **Encryption Oracle:** $\mathcal{A}$ is given access to an encryption oracle $\mathcal{O}_{\text{enc}}(M) = \text{Enc}(K, M)$. $\mathcal{A}$ makes queries $M_1, \dots, M_{q_e}$ and receives ciphertexts $C_1, \dots, C_{q_e}$. Let $\mathcal{C}_{\text{seen}} = \{C_1, \dots, C_{q_e}\}$ denote the set of all ciphertexts output by the oracle.
3. **Forgery:** $\mathcal{A}$ outputs a candidate ciphertext $C$.
4. **Win Condition:** $\mathcal{A}$ wins if $\text{Dec}(K, C) \neq \perp$ (i.e., the ciphertext is syntactically valid and decrypts successfully) and $C \notin \mathcal{C}_{\text{seen}}$ (i.e., it is a new ciphertext that was not directly obtained from the encryption oracle).
5. **Output:** The experiment outputs $1$ if $\mathcal{A}$ wins, and $0$ otherwise.

**Advantage:** The INT-CTXT advantage of $\mathcal{A}$ against $\Pi$ is defined as the probability that $\mathcal{A}$ successfully produces a forgery:
$$ \text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = \Pr[\text{Exp}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = 1] $$

---

## Security of an AE Scheme in Terms of Resources

An Authenticated Encryption scheme $\Pi$ is considered **IND-CPA secure** (respectively, **INT-CTXT secure**) if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the advantage $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ (respectively, $\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$) is a negligible function in the security parameter $\lambda$.

In terms of the resources consumed by the adversary, this security guarantee must hold uniformly over all adversaries whose computational and query resources are bounded by polynomials in $\lambda$ specifically:
- **Running time $t$:** The total execution time of $\mathcal{A}$ must be polynomial in $\lambda$.
- **Number of queries $q_e$:** The total number of encryption oracle queries made by $\mathcal{A}$ must be polynomial in $\lambda$.
- **Data volume $\sigma$:** The total length (in bits) of all encryption queries made by $\mathcal{A}$ must be polynomial in $\lambda$.

Thus, an AE scheme is secure if no efficient adversary (constrained in time, query count, and message volume) can distinguish between encryptions of two equal-length messages with non-negligible advantage, nor can they forge a valid, previously unseen ciphertext with non-negligible probability.