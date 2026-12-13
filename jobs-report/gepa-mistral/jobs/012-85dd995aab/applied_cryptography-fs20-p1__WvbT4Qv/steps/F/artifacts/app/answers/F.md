# Problem 1, Question F: Security of the Carter-Wegman Construction

## Overview

The Carter-Wegman construction builds a nonce-based MAC scheme by combining a PRF $F$ with outputs in $\\mathcal{T}$ and an $\\epsilon$-DUHF $H$. The MAC tags are of the form $F(K_1, N) + H(K_2, M)$, where $N$ is the nonce, $M$ is the message, and $K_1$, $K_2$ are keys.

## Security Analysis

### Case i: Forgery for a Nonce Not Used in Tag Oracle Queries

1. **PRF Security:** The PRF $F$ ensures that the value $F(K_1, N)$ is computationally indistinguishable from a truly random value. This means that an adversary cannot predict $F(K_1, N)$ for a new nonce $N$ without knowing the key $K_1$.

2. **DUHF Security:** The DUHF $H$ ensures that the difference $H(K_2, M_1) - H(K_2, M_2)$ is unpredictable for any two distinct messages $M_1$ and $M_2$. This means that an adversary cannot compute a valid tag for a new message $M$ without knowing the key $K_2$.

3. **Combined Security:** Since both $F(K_1, N)$ and $H(K_2, M)$ are secure, the combined tag $F(K_1, N) + H(K_2, M)$ is also secure. An adversary cannot forge a valid tag for a new nonce $N$ without knowing both keys $K_1$ and $K_2$.

### Case ii: Forgery for a Nonce Used in Tag Oracle Queries

1. **Nonce Uniqueness:** The nonce $N$ is unique and used only once. This ensures that each tag is unique and prevents replay attacks.

2. **PRF Security:** The PRF $F$ ensures that the value $F(K_1, N)$ is unique for each nonce $N$. This means that an adversary cannot reuse a tag for a different nonce.

3. **DUHF Security:** The DUHF $H$ ensures that the value $H(K_2, M)$ is unique for each message $M$. This means that an adversary cannot reuse a tag for a different message.

4. **Combined Security:** Since both $F(K_1, N)$ and $H(K_2, M)$ are secure and unique, the combined tag $F(K_1, N) + H(K_2, M)$ is also secure. An adversary cannot forge a valid tag for a used nonce $N$ without knowing both keys $K_1$ and $K_2$.
