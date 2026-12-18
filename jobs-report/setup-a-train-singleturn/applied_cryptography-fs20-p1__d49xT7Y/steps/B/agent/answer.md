To construct a MAC scheme for messages in $\mathcal{X}'$ using the hash function $H$ and the PRF $F$, we can proceed as follows:

1. **MAC Scheme Construction**:
   - **Key Generation**: Generate a key $K \in \{0, 1\}^k$ for the PRF $F$.
   - **Tagging Algorithm**: For a message $M' \in \mathcal{X}'$, compute the tag as $\text{Tag}(K, M') = F(K, H(M'))$.

2. **Verification Algorithm**: To verify a tag $T$ for a message $M'$, compute $F(K, H(M'))$ and check if it matches $T$.

**Required Property of $H$**:
For the resulting MAC scheme to be strongly unforgeable, the hash function $H$ must be **collision-resistant**. This means that it should be computationally infeasible for an adversary to find two distinct messages $M'_1, M'_2 \in \mathcal{X}'$ such that $H(M'_1) = H(M'_2)$. Collision resistance ensures that the PRF $F$ is applied to unique inputs for distinct messages, preserving the strong unforgeability of the MAC scheme.
