# Problem 1 Question E

### Security Notion for Nonce-Based MAC Schemes

A suitable security notion for nonce-based MAC schemes is **strong unforgeability under chosen message attacks (SUF-CMA)**. This security notion ensures that an adversary cannot forge a valid tag for a new message and nonce, even after having access to a MAC oracle that provides valid tags for other messages and nonces of the adversary's choice.

Formally, a nonce-based MAC scheme is considered secure if no probabilistic polynomial-time adversary $A$ can win the following game with non-negligible advantage:

1. **Setup**: The challenger generates a key $K$ using the key generation algorithm $\\text{KGen}(1^\\lambda)$.

2. **Query Phase**: The adversary $A$ can query the MAC oracle on any message $M$ and nonce $N$ of its choice. The oracle responds with the tag $T = \\text{Tag}(K, M, N)$. 

3. **Forge**: The adversary $A$ outputs a tuple $(M^*, N^*, T^*)$ where $M^*$ is a message, $N^*$ is a nonce, and $T^*$ is a tag. 

The adversary $A$ wins the game if:

- $T^* = \\text{Tag}(K, M^*, N^*)$, and
- The adversary did not query the MAC oracle on the message-nonce pair $(M^*, N^*)$ before.

The advantage of the adversary $A$ is defined as the probability that $A$ wins the game. A nonce-based MAC scheme is secure if this advantage is negligible for all probabilistic polynomial-time adversaries.