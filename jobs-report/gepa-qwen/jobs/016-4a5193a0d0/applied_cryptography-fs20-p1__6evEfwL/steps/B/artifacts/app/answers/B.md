# Problem 1B — Hash-Based MAC Construction

## 1. Construction

Given a PRF $F: \{0,1\}^k \times \mathcal{X} \to \mathcal{T}$ (from part A) and a hash function $H: \mathcal{X}' \to \mathcal{X}$, we define the MAC scheme $\Pi = (\mathrm{Gen}, \mathrm{Tag}, \mathrm{Ver})$ for messages in $\mathcal{X}'$ as follows:

- **$\mathrm{Gen}(1^\lambda)$:** Output $K \xleftarrow{\$} \{0,1\}^k$.
- **$\mathrm{Tag}(K, M)$ for $M \in \mathcal{X}'$:** Output $F(K, H(M))$.
- **$\mathrm{Ver}(K, M, T)$:** Accept if and only if $T = F(K, H(M))$.

The resulting tag for a message $M$ is:
$$\boxed{\displaystyle \mathrm{Tag}(K, M) = F(K, H(M))}$$

This is the standard **hash-then-MAC** (or **hash-then-PRF**) construction.

---

## 2. Required Property of $H$

The hash function $H$ must be **collision-resistant**. More precisely, it suffices that $H$ is **second preimage-resistant**.

**Collision resistance** means: for any probabilistic polynomial-time adversary $C$, the probability that $C$ outputs a pair $(M, M')$ with $M \neq M'$ and $H(M) = H(M')$ is negligible.

**Second preimage resistance** (which is implied by collision resistance) means: given a random message $M$, it is computationally infeasible to find $M' \neq M$ such that $H(M') = H(M)$.

---

## 3. Justification

The MAC scheme is deterministic (the same message always produces the same tag), so strong unforgeability is equivalent to standard unforgeability under chosen-message attack (EUF-CMA). An adversary can break the scheme via two attack vectors:

### Attack Vector 1: Direct tag guessing

The adversary queries messages $M_1, \dots, M_q$ and receives tags $T_i = F(K, H(M_i))$. Then outputs $(M^*, T^*)$ for a new message $M^*$. For this to succeed, $T^*$ must equal $F(K, H(M^*))$, which is pseudorandom when $H(M^*)$ is a point not previously queried by the oracle. The PRF security of $F$ ensures the adversary cannot predict $T^*$, with success probability at most negligible ($\approx 1/|\mathcal{T}|$).

### Attack Vector 2: Collision-based forgery (the only vulnerability of the construction)

The adversary queries $M_1$ and receives $T_1 = F(K, H(M_1))$. If $H$ is **not** collision-resistant, the adversary finds $M_2 \neq M_1$ such that $H(M_2) = H(M_1)$. Then outputs $(M_2, T_1)$:

- **Validity:** $F(K, H(M_2)) = F(K, H(M_1)) = T_1$, so the tag verifies.
- **New pair:** $(M_2, T_1)$ was never returned by the oracle, since $M_2$ was never queried.

This is a **valid forgery**. Therefore, collision resistance of $H$ is necessary to prevent this attack.

---

## 4. Summary

| Component | Requirement |
|-----------|-------------|
| PRF $F$ | Secure (pseudorandom) |
| Hash $H$ | **Collision-resistant** (second preimage-resistant) |

The scheme $\mathrm{Tag}(K, M) = F(K, H(M))$ with a collision-resistant hash $H$ and a secure PRF $F$ is strongly unforgeable under chosen-message attack.
