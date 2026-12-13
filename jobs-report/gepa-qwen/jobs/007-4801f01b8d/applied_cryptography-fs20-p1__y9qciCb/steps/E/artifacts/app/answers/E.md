# Problem 1E — Security Notion for Nonce-Based MAC

## Security Notion: nUF-CMA (Nonce-based Unforgeability under Chosen-Message Attack)

A nonce-based MAC scheme is secure if no efficient adversary can produce a valid tag for any **(nonce, message) pair** that was not previously obtained from the Tag oracle.

Formally, we define the security game **nUF-CMA** between a challenger and an adversary $\mathcal{A}$:

### The Game

1. **Setup:** The challenger runs $K \xleftarrow{\$} \operatorname{KGen}$ and gives $\mathcal{A}$ access to the $\operatorname{Tag}(K, \cdot, \cdot)$ oracle.

2. **Query phase:** $\mathcal{A}$ may make queries to the oracle. Each query consists of a nonce-message pair $(N_i, M_i)$, and the oracle returns $\tau_i = \operatorname{Tag}(K, N_i, M_i)$. The adversary is **allowed to reuse nonces** across different queries (this is the key distinction from stateful MACs).

3. **Output:** $\mathcal{A}$ outputs a triple $(N^*, M^*, \tau^*)$.

4. **Win condition:** $\mathcal{A}$ wins if and only if both of the following hold:
   - **Verification passes:** $\operatorname{Vfy}(K, N^*, M^*, \tau^*) = \text{accept}$, and
   - **Novelty:** $(N^*, M^*) \notin \{(N_1, M_1), \ldots, (N_q, M_q)\}$, i.e., the nonce-message pair was not previously queried.

### Advantage

The **advantage** of $\mathcal{A}$ in the nUF-CMA game is:

$$\operatorname{Adv}_{\text{nMAC}}^{\text{nuf-cma}}(\mathcal{A}) = \Pr\big[\mathcal{A} \text{ wins the nUF-CMA game}\big]$$

where the probability is over the randomness of $\operatorname{KGen}$ and $\mathcal{A}$.

### Security Requirement

The scheme is said to be **nUF-CMA secure** if for every efficient adversary $\mathcal{A}$, $\operatorname{Adv}_{\text{nMAC}}^{\text{nuf-cma}}(\mathcal{A})$ is negligible.

---

## Key Points of This Notion

- **Nonce choice is adversarial:** The adversary freely chooses which nonce to use for each query (including repeating nonces). This models the worst-case scenario where the adversary can force nonce collisions.
- **Pairwise novelty:** Forgery requires a new **(nonce, message)** pair. Even if the adversary reuses a nonce $N^* = N_i$, it cannot forge on a new message $M^* \neq M_i$ (that would be a fresh pair). Conversely, if $M^* = M_i$ but $N^* \neq N_i$, this is also a valid forgery attempt.
- **Stateless:** The notion does not require the adversary or the scheme to maintain any state. The adversary simply needs to output a triple whose nonce-message pair was never submitted to the oracle.
- **Contrast with standard MACs:** In a conventional MAC security game, the adversary only chooses messages $M$ for queries. Here, the nonce is an additional input that the adversary controls, making the security notion strictly stronger (the adversary has more freedom).
