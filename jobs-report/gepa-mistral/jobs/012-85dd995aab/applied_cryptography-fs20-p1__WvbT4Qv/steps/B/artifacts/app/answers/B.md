# Problem 1, Question B: Combining Hash Function and PRF to Build a MAC Scheme

## Combining $H$ and $F$

To build a MAC scheme for messages in $\\mathcal{X}'$, we can use the hash function $H$ to hash the message and then apply the PRF $F$ to the hashed message. The Tag algorithm is defined as follows:

$$\\text{Tag}(K, M) = F(K, H(M))$$  

where:
- $K$ is the key.
- $M$ is the message in $\\mathcal{X}'$.
- $H(M)$ is the hash of the message.
- $F(K, H(M))$ is the PRF applied to the key and the hashed message.

## Property of $H$

For the resulting MAC scheme to be strongly unforgeable, the hash function $H$ must be collision-resistant. A collision-resistant hash function ensures that it is computationally infeasible to find two distinct inputs that hash to the same output. This property is crucial because it prevents an adversary from creating different messages that produce the same hash, which could potentially lead to a valid tag for a new message.
