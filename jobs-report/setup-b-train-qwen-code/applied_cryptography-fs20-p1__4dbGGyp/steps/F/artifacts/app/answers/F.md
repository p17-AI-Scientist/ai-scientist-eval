# Problem 1F — Security of the Carter-Wegman MAC

## Construction

The Carter-Wegman nonce-based MAC is defined as:

$$
\textsf{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M),
$$

where:
- $F : \{0,1\}^{k_1} \times \mathcal{N} \to \mathcal{T}$ is a PRF,
- $H : \{0,1\}^{k_2} \times \mathcal{M} \to \mathcal{T}$ is an $\epsilon$-DUHF,
- $(\mathcal{T}, +)$ is an abelian group with inverse operation $-$,
- $K_1$ and $K_2$ are chosen independently.

The verification checks: $\textsf{Vfy}(K_1, K_2, N, M, T) = [T = F(K_1, N) + H(K_2, M)]$.

---

## High-Level Security Proof (Case Analysis)

Suppose adversary $A$ produces a valid forgery $(N^*, M^*, T^*)$. We consider two cases based on whether the forgery nonce $N^*$ is fresh.

---

### Case (i): $N^*$ is a fresh nonce (never queried by $A$)

Since $N^*$ has never been used, the value $F(K_1, N^*)$ is **independent of all tag values** returned by the tagging oracle. The tag $T = F(K_1, N) + H(K_2, M)$ for previously queried nonces reveals nothing about $F(K_1, N^*)$ because:

1. **By PRF security**, $F(K_1, \cdot)$ is indistinguishable from a truly random function $R : \mathcal{N} \to \mathcal{T}$. Under this idealization, $R(N^*)$ is a uniformly random group element independent of $\{R(N) : N \neq N^*\}$.

2. **Under the random-function idealization**, the forged tag takes the form $T^* = R(N^*) + H(K_2, M^*)$. Since $R(N^*)$ is uniform in $\mathcal{T}$ and independent of everything else (including $H(K_2, M^*)$), the tag $T^*$ is itself uniformly distributed in $\mathcal{T}$ from $A$'s perspective.

3. Therefore, the probability that $A$ correctly predicts $T^*$ is at most $1 / |\mathcal{T}|$.

**Summary for Case (i):** The PRF component provides **information-theoretic masking** of the hash output. A fresh nonce yields a fresh, uniformly random mask that the adversary cannot predict, making forgery infeasible (probability $\leq 1/|\mathcal{T}|$ under the idealized PRF).

---

### Case (ii): $N^*$ is a reused nonce (previously seen)

Suppose the adversary queried $(N^*, M_i)$ and received tag $T_i = F(K_1, N^*) + H(K_2, M_i)$. The adversary outputs a forgery $(N^*, M^*, T^*)$ with $T^* \neq T_i$ (SUF condition), meaning $M^* \neq M_i$.

The key insight is that the adversary can **cancel out the PRF component**:

$$
T^* - T_i = \bigl[F(K_1, N^*) + H(K_2, M^*)\bigr] - \bigl[F(K_1, N^*) + H(K_2, M_i)\bigr]
= H(K_2, M^*) - H(K_2, M_i).
$$

The adversary can compute the required difference $D = T^* - T_i$. A forgery is valid if and only if:

$$
H(K_2, M^*) - H(K_2, M_i) = D.
$$

This is exactly the **DUHF property**: since $M^* \neq M_i$, the probability over the choice of $K_2$ that the hash difference equals any fixed value $D \in \mathcal{T}$ is at most $\epsilon$.

**Summary for Case (ii):** The identical PRF mask $F(K_1, N^*)$ cancels out algebraically when the adversary subtracts the known tag from the forged tag. The security then rests entirely on the **$\epsilon$-DUHF property** of $H$, which bounds the forgery probability by $\epsilon$.

---

## Overall Security Bound

Combining both cases, if $A$ makes $q$ tag queries and produces one forgery, the overall SUF-NMA advantage is bounded by:

$$
\mathbf{Adv}_{\text{CW}, A}^{\mathsf{suf-nma}} \leq \mathbf{Adv}_B^{\mathsf{prf}} + q \cdot \epsilon + \frac{q}{|\mathcal{T}|}.
$$

(Here, $q \cdot \epsilon$ comes from a union bound over all possible prior queries when the nonce is reused, and $q/|\mathcal{T}|$ from the PRF guessing bound for fresh nonces.)

The Carter-Wegman construction is secure provided:
- The PRF is secure ($\mathbf{Adv}_B^{\mathsf{prf}}$ is negligible), and
- $\epsilon$ is negligible (i.e., $H$ is a good $\epsilon$-DUHF, such as a polynomial evaluation over a finite field).

This makes Carter-Wegman **nonce-misuse-resistant** in the sense that even when the adversary repeats a nonce (Case ii), the scheme degrades gracefully to the DUHF security parameter $\epsilon$ rather than suffering total catastrophic failure.
