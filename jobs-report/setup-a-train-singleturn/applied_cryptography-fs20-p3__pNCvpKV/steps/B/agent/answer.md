# Definition of IND-CCA Security

The security notion of Indistinguishability under Chosen Ciphertext Attack (IND-CCA) is defined through the following security game played between a challenger and an adversary:

1. **Setup**: The challenger runs the key generation algorithm \( KGen \) to generate a public key \( pk \) and a secret key \( sk \). The challenger gives \( pk \) to the adversary.

2. **Phase 1**: The adversary is allowed to query a decryption oracle with ciphertexts of its choice. The challenger responds with the corresponding decrypted messages.

3. **Challenge**: The adversary submits two equal-length messages \( m_0 \) and \( m_1 \) to the challenger. The challenger flips a fair coin \( b \) and encrypts \( m_b \) under \( pk \) to obtain the challenge ciphertext \( c^* \). The challenger sends \( c^* \) to the adversary.

4. **Phase 2**: The adversary can continue to query the decryption oracle as in Phase 1, with the restriction that it cannot query the oracle on \( c^* \).

5. **Guess**: The adversary outputs a guess \( b' \) for \( b \).

The adversary wins the game if \( b' = b \). The advantage of the adversary is defined as \( \epsilon = |2 \cdot \Pr[b' = b] - 1| \).

A public key encryption scheme is said to be \((q_d, t, \epsilon)\)-secure against IND-CCA if for all adversaries running in time at most \( t \) and making at most \( q_d \) decryption queries, the advantage \( \epsilon \) is negligible.

## Importance of IND-CCA in Practice

The IND-CCA security notion is crucial in practice because it ensures that an adversary cannot gain any information about the plaintext from the ciphertext, even if they can ask for decryptions of chosen ciphertexts. This is particularly important in scenarios where an adversary might be able to manipulate or observe ciphertexts, such as in network communications or secure data storage. IND-CCA security provides a strong guarantee that the encryption scheme is secure against a wide range of attacks, including adaptive chosen ciphertext attacks.
