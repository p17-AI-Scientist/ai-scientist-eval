

# Problem 1, Question F: Security of the Carter-Wegman MAC

The Carter-Wegman MAC constructs a tag for a message $M$ and nonce $N$ as:
$$ T = F(K_1, N) + H(K_2, M) $$
where $+$ and $-$ denote group operations on the tag space $\mathcal{T}$. The scheme's security stems from combining the computational randomness of the PRF $F$ with the information-theoretic difference-unpredictability of the hash $H$. We analyze the adversary's success probability by considering the two possible forgery scenarios:

### Case (i): Forgery on a Fresh Nonce
Suppose the adversary outputs a valid forgery $(N^*, M^*, T^*)$ where the nonce $N^*$ has not appeared in any previous tag oracle query $(N_i, M_i)$. Because $F$ is a secure PRF, the value $F(K_1, N^*)$ is computationally indistinguishable from a uniformly random value $R \in \mathcal{T}$, independent of the adversary's view and queries. The tag is effectively $T^* = R + H(K_2, M^*)$. 

Since $R$ is uniformly distributed and independent of $H(K_2, M^*)$, the one-time pad property guarantees that $T^*$ is uniformly distributed in $\mathcal{T}$ from the adversary's perspective. Consequently, the adversary gains no information about $T^*$ and their probability of guessing it correctly is negligible, bounded strictly by the PRF distinguishing advantage.

### Case (ii): Forgery on a Reused Nonce
Suppose the adversary outputs a valid forgery $(N_i, M^*, T^*)$ where $N_i$ was used in a previous query $(N_i, M_i)$ but the message is different ($M^* \neq M_i$). The adversary knows the previous tag $T_i = F(K_1, N_i) + H(K_2, M_i)$. To produce a valid new tag $T^*$ for the same nonce, the adversary must correctly guess $T^* = F(K_1, N_i) + H(K_2, M^*)$.

By subtracting the known tag $T_i$ from the target tag $T^*$, the pseudorandom term $F(K_1, N_i)$ cancels out algebraically:
$$ T^* - T_i = (F(K_1, N_i) + H(K_2, M^*)) - (F(K_1, N_i) + H(K_2, M_i)) = H(K_2, M^*) - H(K_2, M_i) $$
The adversary is effectively reduced to guessing the difference $\Delta = H(K_2, M^*) - H(K_2, M_i)$. By the definition of the $\epsilon$-DUHF, for any distinct messages $M^* \neq M_i$ and any target difference $\delta \in \mathcal{T}$, the probability that $H(K_2, M^*) - H(K_2, M_i) = \delta$ is at most $\epsilon$. Since the adversary does not know the key $K_2$, they cannot determine $\Delta$, and their probability of successfully guessing the valid tag is bounded by $\epsilon$.

In summary, the PRF component provides computational security for fresh nonces via masking, while the DUHF component provides information-theoretic security against nonce-reuse attacks by making message differences unpredictable.