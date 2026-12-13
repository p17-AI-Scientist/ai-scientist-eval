# Problem 1, Question B: Combining Hash Function and PRF for MAC

To build a MAC scheme for messages in $\mathcal{X}'$ using the hash function $H : \mathcal{X}' \rightarrow \mathcal{X}$ and the PRF $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$, we can use the following construction:

## Construction

1. **Key Generation**: Choose a random key $K \in \{0, 1\}^k$.

2. **Tagging**: For a message $M \in \mathcal{X}'$, compute the tag as follows:
   - Compute the hash $H(M)$.
   - Compute the tag $T = F(K, H(M))$.

3. **Verification**: For a message-tag pair $(M, T)$, verify as follows:
   - Compute $H(M)$.
   - Compute $F(K, H(M))$ and check if it matches $T$.

## Required Property of $H$

For the resulting MAC scheme to be strongly unforgeable, the hash function $H$ must be collision-resistant. That is, it should be computationally infeasible to find two distinct messages $M_1, M_2 \in \mathcal{X}'$ such that $H(M_1) = H(M_2)$.

## Explanation

The collision resistance of $H$ ensures that it is hard to find two different messages that hash to the same value. This property is crucial for the security of the MAC scheme because it prevents an adversary from creating a valid tag for a new message by finding a collision with a previously tagged message. The PRF $F$ then provides the security of the MAC scheme for the hashed messages, as shown in part A.