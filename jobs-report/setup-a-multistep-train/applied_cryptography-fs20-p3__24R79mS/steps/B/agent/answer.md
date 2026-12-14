```markdown
# Problem 3, Question B

## Indistinguishability under Chosen Ciphertext Attack (IND-CCA)

The IND-CCA security notion is defined through a security game between a challenger and an adversary. The adversary's goal is to distinguish between the encryptions of two plaintext messages of its choice. The game proceeds as follows:

1. **Initialization**: The challenger runs the KGen algorithm to generate a key pair \( (PK, SK) \) and gives \( PK \) to the adversary.

2. **Phase 1**: The adversary can make up to \( q_d \) decryption queries. For each query, it submits a ciphertext \( c \) to the challenger, who responds with the decryption \( m = \text{Dec}_{SK}(c) \), provided \( c \) is a valid ciphertext.

3. **Challenge**: The adversary submits two equal-length plaintext messages \( m_0 \) and \( m_1 \) to the challenger. The challenger flips a fair coin \( b \in \{0, 1\} \) and computes the challenge ciphertext \( c^* = \text{Enc}_{PK}(m_b) \). The challenger sends \( c^* \) to the adversary.

4. **Phase 2**: The adversary can make more decryption queries as in Phase 1, with the restriction that it cannot submit \( c^* \) for decryption.

5. **Guess**: The adversary outputs a guess \( b' \in \{0, 1\} \) for \( b \).

The adversary wins the game if \( b' = b \). The advantage of the adversary is defined as:

\[ \text{Adv} = |2 \cdot \Pr[b' = b] - 1| \]

A PKE scheme is \((q_d, t, \epsilon)\)-secure against IND-CCA if no adversary running in time \( t \) and making at most \( q_d \) decryption queries can win the game with advantage at least \( \epsilon \).

## Importance of IND-CCA in Practice

The IND-CCA security notion is crucial in practice because it ensures that an adversary cannot gain any information about the plaintext from the ciphertext, even if it can ask for decryptions of chosen ciphertexts. This is particularly important in scenarios where an adversary can manipulate or observe ciphertexts, such as in secure communication protocols or encrypted data storage. IND-CCA security provides a strong guarantee that the encryption scheme is secure against active attacks, including those where the adversary can tamper with the ciphertexts. This makes it a robust and practical security notion for real-world applications.
```
