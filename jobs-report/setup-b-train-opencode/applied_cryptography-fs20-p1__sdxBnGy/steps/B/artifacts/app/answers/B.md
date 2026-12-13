# Problem 1B — MAC for Messages from $\mathcal{X}'$ via Hash-and-MAC

## Construction

Given a hash function $H : \mathcal{X}' \to \mathcal{X}$ and the PRF-based MAC from part (a) using $F : \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$, we define the MAC scheme $\Pi' = (\text{KeyGen}, \text{Tag}', \text{Verify}')$ for messages in $\mathcal{X}'$ as follows:

- **KeyGen:** Choose $K \xleftarrow{\$} \{0,1\}^k$.
- **Tag'($K, M'$):** For $M' \in \mathcal{X}'$, compute $m = H(M')$ and output $T = F(K, m)$.
- **Verify'($K, M', T$):** Recompute $m = H(M')$; output $1$ iff $T = F(K, m)$.

This is the standard **hash-then-MAC** (or "hash-then-PRF") construction.

---

## Required Property of $H$

**$H$ must be collision-resistant.**

That is, no efficient adversary can find two distinct messages $M'_1, M'_2 \in \mathcal{X}'$ such that $H(M'_1) = H(M'_2)$ except with negligible probability.

---

## Reasoning

We argue by case analysis on a forger $\mathcal{A}'$ against $\Pi'$ in the SUF-CMA model:

In the ideal world (replacing $F_K$ with a random function $f : \mathcal{X} \to \mathcal{T}$), the adversary $\mathcal{A}'$ queries messages $M'_1, \dots, M'_q$ and receives $T_i = f(H(M'_i))$. It then outputs a forgery $(M'^*, T^*)$. There are two cases:

1. **$H(M'^*)$ is fresh** — i.e., $H(M'^*) \neq H(M'_i)$ for all $i \in \{1, \dots, q\}$.
   Then $f(H(M'^*))$ is uniformly distributed in $\mathcal{T}$ and independent of all the tags $T_i$ received by $\mathcal{A}'$. Hence $\Pr[T^* = f(H(M'^*))] \leq 1/|\mathcal{T}|$.

2. **$H(M'^*)$ collides with a previously seen hash** — i.e., $H(M'^*) = H(M'_i)$ for some $i$, but $M'^* \neq M'_i$.
   Then $f(H(M'^*)) = f(H(M'_i)) = T_i$. The adversary could simply output $(M'^*, T_i)$, which is valid (since $T_i = f(H(M'^*))$) and new (since $M'^* \neq M'_i$). This constitutes a strong forgery.

If $H$ is collision-resistant, case 2 occurs with negligible probability, because producing such a collision would break the collision resistance of $H$. Therefore, the overall success probability of $\mathcal{A}'$ in the ideal world is negligible, and by reducing to the PRF security of $F$ (as in part (a)), $\Pi'$ is strongly unforgeable.
