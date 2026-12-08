

A suitable security notion for a nonce-based MAC scheme is **Strong Unforgeability under Nonce-based Chosen Message Attacks (SUF-CMA-NC)**.

**Definition:**
Let $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ be a nonce-based MAC scheme. The security of $\Pi$ under the SUF-CMA-NC notion is defined by the following experiment involving an adversary $A$:

1.  **Key Generation:** The challenger computes $K \leftarrow \text{KGen}()$.
2.  **Tag Oracle Queries:** The adversary $A$ has access to a $\text{Tag}$ oracle. $A$ can submit queries of the form $(N_i, M_i)$, where $N_i$ is a nonce and $M_i$ is a message. The oracle returns $T_i = \text{Tag}(K, N_i, M_i)$.
    *   **Unicity Constraint:** $A$ must ensure that all nonces $N_i$ in its queries are distinct. Let $\mathcal{N}_{tag} = \{N_1, \dots, N_q\}$ be the set of nonces queried to the tag oracle.
3.  **Forgery:** The adversary outputs a tuple $(N^*, M^*, T^*)$.
4.  **Winning Condition:** The adversary $A$ wins if:
    *   $\text{Vfy}(K, N^*, M^*, T^*) = 1$ (The tag is valid for the message and nonce).
    *   $N^* \notin \mathcal{N}_{tag}$ (The nonce $N^*$ has not been used in any previous tag query).
    *   $(M^*, T^*)$ is a "new" pair, meaning the pair was not output by the Tag oracle for the nonce $N^*$. (Note: Since $N^*$ is required to be new, this condition is automatically satisfied for any deterministic scheme, but is formally part of the strong unforgeability definition).

This notion ensures that an adversary cannot produce a valid authentication tag for any message under a nonce that has not been previously used by the honest user, preventing both existential and strong forgeries under the nonce-usage constraint.