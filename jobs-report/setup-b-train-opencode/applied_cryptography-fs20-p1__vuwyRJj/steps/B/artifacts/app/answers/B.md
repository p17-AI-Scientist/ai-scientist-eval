# Problem 1B: Combining Hash Function and PRF for MAC

To combine the hash function $H$ and the PRF $F$ to build a MAC scheme for messages in $\mathcal{X}'$, we can use the following construction:

1. **Hash the Message**: First, hash the message $M \in \mathcal{X}'$ using the hash function $H$ to obtain a fixed-size output $H(M) \in \mathcal{X}$.
2. **Apply the PRF**: Next, use the PRF $F$ with a secret key $K$ to generate the tag for the hashed message. Specifically, compute $\text{Tag}(K, M) = F(K, H(M))$.

## Property of $H$

For the resulting MAC scheme to be strongly unforgeable, the hash function $H$ must be **collision-resistant**. This means that it should be computationally infeasible to find two distinct messages $M_1$ and $M_2$ in $\mathcal{X}'$ such that $H(M_1) = H(M_2)$. Collision resistance ensures that the PRF $F$ is applied to a unique input for each unique message, preserving the security properties of the PRF.

### Answer to Problem 1B

To summarize, we can combine the hash function $H$ and the PRF $F$ to build a MAC scheme for messages in $\mathcal{X}'$ by first hashing the message and then applying the PRF to the hashed message. The hash function $H$ must be collision-resistant to ensure the resulting MAC scheme is strongly unforgeable.