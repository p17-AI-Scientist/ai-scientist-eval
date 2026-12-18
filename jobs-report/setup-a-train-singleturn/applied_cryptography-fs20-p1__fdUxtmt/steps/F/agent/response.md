

### Case i: Forgery on a Fresh Nonce
Suppose the adversary outputs a forgery $(N^*, M^*, T^*)$ where $N^*$ was never queried to the tag oracle. The validity condition for the forgery is:
$$T^* = F(K_1, N^*) + H(K_2, M^*).$$
Rearranging gives $F(K_1, N^*) = T^* - H(K_2, M^*)$. Because $N^*$ is fresh, the PRF security of $F$ implies that $F(K_1, N^*)$ is computationally indistinguishable from a uniformly random element in $\mathcal{T}$, independent of all previous tag oracle outputs. Consequently, the value $T^*$ appears as a uniformly random element (masked by the publicly computable $H(K_2, M^*)$) to the adversary. To succeed, the adversary must essentially guess the pseudorandom output of the PRF. The probability of guessing $T^*$ correctly is bounded by the PRF advantage plus the negligible probability of guessing a uniform value from $\mathcal{T}$ (i.e., $\approx 1/|\mathcal{T}|$). Thus, forgeries on fresh nonces are computationally infeasible.

### Case ii: Forgery on a Previously Used Nonce
Suppose the adversary previously queried the tag oracle for $(N, M)$ and received $T = F(K_1, N) + H(K_2, M)$, and now outputs a forgery $(N, M', T')$ with $M' \neq M$ (since the tag must be fresh). The forgery is valid if and only if:
$$T' = F(K_1, N) + H(K_2, M').$$
Subtracting the known equation from the forgery condition eliminates the PRF term:
$$T' - T = H(K_2, M') - H(K_2, M).$$
Let $\delta = T' - T$. Since $T$ and $T'$ are known to the adversary, $\delta$ is a fixed group element. The adversary’s probability of a successful forgery reduces exactly to $\Pr[H(K_2, M') - H(K_2, M) = \delta]$. By the definition of an $\epsilon$-DUHF, for any distinct $m_1 \neq m_2$ and any $\delta \in \mathcal{T}$, this probability is at most $\epsilon$. Therefore, the chance of successfully forging a tag for a repeated nonce is bounded tightly by $\epsilon$, regardless of the adversary’s computational power.

### Summary
The Carter-Wegman MAC is secure because the construction cleanly separates the security guarantees: the PRF $F$ provides pseudorandom masking that makes tags unpredictable on fresh nonces, while the $\epsilon$-DUHF $H$ provides a tight universal bound on difference probabilities when nonces repeat. The overall advantage of any adversary is bounded by $\text{Adv}_F^{\text{PRF}} + 1/|\mathcal{T}| + \epsilon$.