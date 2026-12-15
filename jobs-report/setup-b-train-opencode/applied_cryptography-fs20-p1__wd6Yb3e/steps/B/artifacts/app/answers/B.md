# Problem 1B — PRF-Based MAC with Hashing

## Construction

Given:
- A PRF $F: \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ (secure in the sense of Part A).
- A hash function $H: \mathcal{X}' \to \mathcal{X}$.

Define the MAC scheme $\Pi = (\text{Gen}, \text{Tag}, \text{Verify})$ for messages in $\mathcal{X}'$ as follows:

- **Key generation:** Choose $K \xleftarrow{\$} \{0,1\}^k$ uniformly.
- **Tag:** For $M \in \mathcal{X}'$, $\text{Tag}(K, M) = F(K, H(M))$.
- **Verify:** $\text{Verify}(K, M, T) = 1$ iff $T = F(K, H(M))$.

---

## Required Property of $H$

The hash function $H$ must be **collision-resistant** (i.e., a **collision-resistant hash function, CRHF**).

Specifically, it must be computationally infeasible for any PPT adversary to find two distinct messages $M, M' \in \mathcal{X}'$ such that $M \neq M'$ and $H(M) = H(M')$.

---

## Reasoning

Recall from Part A that the raw PRF-based MAC is strongly unforgeable when $F(K, \cdot)$ is a secure PRF. With the hash applied, the tag becomes $F(K, H(M))$.

We argue that collision resistance of $H$ is sufficient for strong unforgeability of the composed scheme.

Consider an adversary $\mathcal{A}$ attacking the composed MAC. Suppose $\mathcal{A}$ outputs a forged pair $(M^*, T^*)$, meaning $\text{Verify}(K, M^*, T^*) = 1$ (i.e., $T^* = F(K, H(M^*))$) and $(M^*, T^*)$ was never returned by the Tag oracle.

There are two cases:

1. **$M^*$ was never queried and $H(M^*) \neq H(M_i)$ for all previously queried messages $M_i$.** Then $H(M^*)$ is a fresh input to $F$, and the pair $(H(M^*), T^*)$ is a forgery against the PRF-based MAC on domain $\mathcal{X}$. By the result of Part A, this happens with probability at most $\text{PRF}(\mathcal{B}) + 1/|\mathcal{T}|$, which is negligible for a secure PRF.

2. **$H(M^*) = H(M_i)$ for some previously queried $M_i$.** Then $T^* = F(K, H(M^*)) = F(K, H(M_i)) = T_i$, so the forged pair is $(M^*, T_i)$ with $M^* \neq M_i$. This violates strong unforgeability (even though it is an existentially forgery, i.e., the same tag for a new message). The probability of such a collision occurring depends on the adversary's ability to find a collision for $H$. If $H$ is collision-resistant, then finding $M^* \neq M_i$ with $H(M^*) = H(M_i)$ is computationally infeasible, and thus this case occurs with negligible probability.

Therefore, the composed scheme is strongly unforgeable provided that:
- $F$ is a secure PRF (giving negligible advantage in Case 1), and
- $H$ is collision-resistant (giving negligible advantage in Case 2).

---

## Remark

Collision resistance is essential. If $H$ were not collision-resistant, an adversary could efficiently find $M \neq M'$ with $H(M) = H(M')$, query $\text{Tag}(K, M')$ to obtain $T'$, and then trivially forge $(M, T')$ — a valid tag for a *different* message. This breaks strong unforgeability, since the pair $(M, T')$ was never produced by the oracle (the oracle produced $(M', T')$, not $(M, T')$), yet verifies correctly.
