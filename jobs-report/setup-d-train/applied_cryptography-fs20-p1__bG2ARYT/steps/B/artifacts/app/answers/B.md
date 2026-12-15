# Question B – MAC Construction using a Hash Function

**Construction**

Let
- $H : \mathcal{X}' \rightarrow \mathcal{X}$ be a (public) hash function,
- $F : \{0,1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ be the PRF from part A.

The MAC scheme for messages $M \in \mathcal{X}'$ is defined as follows:

1. **Key generation** – Sample a secret key $K \gets \{0,1\}^k$ (the same key that would be used with $F$).
2. **Tag** – For a message $M \in \mathcal{X}'$, compute the tag
   $$\text{Tag}(K, M) \;=\; F\bigl(K,\, H(M)\bigr).$$
3. **Verify** – Given a purported pair $(M, T)$, accept iff
   $$T \;=\; F\bigl(K,\, H(M)\bigr).$$

In other words we first hash the message into the domain $\mathcal{X}$ of the PRF and then apply the PRF‑based MAC from part A to the hash value.

**Required property of $H$**

To retain *strong* unforgeability, the hash function must be **collision‑resistant** (i.e., it should be computationally infeasible to find distinct $M_0, M_1 \in \mathcal{X}'$ such that $H(M_0)=H(M_1)$).  If an adversary could obtain a valid tag for $M_0$ and then output $(M_1, T)$ with the same tag, that would constitute a successful strong forgery.  Collision resistance guarantees that any such pair would require a collision in $H$, which is assumed hard.  Consequently, any forgery must involve a new hash value, and the security reduction to the PRF $F$ (as proved in part A) remains valid.

*No proof is required; only the construction and the required property are stated.*