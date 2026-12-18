

**Security Notion: Nonce-Based Unforgeability under Chosen Message Attacks (NUNF-CMA)**

A nonce-based MAC scheme $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ is considered secure if it satisfies *nonce-based unforgeability*. This is formally defined via a security game between a challenger and a probabilistic polynomial-time (PPT) adversary $\mathcal{A}$:

1. **Key Setup**: The challenger runs $K \leftarrow \text{KGen}(1^\lambda)$ and initializes a set $\mathcal{N}_{\text{used}} \leftarrow \emptyset$.
2. **Tag Query**: $\mathcal{A}$ may adaptively query a $\text{Tag}$ oracle with pairs $(M_i, N_i)$ and receives $T_i \leftarrow \text{Tag}(K, M_i, N_i)$. The challenger records $N_i \in \mathcal{N}_{\text{used}}$.
3. **Verification Query (Optional)**: $\mathcal{A}$ may query a $\text{Vfy}$ oracle with triples $(M, N, T)$ and receives $1$ if $\text{Vfy}(K, M, N, T) = 1$, and $0$ otherwise. (The definition is equivalent whether or not this oracle is provided to $\mathcal{A}$.)
4. **Output**: $\mathcal{A}$ outputs a candidate forgery $(M^*, N^*, T^*)$.
5. **Winning Condition**: $\mathcal{A}$ wins the game if $\text{Vfy}(K, M^*, N^*, T^*) = 1$ and $N^* \notin \mathcal{N}_{\text{used}}$. In other words, the adversary produces a valid authentication tag for a *fresh* nonce that was not previously submitted to the $\text{Tag}$ oracle.

The advantage of $\mathcal{A}$ is defined as:
$$\text{Adv}_{\Pi}^{\text{nunf}}(\mathcal{A}) = \Pr[\mathcal{A} \text{ wins the above game}]$$

The scheme is said to be secure if for all PPT adversaries $\mathcal{A}$, $\text{Adv}_{\Pi}^{\text{nunf}}(\mathcal{A})$ is a negligible function in the security parameter $\lambda$.

**Why this notion is suitable:** This definition captures the exact security guarantee expected from nonce-based authentication: an attacker who has legitimately observed tags for various nonces must not be able to forge a tag under any *new* nonce. It aligns with the operational requirement that honest implementers never reuse nonces, while rigorously preventing adversaries from exploiting the scheme under nonce-respecting usage patterns.