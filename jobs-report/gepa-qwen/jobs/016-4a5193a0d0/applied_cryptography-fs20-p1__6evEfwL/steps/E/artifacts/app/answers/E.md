# Problem 1E — Security Notion for Nonce-Based MAC Schemes

## 1. Security Notion: nSUF-CMA

The standard security notion for nonce-based MAC schemes is **strong unforgeability under nonce-respecting chosen-message attack** (abbreviated **nSUF-CMA**).

The "nonce-respecting" condition means the adversary is constrained to never query the tagging oracle with the same nonce twice under the same key. The security guarantee holds only against such adversaries.

## 2. The nSUF-CMA Game

Let $\Pi = (\mathrm{KGen}, \mathrm{Tag}, \mathrm{Vfy})$ be a nonce-based MAC scheme with message space $\mathcal{M}$, nonce space $\mathcal{N}$, and tag space $\mathcal{T}$.

The **nSUF-CMA game** between a challenger and an adversary $A$ proceeds as follows:

### Phase 0: Setup

1. The challenger computes $K \xleftarrow{\$} \mathrm{KGen}(1^\lambda)$.
2. The challenger makes $K$ available only through the tagging oracle.

### Phase 1: Tagging Queries

$A$ adaptively issues queries of the form $(M_i, n_i)$, where $M_i \in \mathcal{M}$ is a message and $n_i \in \mathcal{N}$ is a nonce.

- The challenger verifies the **nonce-respecting constraint**: if $n_i$ has already been used in a prior query $(M_j, n_j)$ for some $j < i$, the challenger **rejects** the query (returns $\perp$ and does not process it).
- If the nonce has not been used before, the challenger computes $T_i = \mathrm{Tag}(K, n_i, M_i)$ and returns $T_i$ to $A$.

Let $Q = \{(M_1, n_1, T_1), (M_2, n_2, T_2), \dots, (M_q, n_q, T_q)\}$ be the set of all oracle responses, and let $Q_{\text{pairs}} = \{(M_1, n_1), \dots, (M_q, n_q)\}$ be the set of queried nonce-message pairs.

### Phase 2: Forge

$A$ outputs a forgery $(M^*, n^*, T^*)$, where $M^* \in \mathcal{M}$, $n^* \in \mathcal{N}$, and $T^* \in \mathcal{T}$.

### Win Condition

$A$ **wins** if all of the following hold:

1. **Valid tag:** $\mathrm{Vfy}(K, n^*, M^*, T^*) = 1$.
2. **New pair:** The nonce-message pair $(M^*, n^*) \notin Q_{\text{pairs}}$.

That is, $A$ wins if it produces a **valid tag** $T^*$ for a **nonce-message pair** that was never queried. This captures two scenarios:
- **New-message forgery:** $(M^*, n^*)$ was never queried (even if $M^*$ alone was).
- **Replay with new tag:** The same $(M^*, n^*)$ was previously queried, but $A$ outputs a *different* tag $T^* \neq T_i$ — however, this case is **excluded** by condition 2, making this notion **strong** unforgeability.

> **Note on strong vs. weak unforgeability.** In the **weak** variant (nEUF-CMA), condition 2 would only require that $M^*$ was never queried. The strong variant requires that the **entire pair** $(M^*, n^*)$ was never queried, which is the appropriate notion because different nonces can legitimately produce different tags for the same message.

## 3. Formal Definition

The **nSUF-CMA advantage** of adversary $A$ is:

$$\displaystyle \mathrm{Adv}_{\Pi}^{\mathrm{nSUF\text{-}cma}}(A) = \Pr\big[\, A \text{ wins the nSUF-CMA game against } \Pi \,\big]$$

The scheme $\Pi$ is said to be **nSUF-CMA secure** if for all probabilistic polynomial-time adversaries $A$, the advantage $\mathrm{Adv}_{\Pi}^{\mathrm{nSUF\text{-}cma}}(A)$ is negligible in the security parameter.

## 4. Summary

| Element | Description |
|---------|-------------|
| **Notion** | nSUF-CMA (nonce-based strong unforgeability under chosen-message attack) |
| **Oracle** | $(M_i, n_i) \mapsto \mathrm{Tag}(K, n_i, M_i)$, rejecting duplicate nonces |
| **Nonce-respecting** | Adversary must not repeat nonces under the same key |
| **Forge** | Outputs $(M^*, n^*, T^*)$ |
| **Win** | $\mathrm{Vfy}(K, n^*, M^*, T^*) = 1$ and $(M^*, n^*) \notin Q_{\text{pairs}}$ |
