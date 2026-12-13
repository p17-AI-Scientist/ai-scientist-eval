# Problem 1F — Security of the Carter-Wegman MAC

## The Construction

The Carter-Wegman nonce-based MAC is defined as:

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M)$$

where:
- $F : \mathcal{K}_1 \times \{0,1\}^* \rightarrow \mathcal{T}$ is a PRF (outputting values in $\mathcal{T}$).
- $H : \mathcal{K}_2 \times \mathcal{M} \rightarrow \mathcal{T}$ is an $\epsilon$-DUHF.
- $K_1 \xleftarrow{\$} \mathcal{K}_1$ and $K_2 \xleftarrow{\$} \mathcal{K}_2$ are chosen independently.
- $+$ denotes the group operation on $\mathcal{T}$; $-$ denotes its inverse, so $a - b$ means $a + (-b)$.
- The nonce $N$ is chosen by the sender (or the adversary, in the security game).

---

## High-Level Security Argument

The security of this construction relies on two orthogonal sources of randomness that cover the two possible forgery scenarios. We analyze each case separately.

Let $\mathcal{A}$ be an adversary that makes at most $q$ tag queries.

---

### Case (i): Forgery on a **fresh nonce**

Suppose $\mathcal{A}$ outputs a forgery $(N^*, M^*, T^*)$ where $N^*$ was **never** used in any previous tag query.

The adversary has learned values of the form:

$$T_i = F(K_1, N_i) + H(K_2, M_i) \quad \text{for } i = 1, \dots, q,$$

where all $N_i$ are pairwise distinct and $N_i \neq N^*$.

The tag to forge is:

$$T^* = F(K_1, N^*) + H(K_2, M^*).$$

**Key observation:** The value $F(K_1, N^*)$ is **completely unknown** to $\mathcal{A}$. Because $F$ is a secure PRF and $N^*$ is a fresh input, $F(K_1, N^*)$ is computationally indistinguishable from a uniformly random element of $\mathcal{T}$, independent of all previously observed values $\{F(K_1, N_1), \dots, F(K_1, N_q)\}$ and hence independent of all tags $\{T_1, \dots, T_q\}$ and of $H(K_2, M^*)$ (since $K_1$ and $K_2$ are independent).

Therefore, from the adversary's perspective, the value $T^* = F(K_1, N^*) + H(K_2, M^*)$ is a uniform random element of $\mathcal{T}$ (shifted by the known quantity $H(K_2, M^*)$, which does not help). The probability that $\mathcal{A}$ guesses $T^*$ correctly is at most $1/|\mathcal{T}|$, which is negligible.

---

### Case (ii): Forgery on a **previously used nonce**

Suppose $\mathcal{A}$ outputs a forgery $(N^*, M^*, T^*)$ where $N^* = N_j$ for some previously queried $j \leq q$. The adversary knows:

$$T_j = F(K_1, N_j) + H(K_2, M_j) = F(K_1, N^*) + H(K_2, M_j).$$

For the forgery to be valid:

$$T^* = F(K_1, N^*) + H(K_2, M^*).$$

From the known tag $T_j$, the adversary can rewrite:

$$F(K_1, N^*) = T_j - H(K_2, M_j),$$

and therefore the required forgery tag is:

$$T^* = T_j - H(K_2, M_j) + H(K_2, M^*).$$

The adversary knows $T_j$ and can choose any $M^*$, but it **does not know** $H(K_2, M_j)$ or $H(K_2, M^*)$ — these depend on the secret key $K_2$.

**Key observation:** The difference $H(K_2, M^*) - H(K_2, M_j)$ is distributed almost uniformly over $\mathcal{T}$ because $H$ is an $\epsilon$-DUHF. Specifically, for any $\delta \in \mathcal{T}$:

$$\Pr_{K_2}[H(K_2, M^*) - H(K_2, M_j) = \delta] \leq \epsilon.$$

The adversary must choose $(N^*, M^*, T^*)$ and "guess" the correct value of $H(K_2, M^*) - H(K_2, M_j)$. By the DUHF property, for any strategy the adversary uses, the probability that the required tag matches is at most $\epsilon$.

**Note:** If $M^* = M_j$ (i.e., the adversary replays the same message under the same nonce), then $T^* = T_j$ by determinism, and this is **not** a new forgery. For a valid forgery we need $M^* \neq M_j$, which is exactly the setting of the DUHF definition.

---

## Summary

| Case | Adversary's Information | Protection Mechanism | Forgery Probability |
|------|------------------------|----------------------|---------------------|
| Fresh nonce | $F(K_1, N^*)$ is unknown | **PRF security** of $F$ | $\leq 1/|\mathcal{T}|$ (negligible) |
| Reused nonce | $F(K_1, N^*)$ is "known" via tag difference | **DUHF property** of $H$ | $\leq \epsilon$ |

The Carter-Wegman construction elegantly combines these two mechanisms: the PRF protects against forgeries on fresh nonces, and the DUHF protects against forgeries on reused nonces. The overall forgery probability is bounded by $\epsilon + q/|\mathcal{T}|$ (using a union bound over all queries for the fresh-nonce case).
