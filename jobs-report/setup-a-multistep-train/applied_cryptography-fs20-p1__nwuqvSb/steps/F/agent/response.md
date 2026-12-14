

# Problem 1F: Security of the Carter-Wegman Construction

The Carter-Wegman MAC construction computes the tag as:
$$ T = F(K_1, N) + H(K_2, M) $$
where $F$ is a pseudorandom function (PRF) and $H$ is an $\epsilon$-difference unpredictable hash function ($\epsilon$-DUHF). The security of this scheme relies on a hybrid argument that provides computational security for new nonces and information-theoretic security for reused nonces.

### Case (i): Forgery for a New Nonce
Suppose the adversary attempts to forge a tag $T^*$ for a pair $(N^*, M^*)$ where $N^*$ has never been used in a previous query.

*   The value $F(K_1, N^*)$ is a fresh evaluation of the PRF $F$.
*   By the security definition of a PRF, the output $F(K_1, N^*)$ is computationally indistinguishable from a truly random value and is independent of all previous PRF outputs $F(K_1, N_i)$ observed by the adversary.
*   Consequently, the term $F(K_1, N^*)$ acts as a pseudorandom mask for the hash value $H(K_2, M^*)$. Since the adversary has no information about $F(K_1, N^*)$, the tag $T^*$ is effectively uniform from the adversary's perspective.
*   The adversary cannot predict $T^*$ with probability significantly better than random guessing. The advantage of the adversary in this case is bounded by the PRF advantage of $F$.

### Case (ii): Forgery for a Reused Nonce
Suppose the adversary attempts to forge a tag $T^*$ for a message $M^*$ using a nonce $N$ that was previously used with a message $M$ (where $M^* \neq M$).

*   The adversary has previously obtained a valid tag $T = F(K_1, N) + H(K_2, M)$.
*   For the new tag $T^*$ to be valid, it must satisfy $T^* = F(K_1, N) + H(K_2, M^*)$.
*   The adversary can algebraically relate the two tags by subtracting them:
    $$ T^* - T = \left( F(K_1, N) + H(K_2, M^*) \right) - \left( F(K_1, N) + H(K_2, M) \right) = H(K_2, M^*) - H(K_2, M) $$
*   To succeed, the adversary must produce a $T^*$ such that the difference $T^* - T$ matches the actual difference in the hash function outputs.
*   By the definition of an $\epsilon$-DUHF, for any distinct $M, M^* \in \mathcal{M}$ and any fixed difference $\delta \in \mathcal{T}$, the probability over the choice of $K_2$ that $H(K_2, M^*) - H(K_2, M) = \delta$ is at most $\epsilon$.
*   Here, $\delta = T^* - T$ is determined by the adversary. Thus, the probability that the forgery is successful is bounded by $\epsilon$.

### Summary
The Carter-Wegman construction achieves security by combining these two properties:
1.  It provides computational security (based on the PRF $F$) when nonces are unique, ensuring that new tags are unpredictable.
2.  It provides information-theoretic security (based on the $\epsilon$-DUHF $H$) when nonces are repeated, limiting the probability of a successful forgery to $\epsilon$ regardless of the adversary's computational power.

This hybrid approach ensures the scheme is strongly unforgeable with overall advantage bounded by $\text{Adv}_{F}^{\text{prf}}(A) + \epsilon$.