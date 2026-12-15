# Problem 1, Question B

To combine the hash function $H$ and the PRF $F$ to build a MAC scheme for messages in $\\mathcal{X}'$, we follow these steps:

1. **Define the MAC Scheme:**
   - Given a hash function $H: \\mathcal{X}' \\rightarrow \\mathcal{X}$ and a PRF $F: \\{0, 1\}^k \\times \\mathcal{X} \\rightarrow \\mathcal{T}$, we can define the MAC scheme as follows:
     - For a key $K \\in \\{0, 1\}^k$ and a message $M \\in \\mathcal{X}'$, compute the tag as $\\text{Tag}(K, M) = F(K, H(M))$.

2. **Property of $H$:**
   - For the resulting MAC scheme to be strongly unforgeable, we require that $H$ is a collision-resistant hash function. This means that it should be computationally infeasible to find two distinct messages $M_1$ and $M_2$ in $\\mathcal{X}'$ such that $H(M_1) = H(M_2)$.

3. **Security Argument:**
   - The security of the MAC scheme relies on the collision resistance of $H$ and the security of the PRF $F$. If $H$ is collision-resistant, then the probability of two different messages hashing to the same value is negligible. This ensures that the PRF $F$ is applied to unique inputs for each unique message, preserving the security properties of the PRF.
