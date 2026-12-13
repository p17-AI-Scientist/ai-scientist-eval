# Problem 1, Question E: Security Notion for Nonce-Based MAC Schemes

## Security Notion: Nonce-Based MAC Unforgeability

A suitable security notion for nonce-based MAC schemes is nonce-based MAC unforgeability. This security notion ensures that an adversary cannot forge a valid tag for a new message and nonce pair, even after observing tags for other message and nonce pairs.

## Definition

A nonce-based MAC scheme is nonce-based MAC unforgeable if no probabilistic polynomial-time (PPT) adversary $A$ can win the following game with non-negligible advantage:

1. **Setup**: The challenger generates a key $K$ using the KGen algorithm and provides it to the adversary $A$.

2. **Query Phase**: The adversary $A$ can make multiple tag queries to the challenger. For each query, $A$ provides a message $M_i$ and a nonce $N_i$, and the challenger responds with the tag $T_i = \text{Tag}(K, M_i, N_i)$.

3. **Forgery**: The adversary $A$ outputs a forgery $(M^*, N^*, T^*)$, where $M^*$ is a message, $N^*$ is a nonce, and $T^*$ is a tag. The adversary wins the game if:
   - $T^* = \text{Tag}(K, M^*, N^*)$, and
   - The pair $(M^*, N^*)$ was not queried during the query phase.

## Advantage

The advantage of an adversary $A$ in this game is defined as the probability that $A$ wins the game. A nonce-based MAC scheme is nonce-based MAC unforgeable if this advantage is negligible for all PPT adversaries.

## Explanation

The security notion of nonce-based MAC unforgeability ensures that the MAC scheme is secure against forgery attacks, even when the adversary has access to tags for other message and nonce pairs. This is a strong security notion that captures the intuition that a MAC scheme should prevent an adversary from creating valid tags for new message and nonce pairs.

In the context of the MAC scheme discussed in parts A and B, the security notion of nonce-based MAC unforgeability ensures that the combination of the hash function $H$ and the PRF $F$ provides a secure MAC scheme for messages in $\mathcal{X}'$. The collision resistance of $H$ ensures that it is hard to find two different messages that hash to the same value, and the security of the PRF $F$ ensures that it is hard to distinguish $F_K$ from a random function.