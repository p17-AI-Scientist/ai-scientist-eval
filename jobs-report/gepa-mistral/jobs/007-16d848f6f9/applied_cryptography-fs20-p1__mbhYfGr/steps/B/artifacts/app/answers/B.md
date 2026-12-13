# Problem 1 Question B

To combine the hash function $H$ and the PRF $F$ to build a MAC scheme for messages in $\\mathcal{X}'$, follow these steps:

1. **Hash the Message**: Use the hash function $H$ to map the message $M \in \\mathcal{X}'$ to a message in $\\mathcal{X}$. Specifically, compute $H(M)$. 

2. **Apply the PRF**: Use the PRF $F$ to generate the MAC tag for the hashed message. Specifically, compute $\\text{Tag}(K, M) = F(K, H(M))$. 

### Property of $H$

For the resulting MAC scheme to be strongly unforgeable, the hash function $H$ must be collision-resistant. This means that it should be computationally infeasible to find two different messages $M_1$ and $M_2$ in $\\mathcal{X}'$ such that $H(M_1) = H(M_2)$. Collision resistance ensures that the MAC scheme inherits the security properties of the underlying PRF $F$.