

## Question E

### Security Notion: Strong Unforgeability under Chosen Nonce-and-Messages Attacks (SUF-CNA)

A nonce-based MAC scheme $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ is secure under SUF-CNA if, for every probabilistic polynomial-time adversary $\mathcal{A}$, the advantage in the following game is negligible:

1. **Setup:** The challenger computes $K \leftarrow \text{KGen}(1^\lambda)$.
2. **Oracle Queries:** $\mathcal{A}$ is given adaptive access to a signing oracle $\mathcal{O}(N, M) = \text{Tag}(K, N, M)$. $\mathcal{A}$ may query the oracle on any pair $(N_i, M_i)$, subject to the restriction that each nonce $N$ is used at most once across all queries. The oracle returns the corresponding tag $T_i$.
3. **Output:** $\mathcal{A}$ outputs a candidate forgery $(N^*, M^*, T^*)$.
4. **Win Condition:** $\mathcal{A}$ wins if:
   - $\text{Vfy}(K, N^*, M^*, T^*) = 1$, and
   - $(N^*, M^*, T^*) \notin \{(N_i, M_i, T_i) \mid (N_i, M_i) \text{ queried to } \mathcal{O}\}$.
   *(This condition enforces strong unforgeability: the forgery must be a new valid tag, either for a previously untagged message, or for a previously tagged message but with a different tag value.)*
5. **Advantage:** The adversary's advantage is defined as:
   $$\text{Adv}_{\Pi}^{\text{su-cna}}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins}]$$

The scheme is deemed secure if $\text{Adv}_{\Pi}^{\text{su-cna}}(\mathcal{A})$ is negligible for all PPT adversaries $\mathcal{A}$. This notion guarantees that an attacker cannot produce any valid message-tag pair, under any previously unused nonce, that has not been explicitly returned by the signing oracle.