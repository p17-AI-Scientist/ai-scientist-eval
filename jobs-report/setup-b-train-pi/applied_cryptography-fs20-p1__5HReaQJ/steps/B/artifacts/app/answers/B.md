### Combining $H$ and $F$ to Build a MAC Scheme

To build a MAC scheme for messages in $\mathcal{X}'$ using the hash function $H$ and the PRF $F$, we can follow these steps:

1. **Hash the Message**: First, hash the message $M \in \mathcal{X}'$ using the hash function $H$ to obtain a fixed-size output $H(M) \in \mathcal{X}$. This step ensures that messages of arbitrary length are mapped to a fixed-size domain $\mathcal{X}$.
2. **Apply the PRF**: Next, apply the PRF $F$ to the hashed message $H(M)$ using the secret key $K$ to generate the tag. Specifically, the tag is computed as $\text{Tag}(K, M) = F(K, H(M))$.

#### Property Required of $H$
For the resulting MAC scheme to be strongly unforgeable, the hash function $H$ must be **collision-resistant**. A collision-resistant hash function ensures that it is computationally infeasible to find two distinct messages $M_1$ and $M_2$ in $\mathcal{X}'$ such that $H(M_1) = H(M_2)$. This property is crucial because it prevents an adversary from creating a valid tag for a new message by finding a collision with a previously tagged message.

#### Explanation
- **Collision Resistance**: If $H$ is collision-resistant, then the probability of an adversary finding two messages with the same hash value is negligible. This ensures that the PRF $F$ is applied to unique inputs for each unique message, maintaining the security of the MAC scheme.
- **Strong Unforgeability**: The combination of a collision-resistant hash function $H$ and a secure PRF $F$ ensures that the resulting MAC scheme is strongly unforgeable. An adversary cannot forge a valid tag for a new message without knowledge of the secret key $K$.