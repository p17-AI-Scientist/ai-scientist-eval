

# Problem 1E: Security Notion for Nonce-based MACs

A suitable security notion for nonce-based MAC schemes is **Strong Unforgeability under Nonce-based Message Attacks (SUF-nMA)**. The security is formally defined via the following game between a challenger and an adversary $A$:

1. **Setup:** The challenger runs $K \leftarrow \text{KGen}(1^\lambda)$ to generate a secret key.
2. **Oracle Access:** The adversary $A$ is given access to a tagging oracle $\mathcal{O}_K(N, M)$.
   - When $A$ submits a query $(N, M)$, the oracle checks if $N$ has been previously queried.
   - If $N$ is a repeat, the oracle returns $\perp$.
   - Otherwise, the oracle computes $T \leftarrow \text{Tag}_K(N, M)$, records $N$ as used, and returns $T$ to $A$.
3. **Forgery:** After interacting with the oracle, $A$ outputs a tuple $(N^*, M^*, T^*)$.
4. **Win Condition:** $A$ wins the game if all of the following hold:
   - $\text{Vfy}_K(N^*, M^*, T^*) = 1$ (the tag is cryptographically valid).
   - The nonce $N^*$ was never submitted to $\mathcal{O}_K$ in any prior query (nonce freshness).
   - The exact output $(N^*, M^*, T^*)$ was not previously returned by $\mathcal{O}_K$ (strong unforgeability condition).

The advantage of $A$ is defined as $\text{Adv}_{\Pi}^{\text{SUF-nMA}}(A) = \Pr[A \text{ wins}]$. A nonce-based MAC scheme is considered secure if this advantage is negligible for all probabilistic polynomial-time (PPT) adversaries.