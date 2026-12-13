# Problem 1B – MAC from Hash Function + PRF

## Construction

Let $H : \mathcal{X}' \rightarrow \mathcal{X}$ and $F : \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$. Define the MAC scheme as:

- **Tag:** For $K \in \{0, 1\}^k$ and $M \in \mathcal{X}'$, set
  $$\text{Tag}(K, M) = F(K, H(M)).$$
- **Verify:** $\text{Vfy}(K, M, t) = [t = F(K, H(M))]$.

---

## Required Property of $H$

$H$ must be **second-preimage resistant**.

Formally: for any efficiently computable adversary $\mathcal{A}$, given a uniformly random $M \in \mathcal{X}'$, it is computationally infeasible to find $M' \neq M$ such that $H(M') = H(M)$.

---

## Justification

The MAC from Part A is strongly unforgeable when the PRF is evaluated directly on the message domain. Here, $H$ compresses or transforms messages from $\mathcal{X}'$ into the PRF domain $\mathcal{X}$. An adversary breaking the strong unforgeability of the composed scheme could succeed in the following way:

- The adversary queries messages $M_1, \dots, M_q$, obtaining tags $t_i = F(K, H(M_i))$.
- The adversary outputs $(M^*, t^*)$ where $M^*$ was **never queried** but $H(M^*) = H(M_j)$ for some $j \in \{1, \dots, q\}$.
- Then $t^* = F(K, H(M^*)) = F(K, H(M_j)) = t_j$, so the tag verifies.
- Since $M^* \neq M_j$, the pair $(M^*, t^*) \neq (M_j, t_j)$, making it a **new** valid pair — a strong forgery.

This attack succeeds precisely whenever the adversary can find a second preimage for any previously queried message. Thus, second-preimage resistance of $H$ is required.

Conversely, if $H$ is second-preimage resistant, any strong forgery $(M^*, t^*)$ must either:
1. Involve a **new** message $M^*$ with **new** hash $H(M^*) \notin \{H(M_1), \dots, H(M_q)\}$, which reduces to breaking the PRF-based MAC on $\mathcal{X}$ (infeasible by Part A); or
2. Be prevented outright, since a second preimage $M^*$ with $H(M^*) = H(M_j)$ is infeasible.

Note: plain collision resistance is insufficient here, because the adversary knows the messages $M_1, \dots, M_q$ and their hashes, and must produce a forgery against one of the *specific* queries — not just find an arbitrary collision. Second-preimage resistance is the precisely matching notion.
