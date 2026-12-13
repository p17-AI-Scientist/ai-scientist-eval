# Problem 1 Question F

### Security of the Carter-Wegman Construction

The Carter-Wegman construction builds a nonce-based MAC scheme by combining a PRF $F$ with outputs in $\\mathcal{T}$ and an $\\epsilon$-DUHF $H$. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys. The security of this MAC scheme can be analyzed by considering two cases:

#### Case i: Forgery with a New Nonce

If the adversary outputs a forgery for a nonce $N$ that was not used in any of its tag oracle queries, the security relies on the PRF $F$. Specifically, the PRF ensures that the value $F(K_1, N)$ is pseudorandom and unpredictable for the adversary. Since the adversary has not seen the tag for this nonce before, it cannot generate a valid tag without breaking the pseudorandomness of $F$. Therefore, the security of the MAC in this case reduces to the security of the PRF $F$.

#### Case ii: Forgery with a Previously Used Nonce

If the adversary outputs a forgery for a nonce $N$ that was previously used in one of its tag oracle queries, the security relies on the $\\epsilon$-DUHF $H$. The tag for the message $M$ is of the form $F(K_1, N) + H(K_2, M)$. Given that the adversary has seen tags for other messages with the same nonce, it knows the value of $F(K_1, N)$. To forge a valid tag for a new message $M^*$, the adversary needs to compute $H(K_2, M^*)$ such that the difference $H(K_2, M^*) - H(K_2, M) = \\delta$ for some $\\delta$ corresponding to the difference in the tags. The $\\epsilon$-DUHF property ensures that the probability of successfully guessing this difference is bounded by $\\epsilon$. Therefore, the security of the MAC in this case reduces to the difference unpredictability property of the $\\epsilon$-DUHF $H$.

In summary, the Carter-Wegman construction is secure because it combines the pseudorandomness of the PRF $F$ and the difference unpredictability of the $\\epsilon$-DUHF $H$ to ensure that both new and previously used nonces are protected against forgery.