# Problem 1E – Security Notion for Nonce-Based MAC Schemes

## Strong Unforgeability under Nonce-based Chosen-Message Attack (SNFU-CMA)

A nonce-based MAC scheme $(\text{KGen}, \text{Tag}, \text{Vfy})$ is **SNFU-CMA secure** if no probabilistic polynomial-time adversary can win the following game with non-negligible probability.

### The SNFU-CMA Game

1. **Setup:** The challenger runs $K \leftarrow \text{KGen}(1^\lambda)$ and gives $K$ to the adversary $\mathcal{A}$ (i.e., $\mathcal{A}$ has access to a $\text{Tag}(K, \cdot, \cdot)$ oracle).

2. **Tag queries:** The adversary $\mathcal{A}$ adaptively issues queries of the form $(N_i, M_i)$, where $N_i$ is a nonce and $M_i$ is a message. The challenger returns $t_i \leftarrow \text{Tag}(K, N_i, M_i)$.

   **Nonce uniqueness constraint:** The adversary is required to ensure that all nonces $N_1, \dots, N_q$ are pairwise distinct. If $\mathcal{A}$ repeats a nonce, the adversary **automatically loses** the game. (Equivalently, the oracle rejects duplicate-nonce queries and the adversary loses upon making one.)

3. **Forgery:** The adversary $\mathcal{A}$ outputs a forgery $(N^*, M^*, t^*)$.

4. **Winning condition:** $\mathcal{A}$ **wins** if and only if **all** of the following hold:
   - $\text{Vfy}(K, N^*, M^*, t^*) = 1$ (the tag is valid);
   - $N^* \notin \{N_1, \dots, N_q\}$ (the nonce was never used in any tag query);
   - $(M^*, t^*) \neq (M_i, t_i)$ for all $i = 1, \dots, q$ (the message-tag pair is new).

   Note: the third condition is a **strong** unforgeability requirement — even if $M^* = M_i$ for some $i$ but with a different nonce, the forgery must produce a tag that was never previously output. Combined with the nonce-uniqueness condition, this ensures that the $(N^*, M^*, t^*)$ triple is entirely new.

   Under the nonce-uniqueness constraint (condition 2), condition 3 simplifies in practice to: $(N^*, M^*, t^*)$ is a valid triple that has never been output by the oracle.

### Security Advantage

The advantage of an adversary $\mathcal{A}$ making at most $q$ tag queries is:

$$\text{SNFU}\text{-Adv}_{\Pi, \mathcal{A}}(\lambda) \;=\; \Pr[\mathcal{A} \text{ wins the SNFU-CMA game}].$$

The scheme is SNFU-CMA secure if this probability is negligible in $\lambda$ for every efficient adversary.

### Remarks

- **Nonce uniqueness is enforced by the game**, not left to the adversary's discretion. This models the fact that security is only guaranteed when nonces are never repeated with the same key. If an adversary deliberately reuses a nonce, the scheme provides no security — which is unavoidable, as nonce reuse often leads to complete key recovery.
- **Strong vs. weak:** In this notion, a strong forgery is required: the adversary cannot produce the same tag for a (new-nonce, old-message) pair if that specific tag has not been returned by the oracle. This is the natural extension of SUF-CMA to the nonce-based setting.
- **Offline verification:** The adversary does not receive a verification oracle; forgery is checked only at the end of the game.
