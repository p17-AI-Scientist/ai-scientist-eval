# Problem 1E: Security Notion for Nonce-Based MAC Schemes

## Security Notion: Strong Unforgeability under Chosen-Message Attack with Nonce Respect (SUF-CMA-NR)

The standard security notion for nonce-based MAC schemes is **strong unforgeability under chosen-message attack**, with the additional constraint that the adversary must **respect nonces**.

---

## Definition: Nonce-Respecting Adversary

Let $\Pi = (\text{KGen}, \text{Tag}, \text{Vfy})$ be a nonce-based MAC scheme. An adversary $A$ is said to be **nonce-respecting** (or **nonce-valid**) if for every key $K$, all queries $(n_i, M_i)$ to the Tag oracle and the forgery query $(n^*, M^*)$ satisfy:

$$\text{For all distinct queries } (n_i, M_i) \neq (n_j, M_j)\text{, we have } n_i \neq n_j.$$

In other words, **no nonce is ever repeated** across any query (both Tag queries and the forgery query). The adversary does not have the option to submit two queries with the same nonce.

---

## The SUF-CMA-NR Game

The security game $\text{SUF}\text{-}\text{CMA}\text{-}\text{NR}(A, \Pi)$ proceeds as follows:

1. **Key generation**: $K \xleftarrow{\$} \text{KGen}(1^\lambda)$.
2. **Query phase**: $A$ has oracle access to $\text{Tag}(K, \cdot, \cdot)$. $A$ may make $q$ adaptive queries $(n_i, M_i)$ for $i = 1, \dots, q$, where each $n_i \in \mathcal{N}$ and $M_i \in \mathcal{M}$. The oracle returns $t_i = \text{Tag}(K, n_i, M_i)$. All nonces $n_i$ must be distinct.
3. **Forgery**: $A$ outputs a pair $(n^*, (M^*, t^*))$, consisting of a nonce, a message, and a tag.
4. **Winning condition**: $A$ wins if **all** of the following hold:
   - (a) $\text{Vfy}(K, n^*, M^*, t^*) = 1$ (the tag is valid),
   - (b) $(n^*, M^*)$ was **not** among the queried pairs $\{(n_i, M_i)\}_{i=1}^q$, and
   - (c) if $n^* = n_j$ for some $j \in \{1, \dots, q\}$, then $M^* \neq M_j$ **and** $t^* \neq t_j$. (Note: Condition (c) would never be triggered by a nonce-respecting adversary's forgery alone since no $n^*$ can equal any $n_j$ by the nonce-respecting requirement. However, this clause is stated for completeness and to capture strong unforgeability in case nonces could be repeated.)

Since $A$ is required to be nonce-respecting, condition (c) is vacuous, and the winning condition simplifies to:

- $\text{Vfy}(K, n^*, M^*, t^*) = 1$ **and** $(n^*, M^*) \notin \{(n_1, M_1), \dots, (n_q, M_q)\}$.

---

## Advantage

The **SUF-CMA-NR advantage** of adversary $A$ against scheme $\Pi$ is:

$$\text{SUF}\text{-}\text{CMA}\text{-}\text{NR}\text{-}\text{adv}[A, \Pi] = \Pr\left[\text{SUF}\text{-}\text{CMA}\text{-}\text{NR}(A, \Pi)\text{ outputs } 1\right],$$

where the probability is over the choice of $K$, the internal randomness of $\text{Tag}$ and $\text{Vfy}$, and $A$'s coins.

---

## Security Definition

A nonce-based MAC scheme $\Pi$ is **secure** if for all probabilistic polynomial-time (PPT), nonce-respecting adversaries $A$:

$$\text{SUF}\text{-}\text{CMA}\text{-}\text{NR}\text{-}\text{adv}[A, \Pi] \leq \text{negl}(\lambda),$$

where $\text{negl}(\cdot)$ is a negligible function.

---

## Why This Notion Is Suitable

1. **Reflects real-world constraints**: In practice, protocols ensure nonces are never repeated (e.g., via counters or random generation with large enough nonces). Requiring nonces to be respected matches this operational reality.

2. **Strong unforgeability**: The definition requires that even an adversary who has seen tags for $(n, M)$ cannot produce a *new* valid tag for the *same* $(n, M)$ pair (this is the "strong" part). Combined with nonce uniqueness, this means the adversary cannot forge for any unseen nonce-message pair.

3. **Excludes trivial attacks**: Without the nonce-respecting requirement, an adversary could repeat a nonce and trivially verify/forge tags. Restricting to nonce-respecting adversaries eliminates these trivial attacks while still capturing meaningful security guarantees.

4. **Composability**: This notion is sufficient for security proofs in protocols that manage nonces correctly (e.g., TLS 1.3, IPsec). If the nonce management layer guarantees uniqueness, the underlying MAC scheme's security follows from SUF-CMA-NR.
