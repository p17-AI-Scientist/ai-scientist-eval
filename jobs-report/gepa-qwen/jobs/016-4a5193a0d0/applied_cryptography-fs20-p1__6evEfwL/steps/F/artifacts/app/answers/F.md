# Problem 1F — Security of the Carter-Wegman MAC

## 1. Construction Recap

The **Carter-Wegman** construction combines a PRF with a difference-unpredictable hash function to build a nonce-based MAC:

- $\mathrm{KGen}$: Choose $K_1 \xleftarrow{\$} \mathcal{K}_1$, $K_2 \xleftarrow{\$} \mathcal{K}_2$ independently.
- $\mathrm{Tag}(K_1, K_2, N, M)$: Output $T = F(K_1, N) + H(K_2, M) \in \mathcal{T}$.
- $\mathrm{Vfy}(K_1, K_2, N, M, T)$: Accept iff $T = F(K_1, N) + H(K_2, M)$.

Here:
- $F: \mathcal{K}_1 \times \mathcal{N} \to \mathcal{T}$ is a **secure PRF**.
- $H: \mathcal{K}_2 \times \mathcal{M} \to \mathcal{T}$ is an **$\epsilon$-DUHF** (difference-unpredictable hash function).
- $(\mathcal{T}, +, -)$ is an abelian group.

---

## 2. Security Analysis by Case

Let $A$ be an adversary in the nSUF-CMA game. We analyze its forgery attempt $(M^*, N^*, T^*)$ under the two possible cases for the nonce $N^*$.

### Case I: The adversary forges on a **fresh nonce** ($N^*$ not used in any tag oracle query)

Suppose $A$ issued tag queries $(M_1, N_1), \dots, (M_q, N_q)$ with distinct nonces, and $N^* \notin \{N_1, \dots, N_q\}$.

The adversary receives tags $T_i = F(K_1, N_i) + H(K_2, M_i)$ for $i = 1, \dots, q$, but **has never seen** $F(K_1, N^*)$, since $N^*$ was never queried.

Because $F$ is a **secure PRF**, the value $F(K_1, N^*)$ is pseudorandom and computationally indistinguishable from a uniformly random element of $\mathcal{T}$ (given the oracle outputs on other nonces). Even though the adversary knows $H(K_2, M^*)$ (since $H$ is public and deterministic), the tag it tries to forge is:

$$T^* = F(K_1, N^*) + H(K_2, M^*)$$

From the adversary's perspective, $F(K_1, N^*)$ is an unknown pseudorandom value that is **independent** of everything it has seen. Therefore, $T^*$ is a pseudorandom value in $\mathcal{T}$, and the adversary cannot predict it except with negligible probability (bounded by the PRF advantage).

In the ideal world (where $F$ is replaced by a truly random function), $F(K_1, N^*)$ is uniformly random in $\mathcal{T}$ and independent of all prior tags. Thus, the adversary must guess a uniformly random element of $\mathcal{T}$, succeeding with probability at most:

$$\boxed{\text{Pr[forge in Case I]} \leq \mathrm{Adv}_F^{\mathrm{prf}}(B) + \frac{1}{|\mathcal{T}|} \approx \text{negligible}}$$

### Case II: The adversary forges on a **previously used nonce** ($N^* = N_j$ for some $j \leq q$)

Suppose $A$ previously queried $(M_j, N^*)$ and received $T_j = F(K_1, N^*) + H(K_2, M_j)$. Now it outputs a forgery $(M^*, N^*, T^*)$ with $M^* \neq M_j$ (since $(M^*, N^*)$ must be a new pair for the forgery to succeed).

The tag oracle already revealed:
$$T_j = F(K_1, N^*) + H(K_2, M_j)$$

The adversary's forgery must satisfy:
$$T^* = F(K_1, N^*) + H(K_2, M^*)$$

Subtracting the two equations gives the required **difference**:
$$T^* - T_j = H(K_2, M^*) - H(K_2, M_j)$$

The adversary **knows** $T_j$ (it received it from the oracle). Thus, to forge, $A$ must choose a tag $T^*$ such that the **difference** $T^* - T_j$ equals $H(K_2, M^*) - H(K_2, M_j)$. In other words, the adversary is effectively trying to predict the hash difference:

$$\delta^* = H(K_2, M^*) - H(K_2, M_j)$$

Since $M^* \neq M_j$ and $K_2$ is chosen uniformly, the **$\epsilon$-DUHF property** guarantees that:

$$\boxed{\Pr_{K_2}[\,H(K_2, M^*) - H(K_2, M_j) = \delta^*\,] \leq \epsilon}$$

Thus, regardless of how clever $A$ is, it can succeed in predicting this hash difference with probability at most $\epsilon$.

$$\boxed{\text{Pr[forge in Case II]} \leq \epsilon}$$

### Note on the PRF component in Case II

One might worry that the adversary could also manipulate the PRF part. However, the PRF part cancels out in the difference: $F(K_1, N^*) - F(K_1, N^*) = 0$. The adversary's advantage comes entirely from predicting the hash difference, which is bounded by the DUHF property. The PRF is not exploited in Case II, but it also does not help the adversary.

---

## 3. Combined Security Bound

For any nSUF-CMA adversary $A$, the total forgery probability is the sum over the two mutually exclusive cases (the nonce is either fresh or previously used):

$$\boxed{\displaystyle \mathrm{Adv}_{\mathrm{CW}}^{\mathrm{nSUF\text{-}cma}}(A) \leq \mathrm{Adv}_F^{\mathrm{prf}}(B) + \frac{1}{|\mathcal{T}|} + \epsilon}$$

where $B$ is a PRF distinguisher constructed from $A$.

- **Case I** is bounded by the PRF security (plus negligible guessing probability).
- **Case II** is bounded by the DUHF parameter $\epsilon$.

Since both $\mathrm{Adv}_F^{\mathrm{prf}}$ and $\epsilon$ are negligible for a secure PRF and a good DUHF, the Carter-Wegman MAC is nSUF-CMA secure.

---

## 4. Intuition Summary

The Carter-Wegman construction achieves security through a **division of labor**:

| Component | Role | Security guarantee |
|-----------|------|--------------------|
| PRF $F(K_1, N)$ | Provides unpredictability for **fresh nonces** | Pseudorandomness (Case I) |
| DUHF $H(K_2, M)$ | Binds the message to a **difference-unpredictable** value | Difference unpredictability (Case II) |

When the nonce is new, the PRF ensures the tag is unpredictable. When the nonce is reused, the DUHF property ensures that even knowing one tag for the nonce does not help predict another tag for a different message, since the hash difference is $\epsilon$-unpredictable.
