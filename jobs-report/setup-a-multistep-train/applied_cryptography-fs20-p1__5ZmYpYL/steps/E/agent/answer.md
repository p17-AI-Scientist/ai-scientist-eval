# Answer to Problem 1, Question E

## Security Notion for Nonce-Based MAC Schemes

A suitable security notion for nonce-based MAC schemes is **strong unforgeability under chosen message attacks (SUF-CMA)**. This security notion ensures that an adversary cannot forge a valid tag for a new message, even after seeing tags for other messages with different nonces.

### Definition

A nonce-based MAC scheme is strongly unforgeable if no probabilistic polynomial-time adversary \( A \) can win the following game with non-negligible advantage:

1. **Setup**: The challenger generates a key \( K \) using the KGen algorithm and provides it to the adversary \( A \).

2. **Query Phase**: The adversary \( A \) can make multiple tag queries. For each query, \( A \) submits a message \( M_i \) and a nonce \( N_i \), and receives the corresponding tag \( T_i = \text{Tag}(K, M_i, N_i) \). The adversary must ensure that all nonces \( N_i \) are distinct.

3. **Forgery**: The adversary \( A \) outputs a forgery \((M^*, N^*, T^*)\), where \( M^* \) is a message, \( N^* \) is a nonce, and \( T^* \) is a tag. The adversary wins if:
   - \( \text{Vfy}(K, M^*, N^*, T^*) = 1 \), and
   - The adversary did not query the tag for \((M^*, N^*)\) during the query phase.

### Advantage

The advantage of the adversary \( A \) is defined as the probability that \( A \) wins the game:

\[
\text{Adv}_{\text{Tag}}^{\text{suf-cma}}(A) = \Pr[\text{Game}(A) = 1].
\]

A nonce-based MAC scheme is considered secure if this advantage is negligible for all probabilistic polynomial-time adversaries.
