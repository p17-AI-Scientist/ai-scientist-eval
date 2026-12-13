# Problem 1E — Security Notion for Nonce-Based MAC Schemes

## Security Game: NB-SUF-CMA (Nonce-Based Strong Unforgeability under Chosen-Message Attacks)

Let $(\text{KGen}, \text{Tag}, \text{Vfy})$ be a nonce-based MAC scheme. The security game proceeds as follows:

### Setup
1. The challenger picks $K \xleftarrow{\$} \text{KGen}(1^\lambda)$.

### Phase 1 (Nonce Queries)
The adversary $\mathcal{A}$ adaptively queries a nonce-generation oracle. Each query consists of a pair $(N_i, M_i)$ where $N_i \in \mathcal{N}$ is the nonce and $M_i \in \mathcal{M}$ is the message. The oracle returns:

$$T_i = \text{Tag}(K, N_i, M_i)$$

The adversary must ensure that all nonces $N_1, N_2, \dots, N_q$ are **pairwise distinct**. (This is the nonce uniqueness requirement imposed on the adversary — the scheme is only defined to be secure when nonces are never repeated.)

Let $\mathcal{Q} = \{(N_1, T_1), \dots, (N_q, T_q)\}$ denote the set of all (nonce, tag) pairs returned to the adversary.

### Phase 2 (Forgery)
The adversary $\mathcal{A}$ outputs a triple $(N^*, M^*, T^*)$ where $N^* \in \mathcal{N}$, $M^* \in \mathcal{M}$, and $T^* \in \mathcal{T}$.

### Winning Condition
$\mathcal{A}$ wins if and only if **both** of the following hold:

1. **Verification passes:** $\text{Vfy}(K, N^*, M^*, T^*) = 1$.
2. **The forgery is new:** $(N^*, M^*, T^*) \neq (N_i, M_i, T_i)$ for all $1 \leq i \leq q$.

In other words, the adversary must produce a valid tag for a message-nonce pair that it has **not** been given a tag for previously. This is the **strong** notion: even if the adversary saw the exact message $M^*$ under nonce $N^*$, it still must produce a *different* tag to win.

---

## Security Advantage

The advantage of $\mathcal{A}$ in breaking the NB-SUF-CMA security of the scheme is:

$$\text{Adv}_{\text{NMAC}}^{\text{NB-SUF}}(\mathcal{A}) \;=\; \Pr\bigl[\text{Vfy}(K, N^*, M^*, T^*) = 1 \;\wedge\; (N^*, M^*, T^*) \notin \mathcal{Q}\bigr],$$

where the probability is over the random choice of $K$ and the randomness of $\mathcal{A}$.

The scheme is said to be **secure** if $\text{Adv}_{\text{NMAC}}^{\text{NB-SUF}}(\mathcal{A})$ is negligible for every PPT adversary $\mathcal{A}$.

---

## Key Points

- **Nonce uniqueness is enforced on the adversary:** The challenger only provides the oracle as long as the adversary does not repeat a nonce. If the adversary repeats a nonce $N^* = N_i$, the oracle would still return $T^* = \text{Tag}(K, N^*, M^*)$, but the scheme's security is **not** guaranteed in that case. This is why protocols using nonce-based MACs must strictly ensure nonces never repeat.
- **Adversary-controlled nonces:** Unlike some encryption schemes where nonces might be chosen uniformly at random by the system, here the adversary can choose any nonces it wishes. This models the worst-case scenario and is essential for security proofs.
- **Strong vs. weak unforgeability:** Under the **weak** notion (NB-EUF-CMA), the adversary would only need to produce a valid tag for a message $M^*$ that was never queried with nonce $N^*$. The strong notion additionally requires that even for the exact same (nonce, message) pair, the adversary cannot produce a *different* valid tag — though for deterministic schemes, this is automatically satisfied.
