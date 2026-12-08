

## Question F

The Carter-Wegman MAC constructs a tag as $T = F(K_1, N) + H(K_2, M)$, where addition is the group operation on $\mathcal{T}$. The security of this scheme relies on combining the pseudorandomness of $F$ with the difference-unpredictability of $H$. We analyze the adversary's success probability in the two required cases:

**Case i) Forgery for a previously unused nonce $N^*$:**
If the adversary queries a new nonce $N^*$ that was never used in a tag oracle query, the value $F(K_1, N^*)$ is pseudorandom. From the adversary's perspective, $F(K_1, N^*)$ is uniformly distributed over $\mathcal{T}$ and independent of all previously observed tags. 
The actual tag for $(N^*, M^*)$ is $T^* = F(K_1, N^*) + H(K_2, M^*)$. Since $F(K_1, N^*)$ is uniformly random, it acts as a perfect one-time pad, completely masking the value $H(K_2, M^*)$. Consequently, $T^*$ is uniformly distributed over $\mathcal{T}$ and independent of the adversary's view. The probability that the adversary correctly guesses the tag $T^*$ is exactly $1/|\mathcal{T}|$, which is negligible for a sufficiently large tag space.

**Case ii) Forgery for a previously used nonce $N^*$:**
Suppose the adversary previously queried the tag oracle for the nonce $N^*$ and some message $M$, receiving the tag $T = F(K_1, N^*) + H(K_2, M)$. The adversary now attempts to forge a tag $T^*$ for a different message $M^*$ (with $M^* \neq M$). 
For the forgery to be valid, we must have $T^* = F(K_1, N^*) + H(K_2, M^*)$. By rearranging the known and desired equations, we can eliminate the pseudorandom component $F(K_1, N^*)$:
$$H(K_2, M) - H(K_2, M^*) = T - T^* = \delta$$
where $\delta$ is a known, non-zero group element determined by the adversary's guess $T^*$. Creating a valid forgery thus requires the adversary to find a message $M^*$ such that the difference hash $H(K_2, M) - H(K_2, M^*)$ equals a specific value $\delta$. 
By the definition of an $\epsilon$-DUHF, for any fixed $\delta \in \mathcal{T}$ and any distinct $M, M^*$, the probability that $H(K_2, M) - H(K_2, M^*) = \delta$ is at most $\epsilon$. Therefore, the adversary's probability of successfully forging a tag for a reused nonce is bounded by $\epsilon$.

**Conclusion:**
The Carter-Wegman scheme is secure because the adversary's overall success probability is dominated by two negligible quantities: $1/|\mathcal{T}|$ when attempting to forge under a new nonce, and $\epsilon$ when attempting to forge under a reused nonce. As long as $H$ is a sufficiently strong $\epsilon$-DUHF and the tag space $\mathcal{T}$ is large, the MAC achieves strong unforgeability.