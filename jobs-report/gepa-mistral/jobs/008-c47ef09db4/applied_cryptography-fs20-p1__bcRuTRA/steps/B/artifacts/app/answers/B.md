# Problem 1, Question B

## MAC Scheme Construction

Given a hash function $H: \mathcal{X}' \rightarrow \mathcal{X}$ and a pseudorandom function (PRF) $F: \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$, we can construct a Message Authentication Code (MAC) scheme for messages in $\mathcal{X}'$ as follows:

For a key $K \in \{0, 1\}^k$ and a message $M \in \mathcal{X}'$, the tag is defined as:
$$\text{Tag}(K, M) = F(K, H(M))$$\n
## Property of $H$

For the resulting MAC scheme to be strongly unforgeable, the hash function $H$ must be collision-resistant. This means that it should be computationally hard to find two different messages $M_1$ and $M_2$ in $\mathcal{X}'$ such that $H(M_1) = H(M_2)$.

A collision-resistant hash function ensures that the probability of two different messages producing the same hash value is negligible. This property is crucial for the security of the MAC scheme, as it prevents an adversary from forging a valid tag for a new message by finding a collision.