# Solution to Problem 1E: Security Notion for Nonce-Based MAC Schemes

A suitable security notion for nonce-based MAC schemes is **strongly unforgeable under chosen message attacks (SUF-CMA)**. This security notion ensures that an adversary cannot forge a valid tag for a new message, even if they have access to a tagging oracle and can request tags for messages of their choice, with the constraint that each message must be used with a unique nonce.

## Definition of SUF-CMA for Nonce-Based MAC Schemes

A nonce-based MAC scheme $\\mathcal{M} = (KGen, Tag, Vfy)$ is considered SUF-CMA secure if no probabilistic polynomial-time adversary $A$ can win the following game with non-negligible advantage:

1. **Setup**: The challenger generates a key $K \\leftarrow KGen(1^t)$ and provides it to the adversary $A$.
2. **Query Phase**: The adversary $A$ can make multiple tagging queries to an oracle $\\mathcal{O}_{Tag}(K, \\cdot, \\cdot)$. On each query, the adversary provides a message $M_i$ and a nonce $N_i$, and the oracle returns the tag $T_i = \\text{Tag}(K, M_i, N_i)$. The adversary must ensure that each nonce $N_i$ is unique.
3. **Forgery**: The adversary $A$ outputs a tuple $(M^*, N^*, T^*)$ where $M^*$ is a message, $N^*$ is a nonce, and $T^*$ is a tag.
4. **Acceptance**: The adversary wins if:
   - $\\text{Vfy}(K, M^*, N^*, T^*) = 1$, and
   - The tuple $(M^*, N^*)$ was never queried to the tagging oracle.

The advantage of the adversary $A$ is defined as the probability that $A$ wins the game:

$$\\n    \\text{Adv}_{\\mathcal{M}, A}^{suf-cma} = P[A \\text{wins the game}].

## Conclusion

The security notion of strongly unforgeable under chosen message attacks (SUF-CMA) is a suitable notion for nonce-based MAC schemes. It ensures that an adversary cannot forge a valid tag for a new message, even if they have access to a tagging oracle and can request tags for messages of their choice, with the constraint that each message must be used with a unique nonce. This notion provides a rigorous framework for analyzing the security of nonce-based MAC schemes in cryptography.