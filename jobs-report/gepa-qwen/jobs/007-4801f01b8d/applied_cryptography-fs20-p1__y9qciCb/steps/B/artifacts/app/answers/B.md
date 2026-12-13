# Problem 1B — Hash-then-MAC Construction

## Construction

Let $H: \mathcal{X}' \to \mathcal{X}$ be a hash function and $F: \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ be a pseudorandom function. We build a MAC scheme for messages $M \in \mathcal{X}'$ as follows:

- **Key generation:** Sample $K \xleftarrow{\$} \{0,1\}^k$.
- **Tagging:** For $M \in \mathcal{X}'$, compute
  $$\operatorname{Tag}(K, M) = F(K, H(M)).$$
- **Verification:** Given $(K, M, \tau)$, accept if and only if $\tau = F(K, H(M))$.

This is the standard **hash-then-MAC** paradigm: first hash the message into the domain of the PRF, then apply the PRF-based MAC from Part A.

---

## Required Property of $H$

$H$ must be **collision-resistant**.

That is, there is no efficient algorithm that, given $H$, can find two distinct messages $M, M' \in \mathcal{X}'$ such that $M \neq M'$ and $H(M) = H(M')$, except with negligible probability.

---

## Justification

### Why collision resistance is necessary

Suppose $H$ is *not* collision-resistant, meaning an adversary $\mathcal{D}$ can efficiently find a collision: distinct $M \neq M'$ such that $H(M) = H(M')$. Then the resulting MAC scheme is trivially broken:

1. The forger queries the tagging oracle on $M$ and receives $\tau = F(K, H(M))$.
2. The forger outputs the forgery $(M', \tau)$.
3. Verification accepts because:
   $$F(K, H(M')) = F(K, H(M)) = \tau,$$
   since $H(M) = H(M')$ by the collision.
4. The forgery is valid and *new*, because the pair $(M', \tau)$ was never output by the oracle (only $M$ was queried, and $M' \neq M$).

Thus, without collision resistance of $H$, the MAC is not strongly unforgeable — even against an adversary with zero PRF advantage.

### Why collision resistance is sufficient (intuition)

If $H$ is collision-resistant, then for any efficient forger $\mathcal{A}$, the probability that $\mathcal{A}$ produces a valid forgery $(M^*, \tau^*)$ where $H(M^*) = H(M_i)$ for some previously queried $M_i$ is negligible (this would constitute a collision in $H$). Therefore, with overwhelming probability, $H(M^*)$ is a *fresh* input to the PRF, and the reduction from Part A applies: distinguishing $F(K, \cdot)$ from a random function is hard.

### Security bound (summary)

If $\mathcal{A}$ makes $q$ tag queries, there exist adversaries $\mathcal{B}$ (a PRF distinguisher) and $\mathcal{D}$ (a collision finder) such that:

$$\operatorname{Adv}_{\text{MAC}}^{\text{suf-cma}}(\mathcal{A}) \;\leq\; \operatorname{Adv}_{\text{PRF}}(\mathcal{B}) \;+\; \operatorname{Adv}_{\text{CR}}(\mathcal{D}) \;+\; \frac{1}{|\mathcal{T}|}$$

where $\mathcal{B}$ makes $q+1$ oracle queries, and $\operatorname{Adv}_{\text{CR}}(\mathcal{D})$ is the collision-finding advantage of $\mathcal{D}$ against $H$.
