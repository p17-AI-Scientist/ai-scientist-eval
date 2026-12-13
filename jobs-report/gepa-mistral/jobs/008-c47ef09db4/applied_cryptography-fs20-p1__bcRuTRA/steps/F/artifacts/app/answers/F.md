# Problem 1, Question F

## Security of the Carter-Wegman Construction

The Carter-Wegman construction builds a nonce-based MAC scheme by combining a PRF $F$ with outputs in $\mathcal{T}$ and an $\epsilon$-DUHF $H$. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys. The security of this MAC scheme can be explained by considering the following two cases:

### Case i: Forgery for a New Nonce

When the adversary outputs a forgery for a nonce $N$ that was not used in any of its tag oracle queries, the security relies on the PRF $F$. Specifically:

- **PRF Security**: The PRF $F$ ensures that the output $F(K_1, N)$ is pseudorandom and unpredictable for a new nonce $N$. This means that the adversary cannot guess the correct value of $F(K_1, N)$ with non-negligible probability.

- **Uniqueness of Nonce**: Since the nonce $N$ is unique and not used before, the adversary cannot reuse any previous tags to forge a new one. The PRF $F$ ensures that each nonce maps to a unique and unpredictable value.

### Case ii: Forgery for a Used Nonce

When the adversary outputs a forgery for a nonce $N$ that was previously used in one of its tag oracle queries, the security relies on the $\epsilon$-DUHF $H$. Specifically:

- **DUHF Security**: The $\epsilon$-DUHF $H$ ensures that the difference in hash values for different messages is negligible. This means that the probability of finding two messages $M_1$ and $M_2$ such that $H(K_2, M_1) - H(K_2, M_2) = \delta$ is at most $\epsilon$.

- **Difference Unpredictability**: The difference unpredictability property of $H$ ensures that the adversary cannot compute the difference $H(K_2, M_1) - H(K_2, M_2)$ for any two messages $M_1$ and $M_2$ with non-negligible probability. This makes it hard for the adversary to forge a valid tag for a new message using a previously used nonce.

### Conclusion

The Carter-Wegman construction is secure because it combines the strengths of the PRF $F$ and the $\epsilon$-DUHF $H$. The PRF ensures the unpredictability of the nonce component, while the $\epsilon$-DUHF ensures the difference unpredictability of the message component. Together, they provide a robust and secure nonce-based MAC scheme.