# Problem 1F – Security of the Carter-Wegman MAC

## The Construction

- Two independent keys: $K_1 \xleftarrow{\$} \mathcal{K}_1$ (for the PRF) and $K_2 \xleftarrow{\$} \mathcal{K}_2$ (for the DUHF).
- **Tag:** $\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M)$,
  where $F : \mathcal{K}_1 \times \{0, 1\}^* \rightarrow \mathcal{T}$ is a PRF, $H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}$ is an $\epsilon$-DUHF, and “$+$” is a group operation on $\mathcal{T}$.
- **Verify:** $\text{Vfy}(K_1, K_2, N, M, T) = [T = F(K_1, N) + H(K_2, M)]$.

---

## High-Level Security Explanation

The security of the Carter-Wegman construction relies on **two complementary mechanisms** that protect the scheme in the two cases of a forgery attempt.

---

### Case i) Forgery for a **new nonce** $N^*$ (never queried)

The adversary queries $(N_i, M_i)$ for $i = 1, \dots, q$ and receives tags
$$T_i = F(K_1, N_i) + H(K_2, M_i).$$

The adversary then outputs a forgery $(N^*, M^*, T^*)$ with $N^* \notin \{N_1, \dots, N_q\}$. For the forgery to be valid:
$$T^* = F(K_1, N^*) + H(K_2, M^*) \quad \Longleftrightarrow \quad F(K_1, N^*) = T^* - H(K_2, M^*).$$

**Key observation:** Since $N^*$ was never queried, the value $F(K_1, N^*)$ is **independent of everything the adversary has observed**. From the adversary's perspective, $F(K_1, N^*)$ is indistinguishable from a uniform random value in $\mathcal{T}$ (by the PRF security of $F$). Thus, $F(K_1, N^*)$ acts as a **one-time pad**: no matter what the adversary computes for $H(K_2, M^*)$ — even if $M^*$ equals some previously queried message and the adversary knows the corresponding $H(K_2, M_i)$ — the addition of the fresh, uniformly random $F(K_1, N^*)$ completely masks the tag. The adversary's chance of guessing the correct $T^*$ is at most $1 / |\mathcal{T}|$ (plus the negligible PRF distinguishing advantage).

**Intuition:** The PRF component on the nonce provides a fresh, unpredictable masking for every new nonce — like a one-time pad applied to the message authentication.

---

### Case ii) Forgery for a **previously used nonce** $N^* = N_j$ (reused)

Without loss of generality, suppose $N^* = N_j$ for some previously queried nonce $N_j$, and $M^* \neq M_j$ (if $M^* = M_j$ as well, the only valid tag is $T^* = T_j$, which is already known — not a new forgery).

For the forgery to be valid:
$$T^* = F(K_1, N_j) + H(K_2, M^*).$$

But the adversary has already observed:
$$T_j = F(K_1, N_j) + H(K_2, M_j).$$

Subtracting:
$$T^* - T_j = H(K_2, M^*) - H(K_2, M_j).$$

The value $\delta = T^* - T_j$ is **known to the adversary** (it is determined by the forgery candidate). For the forgery to succeed, the DUHF must satisfy:
$$H(K_2, M^*) - H(K_2, M_j) = \delta.$$

By the **$\epsilon$-DUHF property** (with $\delta$ fixed and $M^* \neq M_j$):
$$\Pr_{K_2}\bigl[H(K_2, M^*) - H(K_2, M_j) = \delta\bigr] \;\leq\; \epsilon.$$

Thus, the adversary's success probability in this case is bounded by $\epsilon$.

**Intuition:** When a nonce is reused, the PRF masking $F(K_1, N_j)$ cancels out, reducing the problem to predicting the difference of two hash values. The DUHF property guarantees this is hard.

---

### Summary

| Case | Adversary's constraint | Protection mechanism | Success bound |
|------|----------------------|---------------------|---------------|
| (i) New nonce | $N^* \notin \{N_1, \dots, N_q\}$ | PRF provides fresh masking (one-time pad) | $\leq 1/|\mathcal{T}| + \text{PRF-Adv}$ |
| (ii) Reused nonce | $N^* = N_j$, $M^* \neq M_j$ | DUHF prevents predictable hash differences | $\leq \epsilon$ |

The Carter-Wegman construction is therefore secure as long as:
1. The PRF is secure (protection in the new-nonce case).
2. The hash function is an $\epsilon$-DUHF with small $\epsilon$ (protection in the nonce-reuse case).

This dual-layer design makes Carter-Wegman MACs attractive: they offer **strong security under correct nonce usage** and **graceful degradation** (only $\epsilon$ chance of forgery) if a nonce is accidentally reused, rather than complete key recovery or total break.
