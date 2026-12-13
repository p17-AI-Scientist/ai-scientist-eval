# Problem 1 (25 points)

## Problem context

This question is about PRFs and nonce-based MAC algorithms.

## Question F (4 points)

Recall that an $\\epsilon$-Difference Unpredictable Hash Function ($\\epsilon$-DUHF) is a keyed hash function $H : \\mathcal{K} \\times \\mathcal{M} \\rightarrow \\mathcal{T}$ such that, for all $\\delta \\in \\mathcal{T}$, and all $m_1, m_2 \\in \\mathcal{M}$ with $m_1 \\neq m_2$:
$$
\\Pr_K[H(K, m_1) - H(K, m_2) = \\delta] \\leq \\epsilon.
$$
Here “$-$” denotes the inverse of some group operation “$+$” on the set $\\mathcal{T}$ and the probability is taken over a uniform distribution on $K \\in \\mathcal{K}$.
The Carter-Wegman construction builds a nonce-based MAC scheme by combining a PRF $F$ with outputs in $\\mathcal{T}$ and an $\\epsilon$-DUHF $H$. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message and $K_1$, $K_2$ are keys.
Explain at a high-level why this MAC is secure, by considering the two cases where i) the adversary outputs a forgery for a nonce not used in any of its tag oracle queries, and ii) the adversary outputs a forgery for a nonce that was previously used in one of its tag oracle queries.

### Case i: Forgery for a New Nonce

1. **Adversary's Goal**: The adversary aims to produce a valid tag for a message $M'$ and a nonce $N'$ that it has not queried before.

2. **PRF Security**: The PRF $F$ ensures that $F(K_1, N')$ is pseudorandom and indistinguishable from a uniformly random value in $\\mathcal{T}$. This means that the adversary cannot predict $F(K_1, N')$ without knowing the key $K_1$.

3. **DUHF Security**: The $\\epsilon$-DUHF $H$ ensures that the difference $H(K_2, M') - H(K_2, M)$ is unpredictable for any message $M$ that the adversary has queried. Specifically, the probability that the adversary can guess the difference $\\delta$ is bounded by $\\epsilon$.

4. **Combined Security**: To forge a valid tag, the adversary must guess both $F(K_1, N')$ and $H(K_2, M') - H(K_2, M)$ correctly. Since $F(K_1, N')$ is pseudorandom and $H(K_2, M') - H(K_2, M)$ is unpredictable, the probability of a successful forgery is bounded by the product of the probabilities of guessing each component correctly. This ensures that the MAC scheme is secure against forgeries for new nonces.

### Case ii: Forgery for a Previously Used Nonce

1. **Adversary's Goal**: The adversary aims to produce a valid tag for a message $M'$ and a nonce $N'$ that it has queried before.

2. **PRF Security**: Since the nonce $N'$ has been used before, the adversary has access to the tag $T = F(K_1, N') + H(K_2, M)$ for some message $M$. However, the PRF $F$ ensures that $F(K_1, N')$ is still pseudorandom and indistinguishable from a uniformly random value in $\\mathcal{T}$.

3. **DUHF Security**: The $\\epsilon$-DUHF $H$ ensures that the difference $H(K_2, M') - H(K_2, M)$ is unpredictable. Even though the adversary has seen $H(K_2, M)$, it cannot predict $H(K_2, M')$ without knowing the key $K_2$.

4. **Combined Security**: To forge a valid tag, the adversary must guess $H(K_2, M') - H(K_2, M)$ correctly. Since $H(K_2, M') - H(K_2, M)$ is unpredictable, the probability of a successful forgery is bounded by $\\epsilon$. This ensures that the MAC scheme is secure against forgeries for previously used nonces.

### Conclusion

The Carter-Wegman construction is secure because it combines the security properties of a PRF and an $\\epsilon$-DUHF. The PRF ensures that the nonce component of the tag is pseudorandom, while the $\\epsilon$-DUHF ensures that the message component of the tag is unpredictable. Together, these properties make it difficult for an adversary to forge a valid tag, whether for a new nonce or a previously used nonce.