# Problem 1F — Security of the Carter–Wegman MAC

## Construction Recap

The Carter–Wegman MAC uses two independent keys $K_1$ and $K_2$, drawn uniformly and independently from $\mathcal{K}_1$ and $\mathcal{K}_2$, respectively. Given a nonce $N$ and message $M$, the tag is:

$$\text{Tag}(K_1, K_2, N, M) = F(K_1, N) + H(K_2, M),$$

where:

- $F : \mathcal{K}_1 \times \mathcal{N} \to \mathcal{T}$ is a PRF (the PRF takes only the nonce as input).
- $H : \mathcal{K}_2 \times \mathcal{M} \to \mathcal{T}$ is an $\epsilon$-DUHF over the group $(\mathcal{T}, +)$.
- $\mathcal{T}$ is an abelian group with identity element $0$, group operation $+$, and inverse $-$.

The verification algorithm checks $\text{Vfy}(K_1, K_2, N, M, T) = 1 \iff T = F(K_1, N) + H(K_2, M)$.

---

## High-Level Security Argument

We analyze the adversary's success probability in the NB-SUF-CMA game by considering two mutually exclusive cases for the adversary's forgery $(N^*, M^*, T^*)$.

### Case (i): The nonce $N^*$ was never queried

Suppose $N^* \neq N_i$ for every query $i \in \{1, \dots, q\}$. The forgery must satisfy:

$$T^* = F(K_1, N^*) + H(K_2, M^*).$$

From the adversary's point of view, the value $F(K_1, N^*)$ has never been "seen" before — $F$ is evaluated at a fresh nonce that was never passed to the tag oracle. Since $F$ is a secure PRF, $F(K_1, N^*)$ is indistinguishable from a uniformly random value in $\mathcal{T}$, conditioned on the adversary's entire view.

The tag $T^*$ is thus $R + H(K_2, M^*)$ for a pseudorandom (effectively uniform) value $R = F(K_1, N^*)$. For any fixed value of $H(K_2, M^*)$, adding a uniform random element of $\mathcal{T}$ yields a uniform random element of $\mathcal{T}$. Therefore, the adversary's tag $T^*$ is essentially a random guess from the group $\mathcal{T}$, and the probability of a successful guess is negligible — bounded precisely by the PRF advantage $\text{Adv}^{\text{prf}}_F(B)$ of a related distinguisher $B$.

**In summary:** when the nonce is fresh, the PRF component $F(K_1, N^*)$ provides perfect (information-theoretic) secrecy against any adversary who has never evaluated $F$ at $N^*$. The MAC is secure as long as the PRF is secure.

### Case (ii): The nonce $N^*$ was previously queried

Suppose $N^* = N_i$ for some query $i \in \{1, \dots, q\}$. Since this is a strong unforgeability game and the adversary may not simply replay an existing tag, the only remaining possibility is that $M^* \neq M_i$ (otherwise the output $(N^*, M^*, T^*)$ would equal the previously returned $(N_i, M_i, T_i)$). The forgery must satisfy:

$$T^* = F(K_1, N_i) + H(K_2, M^*).$$

The adversary knows the tag returned for query $i$:

$$T_i = F(K_1, N_i) + H(K_2, M_i).$$

Subtracting these two equations (using the group inverse on $\mathcal{T}$):

$$T^* - T_i = \big(F(K_1, N_i) + H(K_2, M^*)\big) - \big(F(K_1, N_i) + H(K_2, M_i)\big) = H(K_2, M^*) - H(K_2, M_i).$$

Thus, the adversary's forgery succeeds if and only if:

$$H(K_2, M^*) - H(K_2, M_i) = T^* - T_i \;=\; \delta,$$

for the specific $\delta$ that the adversary chose (which is determined by $T^*$ and the observed $T_i$).

By the **DUHF property**, for any two distinct messages $M^* \neq M_i$ and any fixed difference $\delta \in \mathcal{T}$:

$$\Pr_{K_2}\big[\,H(K_2, M^*) - H(K_2, M_i) = \delta\,\big] \;\leq\; \epsilon.$$

Crucially, $K_2$ is independent of $K_1$, so the adversary's knowledge of $F(K_1, N_i) + H(K_2, M_i)$ (i.e., $T_i$) does not reveal any information about $K_2$ or about the value $H(K_2, M^*) - H(K_2, M_i)$. From the adversary's perspective, the quantity $H(K_2, M^*) - H(K_2, M_i)$ is distributed according to the DUHF's guarantee: for their chosen $\delta$, the success probability is at most $\epsilon$.

**In summary:** when the nonce is repeated, the PRF component cancels out and security falls back entirely on the DUHF property. The probability of a successful forgery on a reused nonce is at most $\epsilon$.

### Overall Bound

Combining both cases (and using a standard hybrid argument to replace the PRF with a random function), the overall advantage of any adversary making at most $q$ queries is:

$$\text{Adv}^{\text{nb-suft-cma}}_{\Pi}(A) \;\leq\; \text{Adv}^{\text{prf}}_F(B) \;+\; \epsilon.$$

The first term dominates when $N^*$ is a fresh nonce (PRF security), and $\epsilon$ dominates when $N^*$ repeats a previously used nonce (DUHF property). Together, they account for all possible forgery strategies.
