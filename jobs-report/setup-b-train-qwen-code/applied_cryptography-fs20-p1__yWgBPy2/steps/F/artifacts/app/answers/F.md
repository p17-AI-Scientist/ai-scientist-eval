# Problem 1, Question F: Security of the Carter-Wegman Construction

The Carter-Wegman construction combines a pseudorandom function (PRF) and a difference unpredictable hash function (DUHF) to create a nonce-based MAC scheme. The security of this MAC scheme relies on the properties of these two components. Let's explain why this MAC is secure by considering the two cases where the adversary outputs a forgery for a nonce not used in any of its tag oracle queries and where the adversary outputs a forgery for a nonce that was previously used in one of its tag oracle queries.

## Case i: Forgery for a Nonce Not Used in Tag Oracle Queries

1. **PRF Security:**
   - The PRF $F$ ensures that the nonce $N$ is mapped to a unique and random value $F(K_1, N)$ for each key $K_1$. This randomness ensures that the tag $F(K_1, N) + H(K_2, M)$ is unique for each nonce $N$.

2. **DUHF Security:**
   - The DUHF $H$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This property ensures that the tag $F(K_1, N) + H(K_2, M)$ is unique for each message $M$.

3. **Combined Security:**
   - Since the adversary has not used the nonce $N$ in any tag oracle queries, the PRF $F$ ensures that $F(K_1, N)$ is random and independent of any previously seen tags. The DUHF $H$ ensures that $H(K_2, M)$ is unique for the message $M$. Therefore, the combined tag $F(K_1, N) + H(K_2, M)$ is unique and secure against forgery.

## Case ii: Forgery for a Nonce Used in Tag Oracle Queries

1. **PRF Security:**
   - The PRF $F$ ensures that the nonce $N$ is mapped to a unique and random value $F(K_1, N)$ for each key $K_1$. Even if the adversary has used the nonce $N$ in a previous tag oracle query, the PRF ensures that $F(K_1, N)$ is still random and independent of any other tags.

2. **DUHF Security:**
   - The DUHF $H$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This property ensures that the tag $F(K_1, N) + H(K_2, M)$ is unique for each message $M$, even if the nonce $N$ has been used before.

3. **Combined Security:**
   - Since the adversary has used the nonce $N$ in a previous tag oracle query, the PRF $F$ ensures that $F(K_1, N)$ is still random and independent of any other tags. The DUHF $H$ ensures that $H(K_2, M)$ is unique for the message $M$. Therefore, the combined tag $F(K_1, N) + H(K_2, M)$ is unique and secure against forgery, even if the nonce $N$ has been used before.
