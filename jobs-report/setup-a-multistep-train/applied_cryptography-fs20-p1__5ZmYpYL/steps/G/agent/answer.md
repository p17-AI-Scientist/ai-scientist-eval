# Answer to Problem 1, Question G

## Vulnerability in the Misimplemented Carter-Wegman Scheme

The developer's misimplementation concatenates the PRF and \( \text{H}_{\text{xpoly}} \) outputs instead of adding them. Specifically, the tag algorithm is:
\[
T = F(K_1, N) \parallel \text{H}_{\text{xpoly}}(K_2, M),
\]
where \( \parallel \) denotes concatenation.

### Adversary's Strategy

An adversary can forge valid MAC tags for any message after observing just two tag oracle queries. Here's how:

1. **Query Phase**:
   - The adversary submits two chosen nonce-message pairs \((N_1, M_1)\) and \((N_2, M_2)\) to the tag oracle and receives the corresponding tags \( T_1 = F(K_1, N_1) \parallel \text{H}_{\text{xpoly}}(K_2, M_1) \) and \( T_2 = F(K_1, N_2) \parallel \text{H}_{\text{xpoly}}(K_2, M_2) \).

2. **Extracting Information**:
   - The adversary can extract \( \text{H}_{\text{xpoly}}(K_2, M_1) \) and \( \text{H}_{\text{xpoly}}(K_2, M_2) \) from the tags \( T_1 \) and \( T_2 \), respectively.
   - Since \( \text{H}_{\text{xpoly}} \) is a polynomial in \( K_2 \), the adversary can set up a system of equations to solve for \( K_2 \). Specifically, the adversary solves:
     \[
     \text{H}_{\text{xpoly}}(K_2, M_1) = K_2^{v+1} + a_1 K_2^v + \dots + a_v K_2,
     \]
     \[
     \text{H}_{\text{xpoly}}(K_2, M_2) = K_2^{v+1} + b_1 K_2^v + \dots + b_v K_2,
     \]
     where \( (a_1, \dots, a_v) \) and \( (b_1, \dots, b_v) \) are the components of \( M_1 \) and \( M_2 \), respectively.

3. **Solving for \( K_2 \)**:
   - The adversary can subtract the two equations to eliminate the highest degree term and solve for \( K_2 \). This is feasible because the adversary knows \( M_1 \) and \( M_2 \).
   - Once \( K_2 \) is determined, the adversary can compute \( \text{H}_{\text{xpoly}}(K_2, M) \) for any message \( M \).

4. **Forgery**:
   - To forge a tag for a new message \( M^* \) and any nonce \( N^* \), the adversary computes:
     \[
     T^* = F(K_1, N^*) \parallel \text{H}_{\text{xpoly}}(K_2, M^*).
     \]
   - The adversary can obtain \( F(K_1, N^*) \) by querying the tag oracle with \( (N^*, M) \) for any \( M \) and extracting the PRF part from the tag. Alternatively, if the adversary has already queried \( N^* \), they can reuse the PRF part from the previous tag.

### Conclusion

The misimplementation allows the adversary to recover the key \( K_2 \) used in \( \text{H}_{\text{xpoly}} \) by solving a system of equations derived from just two tag oracle queries. Once \( K_2 \) is known, the adversary can compute valid tags for any message, effectively breaking the MAC scheme. This demonstrates the critical importance of correctly implementing the Carter-Wegman construction by adding the PRF and DUHF outputs rather than concatenating them.
