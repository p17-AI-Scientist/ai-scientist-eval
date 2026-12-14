# Answer to Problem 1, Question F

## Security of the Carter-Wegman Construction

The Carter-Wegman construction combines a PRF \( F \) and an \(\epsilon\)-DUHF \( H \) to create a nonce-based MAC scheme. The MAC tag is computed as:
\[
T = F(K_1, N) + H(K_2, M),
\]
where \( N \) is the nonce, \( M \) is the message, and \( K_1 \), \( K_2 \) are keys. The security of this construction relies on the properties of both \( F \) and \( H \). We analyze the security in two cases:

### Case i: Forgery with a New Nonce

1. **Adversary's Goal**: The adversary aims to forge a tag \( T^* \) for a message \( M^* \) and a nonce \( N^* \) that was not used in any of its tag oracle queries.

2. **Security Argument**:
   - The PRF \( F \) ensures that \( F(K_1, N^*) \) is pseudorandom and independent of any other tags generated for different nonces.
   - The \(\epsilon\)-DUHF \( H \) ensures that the difference \( H(K_2, M^*) - H(K_2, M) \) for any other message \( M \) is unlikely to be predictable.
   - Since \( N^* \) is new, the adversary has no information about \( F(K_1, N^*) \). The only way to forge a valid tag is to guess \( F(K_1, N^*) \) correctly, which is infeasible due to the security of the PRF.
   - The \(\epsilon\)-DUHF property ensures that the adversary cannot exploit differences in the hash values to forge a valid tag.

### Case ii: Forgery with a Used Nonce

1. **Adversary's Goal**: The adversary aims to forge a tag \( T^* \) for a message \( M^* \) and a nonce \( N^* \) that was previously used in one of its tag oracle queries.

2. **Security Argument**:
   - The adversary has seen a tag \( T = F(K_1, N^*) + H(K_2, M) \) for some message \( M \) and the same nonce \( N^* \).
   - To forge a tag for \( M^* \), the adversary needs to compute \( T^* = F(K_1, N^*) + H(K_2, M^*) \).
   - Since \( F(K_1, N^*) \) is known (it can be derived from the seen tag \( T \) and the hash value \( H(K_2, M) \)), the adversary needs to find \( H(K_2, M^*) \).
   - The \(\epsilon\)-DUHF property ensures that the difference \( H(K_2, M^*) - H(K_2, M) \) is unlikely to be predictable. Thus, the adversary cannot compute \( H(K_2, M^*) \) without knowing \( K_2 \).
   - The security of the PRF ensures that \( F(K_1, N^*) \) is pseudorandom, making it difficult for the adversary to exploit any information gained from previous queries.

### Conclusion

The Carter-Wegman construction is secure because:
1. The PRF \( F \) ensures that the nonce part of the tag is pseudorandom and independent for each nonce.
2. The \(\epsilon\)-DUHF \( H \) ensures that the message part of the tag is unpredictable and resistant to differential attacks.

These properties together prevent the adversary from forging valid tags, whether using new or previously used nonces.
