# Problem 3, Question B

## Indistinguishability Under Chosen Ciphertext Attack (IND-CCA)

### Security Game Definition

The IND-CCA security notion is defined through a security game played between a challenger and an adversary:

1. **Key Generation**: The challenger generates a public key \[ PK \] and a private key \[ SK \] using the KGen algorithm and provides the adversary with \[ PK \].

2. **Phase 1**: The adversary is allowed to make decryption queries to the challenger. The adversary can submit ciphertexts of its choice, and the challenger responds with the corresponding plaintexts. The adversary can make up to \[ q_d \] decryption queries.

3. **Challenge**: The adversary submits two equal-length plaintext messages \[ m_0 \] and \[ m_1 \] to the challenger. The challenger selects a random bit \[ b \in \{0, 1\} \] and encrypts \[ m_b \] with the public key \[ PK \] to produce a ciphertext \[ c \]. The challenger then provides \[ c \] to the adversary.

4. **Phase 2**: The adversary can continue to make decryption queries, with the restriction that it cannot submit the challenge ciphertext \[ c \] for decryption. The adversary can make additional decryption queries, but the total number of queries cannot exceed \[ q_d \].

5. **Guess**: The adversary outputs a guess \[ b' \] for the bit \[ b \] used by the challenger.

### \ (q_d, t, \epsilon)\)-Security

A public key encryption scheme is said to be \ (q_d, t, \epsilon)\)-secure against IND-CCA if no adversary running in time at most \[ t \] and making at most \[ q_d \] decryption queries can distinguish the challenge ciphertext \[ c \] from a random ciphertext with advantage greater than \[ \epsilon \]. The advantage of the adversary is defined as:

\[ \text{Adv} = | \Pr[b' = b] - \frac{1}{2} | \]

where the probability is taken over the random bits used by the challenger and the adversary.

### Importance in Practice

The IND-CCA security notion is crucial in practice because it ensures that an adversary cannot gain any significant advantage in distinguishing encrypted messages, even if they can ask for the decryption of chosen ciphertexts. This notion provides a strong guarantee that the encryption scheme is secure against powerful adversaries who can adaptively choose ciphertexts to decrypt. In real-world applications, this means that even if an adversary can observe and manipulate ciphertexts, they cannot infer any meaningful information about the plaintext messages, ensuring the confidentiality and integrity of the encrypted data.