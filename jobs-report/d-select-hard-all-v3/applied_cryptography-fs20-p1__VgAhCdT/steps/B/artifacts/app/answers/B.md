# Problem 1B — MAC from Hash-then-PRF

## Construction

Given the PRF $F: \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ from part A and a hash function $H: \mathcal{X}' \rightarrow \mathcal{X}$, we build the MAC scheme $\Pi' = (\text{KeyGen}, \text{Tag}', \text{Verify}')$ for messages in $\mathcal{X}'$ as follows:

- **KeyGen**: Sample $K \xleftarrow{R} \{0, 1\}^k$ exactly as in the original scheme.
- **Tag'**$(K, M) = F(K, H(M))$ for $M \in \mathcal{X}'$.
- **Verify'**$(K, M, t) = 1 \iff t = F(K, H(M))$.

This is the standard **hash-then-MAC** construction: the long message $M \in \mathcal{X}'$ is first reduced to a short value $H(M) \in \mathcal{X}$, which is then fed into the PRF-based MAC.

---

## Required Property of $H$: Collision Resistance

The MAC scheme $\Pi'$ is strongly unforgeable under chosen-message attacks **provided that $H$ is collision resistant**.

---

## Reasoning

### Why collision resistance is sufficient

Assume $H$ is collision resistant and that $F$ is a secure PRF. We show that any strong forger against $\Pi'$ can be used to either break the PRF security of $F$ or find a collision in $H$, both of which are assumed infeasible.

Suppose an adversary $\mathcal{A}'$ produces a valid strong forgery $(M^*, t^*)$ for $\Pi'$, meaning $t^* = F(K, H(M^*))$ and $(M^*, t^*)$ was never returned by the tag oracle. Let us distinguish two cases:

- **Case 1: $M^*$ was queried to the tag oracle.** Then for some queried message $M_q$, the oracle returned $(M_q, t_q) = (M_q, F(K, H(M_q)))$. Since $(M^*, t^*) \ne (M_q, t_q)$ as message-tag pairs but both tags are valid, we must have $M^* \ne M_q$ but $t^* = t_q$, which means $F(K, H(M^*)) = F(K, H(M_q))$. Since $F(K, \cdot)$ behaves like a random function (by PRF security), a collision in its output on two distinct inputs $H(M^*)$ and $H(M_q)$ occurs with negligible probability $1/|\mathcal{T}|$. More directly, we have $H(M^*) \ne H(M_q)$ (since $F(K, \cdot)$ is a PRF, distinct inputs produce distinct outputs with overwhelming probability).

- **Case 2: $M^*$ was not queried to the tag oracle.** Then $H(M^*)$ is a new input to the PRF $F(K, \cdot)$. By the PRF security of $F$ (part A), the tag for this new input is unpredictable, so the adversary cannot produce a valid tag with non-negligible probability.

But there is a subtler attack specific to the hash-then-MAC construction: if the adversary finds a **collision** in $H$, say $M_1 \ne M_2$ with $H(M_1) = H(M_2)$, then $\text{Tag}'(K, M_1) = \text{Tag}'(K, M_2)$. The adversary queries the tag oracle on $M_1$, receives $t = F(K, H(M_1))$, and outputs $(M_2, t)$ as a forgery. This is a valid strong forgery because:
  - **Correctness**: $F(K, H(M_2)) = F(K, H(M_1)) = t$, so the tag is valid for $M_2$.
  - **Newness**: The tag oracle output $(M_1, t)$, not $(M_2, t)$, and since $M_1 \ne M_2$, the pair $(M_2, t)$ is new.

Thus, a collision in $H$ immediately enables a strong forgery. Therefore, collision resistance of $H$ is **necessary**.

Conversely, if $H$ is collision resistant, no efficient adversary can find $M_1 \ne M_2$ with $H(M_1) = H(M_2)$, eliminating this attack. Combined with the PRF security of $F$, the resulting scheme is strongly unforgeable. Formally, the security of $\Pi'$ reduces to both:
1. The collision resistance of $H$: if an adversary finds a collision in $H$, they can forge; if they cannot, the construction is as secure as the underlying PRF.
2. The PRF security of $F$: by part A, the PRF-based MAC is strongly unforgeable with advantage bounded by $\operatorname{Adv}_F^{\text{prf}} + 1/|\mathcal{T}|$.

By a standard hybrid argument, an adversary $\mathcal{B}$ against $\Pi'$ can be used to construct either:
- A collision finder for $H$, or
- A PRF distinguisher for $F$.

Hence, as long as $H$ is collision resistant and $F$ is a secure PRF, $\Pi'$ is strongly unforgeable under chosen-message attacks.

---

## Summary

| Component | Requirement |
|-----------|------------|
| $F$ | Secure PRF (as assumed in part A) |
| $H$ | **Collision resistant** |

The combined MAC scheme is:

$$
\boxed{\;\text{Tag}'(K, M) = F(K, H(M))\; \text{for } M \in \mathcal{X}'\;}
$$

With collision-resistant $H$ and a secure PRF $F$, this scheme is strongly unforgeable under chosen-message attacks. $\hfill\square$
