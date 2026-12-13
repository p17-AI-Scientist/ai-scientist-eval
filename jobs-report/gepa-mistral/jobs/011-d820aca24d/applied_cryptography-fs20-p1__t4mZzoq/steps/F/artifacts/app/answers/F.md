# Solution to Problem 1F: Security of the Carter-Wegman Construction

The Carter-Wegman construction combines a pseudorandom function (PRF) $F$ with outputs in $\\mathcal{T}$ and an $\\epsilon$-Difference Unpredictable Hash Function ($\\epsilon$-DUHF) $H$ to build a nonce-based MAC scheme. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys. We explain why this MAC is secure by considering two cases of forgery attempts.

## Case i: Forgery for a New Nonce

In this case, the adversary outputs a forgery $(M^*, N^*, T^*)$ where the nonce $N^*$ was not used in any of its tag oracle queries.

1. **PRF Security**: The PRF $F$ ensures that $F(K_1, N^*)$ is pseudorandom and independent of $H(K_2, M^*)$. This means that the adversary cannot predict $F(K_1, N^*)$ without knowing $K_1$.
2. **DUHF Security**: The $\\epsilon$-DUHF $H$ ensures that the probability of finding a difference $\\delta$ such that $H(K_2, M^*) - H(K_2, M) = \\delta$ for some message $M$ is at most $\\epsilon$. This makes it difficult for the adversary to find a valid tag $T^*$ without knowing $K_2$.
3. **Combined Security**: Since $F(K_1, N^*)$ is pseudorandom and $H(K_2, M^*)$ is unpredictable, the combined tag $T^* = F(K_1, N^*) + H(K_2, M^*)$ is also unpredictable. The adversary's probability of forging a valid tag is therefore bounded by the sum of the probabilities of breaking the PRF and the DUHF, which is negligible.

## Case ii: Forgery for a Used Nonce

In this case, the adversary outputs a forgery $(M^*, N^*, T^*)$ where the nonce $N^*$ was previously used in one of its tag oracle queries.

1. **PRF Security**: The PRF $F$ ensures that $F(K_1, N^*)$ is unique and pseudorandom for each nonce $N^*$. Since the adversary has already used $N^*$ in a tag oracle query, they know $F(K_1, N^*)$.
2. **DUHF Security**: The $\\epsilon$-DUHF $H$ ensures that the probability of finding a difference $\\delta$ such that $H(K_2, M^*) - H(K_2, M) = \\delta$ for some message $M$ is at most $\\epsilon$. This makes it difficult for the adversary to find a valid tag $T^*$ without knowing $K_2$.
3. **Combined Security**: Even though the adversary knows $F(K_1, N^*)$, they still need to find a valid $H(K_2, M^*)$ to forge the tag. The unpredictability of $H$ ensures that the adversary's probability of success is bounded by $\\epsilon$, which is negligible.

## Conclusion

The Carter-Wegman construction is secure because it combines the pseudorandomness of the PRF $F$ with the unpredictability of the $\\epsilon$-DUHF $H$. In both cases of forgery attempts, the adversary's probability of success is bounded by the sum of the probabilities of breaking the PRF and the DUHF, which is negligible. This ensures that the MAC scheme is strongly unforgeable under chosen message attacks (SUF-CMA).