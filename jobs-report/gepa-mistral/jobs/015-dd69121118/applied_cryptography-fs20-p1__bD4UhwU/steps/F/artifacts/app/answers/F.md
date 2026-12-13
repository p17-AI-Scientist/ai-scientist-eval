# Problem 1, Question F: Security of the Carter-Wegman Construction

The Carter-Wegman construction combines a PRF $F$ with outputs in $\mathcal{T}$ and an $\epsilon$-DUHF $H$ to build a nonce-based MAC scheme. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys. We explain at a high level why this MAC is secure by considering the two cases where the adversary outputs a forgery for a nonce not used in any of its tag oracle queries and where the adversary outputs a forgery for a nonce that was previously used in one of its tag oracle queries.

## Case i: Forgery for a New Nonce

In this case, the adversary outputs a forgery $(M^*, N^*, T^*)$ where $N^*$ was not used in any of its tag oracle queries. The security of the MAC scheme relies on the security of the PRF $F$ and the $\epsilon$-DUHF $H$.

1. **PRF Security**: The PRF $F$ ensures that $F(K_1, N^*)$ is pseudorandom and indistinguishable from a uniformly random value in $\mathcal{T}$. This means that the adversary cannot predict $F(K_1, N^*)$ without querying the tag oracle with $N^*$.

2. **DUHF Security**: The $\epsilon$-DUHF $H$ ensures that the probability of $H(K_2, M^*) - H(K_2, M) = \delta$ is at most $\epsilon$ for any $\delta \in \mathcal{T}$ and any $M \neq M'$. This means that the adversary cannot find a message $M^*$ such that $H(K_2, M^*)$ is close to $H(K_2, M)$ for any message $M$ it has seen.

Combining these two properties, the adversary cannot forge a valid tag for a new nonce without breaking the security of the PRF $F$ or the $\epsilon$-DUHF $H$. Therefore, the probability of a successful forgery is at most the sum of the advantages of breaking $F$ and $H$.

## Case ii: Forgery for a Used Nonce

In this case, the adversary outputs a forgery $(M^*, N^*, T^*)$ where $N^*$ was used in one of its tag oracle queries. The security of the MAC scheme relies on the $\epsilon$-DUHF $H$.

1. **DUHF Security**: The $\epsilon$-DUHF $H$ ensures that the probability of $H(K_2, M^*) - H(K_2, M) = \delta$ is at most $\epsilon$ for any $\delta \in \mathcal{T}$ and any $M \neq M'$. This means that the adversary cannot find a message $M^*$ such that $H(K_2, M^*)$ is close to $H(K_2, M)$ for any message $M$ it has seen, even if it has seen the tag for $N^*$.

2. **Nonce Uniqueness**: The nonce-based MAC scheme ensures that each nonce is used only once. This means that the adversary cannot reuse a nonce to create a valid tag for a new message.

Combining these two properties, the adversary cannot forge a valid tag for a used nonce without breaking the security of the $\epsilon$-DUHF $H$. Therefore, the probability of a successful forgery is at most $\epsilon$.

## Conclusion

The Carter-Wegman construction is secure because it combines the security properties of a PRF and an $\epsilon$-DUHF. The PRF ensures that the tags are pseudorandom and indistinguishable from uniformly random values, while the $\epsilon$-DUHF ensures that the probability of finding a valid forgery is at most $\epsilon$. The nonce-based MAC scheme ensures that each nonce is used only once, preventing the adversary from reusing a nonce to create a valid tag for a new message.