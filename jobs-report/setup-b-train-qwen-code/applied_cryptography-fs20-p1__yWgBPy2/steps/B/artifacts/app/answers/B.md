# Problem 1, Question B: Combining Hash Function and PRF for MAC

## Construction

To build a MAC scheme for messages in $\mathcal{X}'$ using the hash function $H$ and the PRF $F$, follow these steps:

1. **Hash the Message:**
   - Apply the hash function $H$ to the message $M \in \mathcal{X}'$ to obtain a fixed-size output $H(M) \in \mathcal{X}$.

2. **Apply the PRF:**
   - Use the PRF $F$ with a key $K$ to generate the tag from the hashed message. Specifically, compute the tag as:
     $$\n     \text{Tag}(K, M) = F(K, H(M))\n     $$

## Property Required of $H$

For the resulting MAC scheme to be strongly unforgeable, the hash function $H$ must be **collision-resistant**. This means that it should be computationally infeasible for an adversary to find two distinct messages $M_1$ and $M_2$ in $\mathcal{X}'$ such that $H(M_1) = H(M_2)$.

## Explanation

- **Collision Resistance:**
  - If $H$ is not collision-resistant, an adversary could potentially find two different messages that hash to the same value. This could allow the adversary to forge a MAC tag for a new message by reusing a tag from a previously seen message, compromising the security of the MAC scheme.

- **Strong Unforgeability:**
  - By ensuring that $H$ is collision-resistant, we prevent adversaries from creating valid tags for new messages without access to the tagging oracle. This property, combined with the security of the PRF $F$, ensures that the MAC scheme is strongly unforgeable.
