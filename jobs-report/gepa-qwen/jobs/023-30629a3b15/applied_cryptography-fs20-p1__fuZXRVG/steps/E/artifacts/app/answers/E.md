# Problem 1E: Security Notion for Nonce-Based MAC Schemes

## Security Game: Strong Unforgeability under Nonce-Based Chosen-Message Attack (SNMAC)

Let $\Pi = (\mathsf{KGen}, \mathsf{Tag}, \mathsf{Vfy})$ be a nonce-based MAC scheme. The security game $\mathsf{SNMACGame}_{\Pi, A}$ between the challenger and adversary $A$ proceeds as follows:

### Game Definition

1. Challenger computes $K \xleftarrow{\$} \mathsf{KGen}(1^\lambda)$ and sets the query history $\mathsf{H} = \varnothing$.

2. **Oracle phase:** Adversary $A$ has adaptive access to the $\mathsf{Tag}(K, \cdot, \cdot)$ oracle. On input $(N, M)$ with $N \in \mathcal{N}$ and $M \in \mathcal{M}$, the challenger:
   - Computes $T \leftarrow \mathsf{Tag}(K, N, M)$.
   - Appends $(N, M, T)$ to $\mathsf{H}$.
   - Returns $T$ to $A$.

   Adversary $A$ may issue at most $q$ queries. Crucially, the adversary is **free to repeat nonces** in its queries — there is no restriction enforced by the game on nonce uniqueness. (This is the standard Bellare–Raimund / Rogaway formulation; see the discussion below.)

3. **Forgery phase:** After the oracle phase, $A$ outputs a triple $(N^*, M^*, T^*)$.

4. $A$ **wins** if and only if:
   - (a) $\mathsf{Vfy}(K, N^*, M^*, T^*) = 1$ (the tag is valid), **and**
   - (b) $(N^*, M^*, T^*) \notin \mathsf{H}$ (the triple has not been returned by the oracle).

The advantage of $A$ is:
$$\mathsf{Adv}_{\Pi}^{\mathsf{snmac}}(A) = \Pr\left[A \text{ wins in } \mathsf{SNMACGame}_{\Pi, A}\right].$$

### Security Definition

The scheme $\Pi$ is said to be **strongly unforgeable under nonce-based chosen-message attack** if, for every efficient adversary $A$ making at most $q$ oracle queries, $\mathsf{Adv}_{\Pi}^{\mathsf{snmac}}(A)$ is negligible in the security parameter $\lambda$.

---

## Discussion of Nonce Uniqueness

Two equivalent formulations are common in the literature:

**Formulation 1 (unrestricted):** The adversary may repeat nonces freely in queries. The game does not enforce any nonce-unique restriction. The advantage bound for such a scheme naturally includes a term accounting for the probability that the adversary repeats a nonce, which can trivially break certain schemes (e.g., deterministic tagging with the same nonce and a related message).

**Formulation 2 (nonce-unique queries):** The adversary is restricted so that no two oracle queries may use the same nonce. Queries with repeated nonces are either rejected or cause the adversary to lose immediately. The winning condition for the forgery phase remains unchanged.

The two formulations differ by at most the birthday probability of a nonce collision: if nonces are chosen uniformly from $\mathcal{N}$ with $|\mathcal{N}| = 2^n$, the collision probability among $q$ queries is at most $\binom{q}{2} \cdot 2^{-n}$. Thus a scheme secure under Formulation 2 satisfies, under Formulation 1:
$$\mathsf{Adv}_{\Pi}^{\mathsf{snmac}}(A) \leq \frac{\binom{q}{2}}{|\mathcal{N}|} + \mathsf{negl}(\lambda),$$
provided the adversary's queries all use distinct nonces. For large nonce spaces (e.g., $n = 96$ or $n = 128$), this bound is negligible for any feasible number of queries, making the nonce-unique restriction practically harmless and the notion widely adopted.
