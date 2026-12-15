# Problem 1E — Security Notion for Nonce-Based MAC Schemes

## Security Notion: SUF-nCMA (Strong Unforgeability under Nonce-based Chosen Message Attack)

A nonce-based MAC scheme $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ is **SUF-nCMA secure** if no probabilistic polynomial-time (PPT) adversary $\mathcal{A}$ has a non-negligible advantage in the following game.

---

### The SUF-nCMA Game

1. **Setup:** The challenger runs $K \xleftarrow{\$} \text{KGen}(1^n)$ and gives $K$ to $\mathcal{A}$.

2. **Query phase:** $\mathcal{A}$ may adaptively query a **Tag** oracle $\mathcal{O}(\cdot)$ on pairs $(M_i, N_i)$, where $M_i \in \mathcal{M}$ and $N_i \in \mathcal{N}$. Upon receiving $(M_i, N_i)$, the oracle returns $T_i = \text{Tag}(K, M_i, N_i)$ and appends the triple $(M_i, N_i, T_i)$ to a history list $\mathcal{L}$.

   - **Nonce uniqueness constraint:** $\mathcal{A}$ is required **not** to submit any pair $(M, N)$ such that $N$ has already been used in a prior query. That is, if $\mathcal{A}$ queries $(M_j, N_j)$ for $j < i$, then $\mathcal{A}$ must not query $(M_i, N_i)$ with $N_i = N_j$. (This constraint is enforced by the challenger; any query violating it causes $\mathcal{A}$ to lose immediately.)

3. **Forge phase:** $\mathcal{A}$ outputs a forgery triple $(M^*, N^*, T^*)$.

4. **Winning condition:** $\mathcal{A}$ **wins** if:
   - (a) $\text{Vfy}(K, M^*, N^*, T^*) = 1$ (the tag is valid),
   - (b) $(M^*, N^*, T^*) \notin \mathcal{L}$ (the triple was never output by the oracle), and
   - (c) $N^*$ has not appeared in any prior query to $\mathcal{O}$ (the nonce is fresh).

**Note on the distinction between SUF and EUF:**
- **SUF-nCMA** (strong): the winning condition requires $(M^*, N^*, T^*) \notin \mathcal{L}$ — the adversary cannot even forge a *new message under a fresh nonce with the same tag as a previously seen pair on a different message* (i.e., malleability is ruled out under fresh nonces).
- **EUF-nCMA** (existential, weaker): the winning condition only requires $N^*$ to be fresh. Reusing a nonce with a different message (even with the same tag) would not count as a win in EUF.

The standard and most appropriate notion is **SUF-nCMA**.

---

### Formal Advantage

The advantage of an adversary $\mathcal{A}$ in the SUF-nCMA game is:

$$\text{Adv}^{\text{SUF-nCMA}}_{\Pi}(\mathcal{A}) \;=\; \Pr\Big[\text{SUF-nCMA}^{\mathcal{A}}_{\Pi} \implies \text{win}\Big],$$

where the probability is over the randomness of $\text{KGen}$ and the adversary's coins.

The scheme $\Pi$ is **SUF-nCMA secure** if for every PPT adversary $\mathcal{A}$, $\text{Adv}^{\text{SUF-nCMA}}_{\Pi}(\mathcal{A})$ is negligible in $n$.

---

### Why This Notion Is Suitable

1. **Nonce uniqueness is enforced:** The definition explicitly requires the adversary not to reuse nonces in its queries. This reflects the operational assumption that the protocol ensures fresh nonces (via counters, random nonces with sufficient entropy, etc.). The security guarantee is *conditional* on nonces being fresh.

2. **Adaptive chosen-message access:** The adversary can choose messages and nonces adaptively after seeing previous tag responses, which models real-world scenarios where an attacker observes legitimate tags.

3. **Strong unforgeability (SUF):** Even if the adversary were allowed (some definitions permit this), the requirement that the output $(M^*, N^*, T^*)$ is completely new — not just a new message, but not any triple previously seen — prevents even tag-for-message malleability. This is stronger than existential unforgeability (EUF) and is the standard notion for authenticated encryption components.

4. **Fresh nonce on forgery:** Requiring $N^*$ to be a nonce that $\mathcal{A}$ has not queried prevents the trivial attack of replaying a known tag for a previously-seen nonce (which would trivially verify). This makes the notion meaningful.
