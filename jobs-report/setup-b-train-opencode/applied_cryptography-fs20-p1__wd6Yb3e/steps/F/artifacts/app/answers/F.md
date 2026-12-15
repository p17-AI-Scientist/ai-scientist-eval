# Problem 1F — Security of the Carter-Wegman MAC

## Construction

Given:
- A PRF $F: \{0,1\}^{k_1} \times \mathcal{N} \to \mathcal{T}$, where $\mathcal{T}$ is the underlying group.
- An $\epsilon$-DUHF $H: \{0,1\}^{k_2} \times \mathcal{M} \to \mathcal{T}$.

The key is $K = (K_1, K_2) \xleftarrow{\$} \{0,1\}^{k_1} \times \{0,1\}^{k_2}$.

The tag for message $M$ under nonce $N$ is:

$$\text{Tag}(K, M, N) \;=\; F(K_1, N) \;+\; H(K_2, M).$$

Verification checks: $\text{Vfy}(K, M, N, T) = 1$ iff $T = F(K_1, N) + H(K_2, M)$.

Here, $+$ is the group operation on $\mathcal{T}$, and $-$ is its inverse (so $a - b = a + (-b)$).

---

## High-Level Security Explanation

We argue security in the SUF-nCMA game by considering the adversary's forgery $(M^*, N^*, T^*)$ under the two possible cases for the nonce $N^*$.

---

### Case 1: $N^*$ is a **fresh** nonce (not used in any tag oracle query)

In this case, the tag oracle never evaluated $F(K_1, N^*)$ for any message. Since $F$ is a secure PRF, the value $F(K_1, N^*)$ is computationally indistinguishable from a uniform random value $R \xleftarrow{\$} \mathcal{T}$ from the adversary's perspective.

Under the idealized view where $F(K_1, N^*) = R$ is truly uniform and independent of everything the adversary has seen, the tag the adversary would need to produce is:

$$T^* \;=\; R \;+\; H(K_2, M^*).$$

The adversary has never observed $T^*$ (since $N^*$ is fresh) and must produce a pair $(M^*, T^*)$ that verifies. The value $H(K_2, M^*)$ is fixed (determined by the key $K_2$ and message $M^*$), so the adversary must guess $R$ to produce a valid tag. Since $R$ is uniform in $\mathcal{T}$, the probability of guessing $R$ correctly is at most $1 / |\mathcal{T}|$, which is negligible.

More formally, we distinguish this case via a PRF-security reduction: replacing $F(K_1, \cdot)$ with a truly random function makes the fresh-nonce tag reveal no information about $H(K_2, M^*)$, and the forgery probability drops to negligible.

**Conclusion for Case 1:** The forgery probability is negligible due to the PRF security of $F$. The adversary cannot predict $F(K_1, N^*)$ for a fresh nonce.

---

### Case 2: $N^*$ is a **reused** nonce (previously queried with some message $M_i$)

Suppose the tag oracle was previously queried with $(M_i, N^*)$, producing tag $T_i = F(K_1, N^*) + H(K_2, M_i)$. The adversary outputs a forgery $(M^*, N^*, T^*)$ with $M^* \neq M_i$ (same message with the same nonce would be in the history list, so the adversary trivially loses). The tag must satisfy:

$$T^* \;=\; F(K_1, N^*) \;+\; H(K_2, M^*).$$

Since both $T_i$ and $T^*$ contain the same PRF term $F(K_1, N^*)$, subtracting gives:

$$T^* \;-\; T_i \;=\; \bigl(F(K_1, N^*) + H(K_2, M^*)\bigr) \;-\; \bigl(F(K_1, N^*) + H(K_2, M_i)\bigr) \;=\; H(K_2, M^*) - H(K_2, M_i).$$

Here $F(K_1, N^*)$ cancels out completely. The adversary observes $T_i$ (from the oracle) and chooses $T^*$ and $M^*$, so the adversary effectively determines the difference $D = T^* - T_i$ and must have:

$$H(K_2, M^*) \;-\; H(K_2, M_i) \;=\; D.$$

That is, the adversary must find a pair of distinct messages $(M_i, M^*)$ such that $H(K_2, M^*) - H(K_2, M_i) = D$, where $D$ is known to the adversary. This is exactly a **difference collision** in $H$.

By the definition of an $\epsilon$-DUHF, for any fixed distinct messages $m_1, m_2$ and any fixed difference $\delta$, the probability over the key $K_2$ that $H(K_2, m_1) - H(K_2, m_2) = \delta$ is at most $\epsilon$. Therefore, the probability that the adversary's forgery succeeds in this case is at most $\epsilon$.

**Note:** The adversary might try multiple message pairs adaptively, but each pair $(M_i, M^*)$ yields a distinct difference target, and by the DUHF definition, each attempt succeeds with probability at most $\epsilon$. If the adversary makes $q$ distinct message pair attempts, the total probability is at most $q \cdot \epsilon$ (by a union bound).

**Conclusion for Case 2:** The forgery probability is bounded by the DUHF parameter $\epsilon$, because the PRF term cancels out when nonces are reused, leaving only the hash difference, which is unpredictable to the adversary by the DUHF property.

---

## Summary of the Two Cases

| Case | Nonce status | Tag oracle knows $F(K_1, N^*)$? | Key insight | Forgery probability |
|------|-------------|-------------------------------|-------------|---------------------|
| 1 | Fresh ($N^*$ never seen) | No | $F(K_1, N^*)$ is pseudorandom / random; adversary cannot predict it | $\leq\; \text{PRF advantage} \;+\; \frac{1}{|\mathcal{T}|}$ |
| 2 | Reused ($N^*$ previously queried with $M_i \neq M^*$) | Yes, $T_i = F(K_1, N^*) + H(K_2, M_i)$ is known | PRF terms cancel: $T^* - T_i = H(K_2, M^*) - H(K_2, M_i)$; requires a DUHF difference collision | $\leq\; q \cdot \epsilon$ |

The overall SUF-nCMA advantage of any adversary is bounded by:

$$\text{Adv}^{\text{SUF-nCMA}}_{\Pi}(\mathcal{A}) \;\leq\; \text{PRF-Adv}(F) \;+\; \frac{1}{|\mathcal{T}|} \;+\; q \cdot \epsilon,$$

where $q$ is the number of distinct messages the adversary attempts to forge on a reused nonce. This shows the Carter-Wegman construction is secure: it remains secure even when nonces are reused, provided $H$ is a good $\epsilon$-DUHF (i.e., $\epsilon$ is small). This is the celebrated **universal hash-based** approach to nonce-based MACs, and it forms the basis for constructions like GMAC and Poly1305.
