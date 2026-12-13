# Problem 1E — Security Notion for Nonce-Based MAC

## Security Game: NU-CMA (Nonce Uniqueness under Chosen-Message Attack)

A nonce-based MAC scheme $\Pi = (\text{KeyGen}, \text{Tag}, \text{Verify})$ is secure in the **NU-CMA** (Nonce Uniqueness under Chosen-Message Attack) sense if no efficient adversary can produce a valid forgery, provided that no nonce is ever repeated with the same key. The game proceeds as follows.

### Initialization

The challenger runs $K \xleftarrow{\$} \text{KeyGen}(1^\lambda)$ and keeps $K$ secret.

### Query Phase

The adversary $\mathcal{A}$ submits **pairs** $(N_i, M_i)$ — a nonce and a message — to a $\text{Tag}$ oracle. Upon each query:

- If $N_i$ has been used before with the same key $K$ (i.e., $N_i = N_j$ for some $j < i$), the oracle returns $\perp$ (an error / abort symbol). The adversary is immediately penalized for nonce reuse.
- Otherwise, the oracle returns $T_i = \text{Tag}(K, N_i, M_i)$ and records $N_i$ as used.

Let $q$ be the total number of successful queries, and let $S = \{(N_1, M_1, T_1), \dots, (N_q, M_q, T_q)\}$ be the set of returned transcript entries (only for non-reused nonces).

### Forge

The adversary outputs a forgery tuple $(N^*, M^*, T^*)$ consisting of a nonce, a message, and a tag.

### Verification

The adversary $\mathcal{A}$ **wins** if and only if **all** of the following hold:

1. **Valid tag:** $\text{Verify}(K, N^*, M^*, T^*) = 1$ (i.e., $T^*$ is a valid tag for $M^*$ under nonce $N^*$).
2. **Not previously queried:** $(N^*, M^*, T^*) \notin S$ — the adversary has not simply replayed a tag from the oracle.
3. **No nonce reuse:** $N^*$ was never submitted by $\mathcal{A}$ in the query phase (i.e., $N^* \neq N_i$ for all $i \in \{1, \dots, q\}$).

### Security Advantage

The advantage of $\mathcal{A}$ is:

$$
\text{Adv}^{\text{NU-CMA}}_{\Pi}(\mathcal{A}) = \Pr\big[\mathcal{A} \text{ wins the NU-CMA game}\big],
$$

where the probability is over the key generation and $\mathcal{A}$'s internal randomness.

The scheme $\Pi$ is **secure** if for every efficient adversary $\mathcal{A}$, this advantage is negligible in $\lambda$.

---

## Key Design Choice

Condition 3 (nonce uniqueness in the forgery) is the crucial difference from a standard (stateless) MAC. It reflects the real-world promise that the implementation will never reuse a nonce with the same key — the security definition makes this promise explicit and requires that *as long as* the promise holds, the scheme is unforgeable. An adversary that violates the nonce-uniqueness assumption is allowed to win trivially, but such an adversary is outside the intended security model.
