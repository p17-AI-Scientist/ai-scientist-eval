# Problem 1, Question E

A suitable security notion for nonce-based MAC schemes is **unforgeability under chosen message attacks (UF-CMA)**. This security notion ensures that an adversary cannot forge a valid tag for a new message, even if they have access to a tagging oracle and can request tags for messages of their choice.

## Definition of UF-CMA

1. **Setup**: The adversary is given access to a tagging oracle that, on input a message $M$ and a nonce $N$, returns the tag $T = \\text{Tag}(K, M, N)$ for a randomly chosen key $K$.

2. **Query Phase**: The adversary can make multiple queries to the tagging oracle, requesting tags for messages and nonces of their choice. The adversary must ensure that each nonce is used only once.

3. **Forgery Attempt**: The adversary outputs a tuple $(M^*, N^*, T^*)$, where $M^*$ is a message, $N^*$ is a nonce, and $T^*$ is a tag. The adversary wins if:
   - $T^* = \\text{Tag}(K, M^*, N^*)$
   - The adversary did not query the tagging oracle with the message $M^*$ and nonce $N^*$ before.

## Security Requirement

A nonce-based MAC scheme is secure under the UF-CMA notion if no probabilistic polynomial-time adversary can win the above game with non-negligible probability. This means that the probability of the adversary forging a valid tag for a new message and nonce is negligible.
