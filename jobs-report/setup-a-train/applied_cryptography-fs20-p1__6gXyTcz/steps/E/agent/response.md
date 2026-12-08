

```markdown
# Problem 1, Question E: Security Notion for Nonce-Based MAC

## Security Notion: NU-SUF-CMA

The standard security notion for a nonce-based MAC scheme is **Nonce-Based Strong Unforgeability under Chosen Message Attack (NU-SUF-CMA)**.

### The Security Game
Let $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ be a nonce-based MAC scheme. The security game between a challenger and an adversary $A$ is defined as follows:

1.  **Setup:** The challenger generates a key $K \xleftarrow{R} \text{KGen}(1^\lambda)$.
2.  **Queries:** The adversary $A$ is given adaptive access to a tagging oracle $\text{Tag}(N, M)$.
    *   $A$ can query any pair $(N_i, M_i)$ where $N_i$ is a nonce and $M_i$ is a message.
    *   The oracle returns $T_i \leftarrow \text{Tag}(K, N_i, M_i)$.
    *   **Constraint:** The adversary is not allowed to query a pair $(N_j, M_j)$ where $N_j$ has been used in a previous query $(N_i, M_i)$ with $M_i \neq M_j$. (i.e., a nonce must be unique to a specific message).
3.  **Forgery:** The adversary outputs a tuple $(M^*, N^*, T^*)$.
4.  **Winning Condition:** $A$ wins if:
    *   $\text{Vfy}(K, N^*, M^*, T^*) = 1$ (the tag is valid).
    *   The pair $(M^*, N^*)$ is distinct from all pairs $(N_i, M_i)$ queried to the oracle. This covers both cases where $M^*$ is a completely new message, and where $M^*$ is a previously seen message but paired with a new nonce $N^*$.

### Advantage
The advantage of the adversary $A$ is defined as:
$$ \text{Adv}_{A}^{\text{nu-suf-cma}} = \Pr[A \text{ wins the game}] $$

The scheme is considered secure if for all probabilistic polynomial-time (PPT) adversaries $A$, the advantage $\text{Adv}_{A}^{\text{nu-suf-cma}}$ is negligible.
```