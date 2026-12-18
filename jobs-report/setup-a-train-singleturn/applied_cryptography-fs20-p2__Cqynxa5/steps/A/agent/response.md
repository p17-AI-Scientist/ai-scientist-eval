

# IND-CPA Security Notion

Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme (or the encryption component of an AE scheme). The IND-CPA game between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

1. **Setup:** The challenger samples a key $k \leftarrow \text{Gen}(1^\lambda)$.
2. **Phase 1:** $\mathcal{A}$ is given oracle access to $\text{Enc}_k(\cdot)$ and may issue an arbitrary number of queries.
3. **Challenge:** $\mathcal{A}$ outputs two equal-length messages $m_0, m_1 \in \{0,1\}^*$. The challenger chooses a bit $b \leftarrow \{0,1\}$, computes $c^* \leftarrow \text{Enc}_k(m_b)$, and returns $c^*$ to $\mathcal{A}$.
4. **Phase 2:** $\mathcal{A}$ may continue to query $\text{Enc}_k(\cdot)$ (but never on $m_0$ or $m_1$, though in the standard CP setting this restriction is only relevant for IND-CCA; for IND-CPA no restriction is needed).
5. **Output:** $\mathcal{A}$ outputs a guess $b' \in \{0,1\}$.
6. **Win Condition:** $\mathcal{A}$ wins if $b' = b$.

**Advantage:** The IND-CPA advantage of $\mathcal{A}$ against $\Pi$ is defined as:
$$\text{Adv}^{\text{ind-cpa}}_{\mathcal{A},\Pi} = 2 \cdot \left| \Pr[\mathcal{A} \text{ wins}] - \frac{1}{2} \right|$$
(Equivalently, $|\Pr[b'=1] - \Pr[b'=0]|$). This measures how much better than random guessing the adversary can distinguish the encryption of $m_0$ from that of $m_1$.

---

# INT-CTXT Security Notion

Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be an authenticated encryption scheme. The INT-CTXT game between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

1. **Setup:** The challenger samples a key $k \leftarrow \text{Gen}(1^\lambda)$.
2. **Query Phase:** $\mathcal{A}$ is given oracle access to $\text{Enc}_k(\cdot)$ and may issue an arbitrary number of queries. The challenger keeps a list $\mathcal{C}_{\text{seen}}$ of all ciphertexts returned by the oracle.
3. **Forgery Phase:** $\mathcal{A}$ outputs a pair $(m^*, c^*)$.
4. **Win Condition:** $\mathcal{A}$ wins if both of the following hold:
   - $c^* \notin \mathcal{C}_{\text{seen}}$ (the ciphertext was never output by the encryption oracle), and
   - $\text{Dec}_k(c^*) \neq \bot$ (the ciphertext is cryptographically valid).
   Otherwise, $\mathcal{A}$ loses.

**Advantage:** The INT-CTXT advantage of $\mathcal{A}$ against $\Pi$ is defined as:
$$\text{Adv}^{\text{int-ctxt}}_{\mathcal{A},\Pi} = \Pr[\mathcal{A} \text{ wins}]$$
This measures the probability that the adversary successfully forges a valid ciphertext that was not previously issued by the encryption oracle.

---

# Security in Terms of Adversary Resources

An AE scheme $\Pi$ is said to be **secure** if it simultaneously satisfies both IND-CPA and INT-CTXT security. Formally, for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the following must hold:
$$\text{Adv}^{\text{ind-cpa}}_{\mathcal{A},\Pi} \leq \text{negl}(\lambda) \quad \text{and} \quad \text{Adv}^{\text{int-ctxt}}_{\mathcal{A},\Pi} \leq \text{negl}(\lambda)$$
where $\text{negl}(\cdot)$ denotes a negligible function in the security parameter $\lambda$.

In terms of resources, the security definition explicitly bounds the computational and query capabilities of the adversary. An AE scheme is secure if for all adversaries $\mathcal{A}$ consuming at most:
- **Time/Computation:** $t$ steps,
- **Oracle Queries:** $q$ encryption queries,
- **Data Volume:** $\sigma$ total bits of plaintext/ciphertext input/output,

the advantage is bounded by a negligible function of the security parameter:
$$\text{Adv}_{\mathcal{A}}(\lambda, t, q, \sigma) \leq \text{negl}(\lambda).$$
This means that no efficient adversary, limited in running time and access to the encryption oracle, can distinguish encryptions of equal-length messages with probability non-negligibly better than $1/2$ (IND-CPA), nor can it produce a valid ciphertext forgery with non-negligible probability (INT-CTXT). Generic composition (e.g., Encrypt-then-MAC) guarantees that if the underlying encryption provides IND-CPA and the underlying MAC provides INT-CTXT (or EUF-CMA), the composed scheme achieves full AE security.