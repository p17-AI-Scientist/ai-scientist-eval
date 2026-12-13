# Problem 1, Question B: Combining Hash Function and PRF for MAC

To build a MAC scheme for messages in $\mathcal{X}'$ using the hash function $H: \mathcal{X}' \rightarrow \mathcal{X}$ and the PRF $F: \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$, we can proceed as follows:

## Construction

Define the MAC scheme as:
$$\n\text{Tag}(K, M) = F(K, H(M))\n$$\nwhere:
- $K$ is the secret key
- $M$ is the message from $\mathcal{X}'$
- $H(M)$ is the hash of the message
- $F(K, H(M))$ is the PRF applied to the key and the hash

## Required Property of $H$

For the resulting MAC scheme to be strongly unforgeable, we require that $H$ is a collision-resistant hash function. Specifically, $H$ should satisfy the following property:

**Collision Resistance**: It should be computationally infeasible for an adversary to find two distinct messages $M_1, M_2 \in \mathcal{X}'$ such that $H(M_1) = H(M_2)$.

This property ensures that different messages are mapped to different values in $\mathcal{X}$ with high probability, preserving the security of the underlying PRF $F$ and thus the strong unforgeability of the MAC scheme.
