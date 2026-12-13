# Problem 1F — Security of Carter-Wegman MAC

## The Construction

Let $F: \mathcal{K}_1 \times \mathcal{N} \to \mathcal{T}$ be a PRF (where $\mathcal{N}$ is the nonce space) and let $H: \mathcal{K}_2 \times \mathcal{M} \to \mathcal{T}$ be an $\epsilon$-DUHF, both with outputs in the tag group $(\mathcal{T}, +)$ with inverse $-$. The keys $K_1 \xleftarrow{\$} \mathcal{K}_1$ and $K_2 \xleftarrow{\$} \mathcal{K}_2$ are chosen independently.

The nonce-based MAC is defined as:

$$\operatorname{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M)$$

The verification is: $\operatorname{Vfy}(K_1, K_2, N, M, \tau) = \text{accept} \iff \tau = F(K_1, N) + H(K_2, M)$.

---

## Security Argument (by cases)

Consider an adversary $\mathcal{A}$ that has access to the $\operatorname{Tag}(K_1, K_2, \cdot, \cdot)$ oracle and outputs a forgery $(N^*, M^*, \tau^*)$. We analyze two cases based on whether $N^*$ was previously used.

---

### Case (i): $N^*$ is a **fresh nonce** (not used in any query)

The adversary has queried $(N_1, M_1), \ldots, (N_q, M_q)$ with $N^* \notin \{N_1, \ldots, N_q\}$.

The forgery is valid iff:
$$\tau^* = F(K_1, N^*) + H(K_2, M^*)$$

Since $N^*$ was never queried, $F(K_1, N^*)$ is a **fresh pseudorandom value** in $\mathcal{T}$. By the PRF security of $F$, $F(K_1, N^*)$ is computationally indistinguishable from a uniformly random value $R \xleftarrow{\$} \mathcal{T}$.

For a fixed $M^*$, the term $H(K_2, M^*)$ is fixed (it is a constant from the adversary's perspective). Therefore, $F(K_1, N^*) + H(K_2, M^*)$ is indistinguishable from $R + H(K_2, M^*)$, which is uniformly distributed in $\mathcal{T}$.

The adversary must guess the correct tag for $(N^*, M^*)$. Since the tag is (pseudorandomly) uniform in $\mathcal{T}$, the adversary's success probability in guessing it is at most:

$$\text{Negligible} + \frac{1}{|\mathcal{T}|}$$

where "Negligible" bounds the PRF distinguishing advantage. In practice, when $\mathcal{T}$ is large (e.g., $|\mathcal{T}| = 2^{128}$), this probability is essentially zero.

---

### Case (ii): $N^*$ is a **previously used nonce**, i.e., $N^* = N_i$ for some $i$

Since the forgery must be **fresh** (the pair $(N^*, M^*)$ was never queried), we must have $M^* \neq M_i$.

The adversary previously observed:
$$\tau_i = F(K_1, N_i) + H(K_2, M_i)$$

For the forgery to be valid, the adversary must produce:
$$\tau^* = F(K_1, N^*) + H(K_2, M^*) = F(K_1, N_i) + H(K_2, M^*)$$

Let us consider the **difference** between the correct forgery tag and the observed tag:

$$\tau^* - \tau_i = \big[F(K_1, N_i) + H(K_2, M^*)\big] - \big[F(K_1, N_i) + H(K_2, M_i)\big] = H(K_2, M^*) - H(K_2, M_i)$$

This is the critical observation: **the PRF terms cancel out**. The difference between the two tags depends *only* on the hash values at $M^*$ and $M_i$, and not on the PRF at all.

The adversary knows $\tau_i$ and wants to produce $\tau^*$. Equivalently, it must predict the difference:
$$\Delta = H(K_2, M^*) - H(K_2, M_i)$$

Since $M^* \neq M_i$ and $K_2$ is chosen uniformly at random (independently of $K_1$), by the **DUHF property**:

$$\Pr_{K_2}\big[H(K_2, M^*) - H(K_2, M_i) = \delta\big] \leq \epsilon \quad \text{for every } \delta \in \mathcal{T}$$

Thus, regardless of how the adversary chooses $\tau^*$ (even with full knowledge of all other queries, including with different nonces), the probability that $\tau^*$ is correct — that is, that $H(K_2, M^*) - H(K_2, M_i)$ equals the difference implied by $\tau^* - \tau_i$ — is bounded by $\epsilon$.

**Note on multiple queries with the same nonce:** The adversary may have made multiple queries with nonce $N_i$: $(N_i, M_{i1}), (N_i, M_{i2}), \ldots$. From these, it can learn $H(K_2, M_{ij}) - H(K_2, M_{ik})$ (by subtracting observed tags, which cancel $F(K_1, N_i)$). However, for the **fresh** message $M^*$, the DUHF property still guarantees that $H(K_2, M^*) - H(K_2, M_{ij})$ is bounded by $\epsilon$ for any $M_{ij}$ it has learned — the adversary gains no useful predictive advantage from the observed differences.

---

## Summary

The Carter-Wegman construction is secure because:

| Case | Forgery target | Key insight | Success bound |
|------|---------------|-------------|---------------|
| **(i)** | Fresh nonce $N^*$ | $F(K_1, N^*)$ is pseudorandom; tag is pseudorandom | $\approx \text{Adv}_{\text{PRF}} + 1/|\mathcal{T}|$ |
| **(ii)** | Previously used nonce | PRF terms cancel; only the DUHF difference matters | $\leq \epsilon$ |

The overall security bound is therefore:

$$\operatorname{Adv}_{\text{CWMAC}}(\mathcal{A}) \leq \operatorname{Adv}_{\text{PRF}}(\mathcal{B}_1) + q_f \cdot \epsilon + \frac{q_f}{|\mathcal{T}|}$$

where $q_f$ is the number of forgery attempts. In practice, $\epsilon$ is chosen to be negligible (e.g., $\epsilon = 1/2^{128}$ for a 128-bit tag space), making the scheme strongly secure regardless of how many queries the adversary makes, even under nonce reuse.
