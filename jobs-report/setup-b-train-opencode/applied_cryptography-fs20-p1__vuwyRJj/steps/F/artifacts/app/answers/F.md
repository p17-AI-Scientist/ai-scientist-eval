# Problem 1F: Security of the Carter-Wegman Construction

The Carter-Wegman construction combines a pseudorandom function (PRF) $F$ with an $\epsilon$-Difference Unpredictable Hash Function ($\epsilon$-DUHF) $H$ to create a nonce-based MAC scheme. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys. The security of this MAC scheme can be understood by considering two cases: forgeries with new nonces and forgeries with previously used nonces.

## Case i: Forgery for a Nonce Not Used in Any Tag Oracle Queries

1. **PRF Security**: The PRF $F$ ensures that the value $F(K_1, N)$ is pseudorandom and indistinguishable from a uniformly random value in $\mathcal{T}$. This means that an adversary cannot predict $F(K_1, N)$ for a new nonce $N$ without knowing the secret key $K_1$.
2. **DUHF Security**: The $\epsilon$-DUHF $H$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This property makes it difficult for an adversary to find a collision or predict the hash value for a new message $M$.
3. **Combined Security**: The combination of $F(K_1, N)$ and $H(K_2, M)$ ensures that the MAC tag $F(K_1, N) + H(K_2, M)$ is secure. An adversary cannot forge a valid tag for a new nonce $N$ without breaking the security of either the PRF or the DUHF. The security of the MAC scheme is derived from the security of these underlying components.

## Case ii: Forgery for a Nonce Previously Used in a Tag Oracle Query

1. **Nonce Uniqueness**: The nonce $N$ is unique for each message $M$. This ensures that each tag $F(K_1, N) + H(K_2, M)$ is unique, even if the same message $M$ is used with different nonces.
2. **PRF Security**: The PRF $F$ ensures that $F(K_1, N)$ is pseudorandom and indistinguishable from a uniformly random value in $\mathcal{T}$. This means that an adversary cannot reuse a previously seen nonce $N$ to forge a valid tag for a new message $M$.
3. **DUHF Security**: The $\epsilon$-DUHF $H$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This property makes it difficult for an adversary to find a collision or predict the hash value for a new message $M$, even if the nonce $N$ has been used before.
4. **Combined Security**: The combination of $F(K_1, N)$ and $H(K_2, M)$ ensures that the MAC tag $F(K_1, N) + H(K_2, M)$ is secure. An adversary cannot forge a valid tag for a previously used nonce $N$ without breaking the security of either the PRF or the DUHF. The security of the MAC scheme is derived from the security of these underlying components.

### Answer to Problem 1F

To summarize, the Carter-Wegman construction combines a PRF $F$ with an $\epsilon$-DUHF $H$ to create a nonce-based MAC scheme. The security of this MAC scheme is derived from the security of the underlying PRF and DUHF components. For forgeries with new nonces, the security relies on the pseudorandomness of the PRF and the unpredictability of the DUHF. For forgeries with previously used nonces, the security relies on the uniqueness of the nonce and the unpredictability of the DUHF. The combination of these properties ensures that the MAC scheme is secure against forgeries.