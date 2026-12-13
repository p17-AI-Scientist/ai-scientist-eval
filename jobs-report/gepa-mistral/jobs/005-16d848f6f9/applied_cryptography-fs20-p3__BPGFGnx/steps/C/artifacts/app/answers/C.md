# Problem 3, Question C

## Deterministic Encryption and IND-CCA Security

A public key encryption (PKE) scheme in which the encryption algorithm (Enc) is deterministic cannot be IND-CCA secure. Here's why:

### Deterministic Encryption

In a deterministic encryption scheme, the same plaintext message always produces the same ciphertext when encrypted with the same public key. Mathematically, for a deterministic encryption scheme:

\[ \text{Enc}(PK, m) = c \]

where \[ PK \] is the public key, \[ m \] is the plaintext message, and \[ c \] is the ciphertext. This means that:

\[ \text{Enc}(PK, m_1) = \text{Enc}(PK, m_2) \implies m_1 = m_2 \]

### IND-CCA Security

IND-CCA (Indistinguishability under Chosen Ciphertext Attack) security is a strong security notion for PKE schemes. It ensures that an adversary cannot distinguish between the encryptions of two plaintext messages of its choice, even if it can ask for the decryption of chosen ciphertexts.

### Why Deterministic Encryption Fails IND-CCA

1. **Chosen Ciphertext Attack**: In an IND-CCA security game, the adversary is allowed to make decryption queries on ciphertexts of its choice. If the encryption scheme is deterministic, the adversary can exploit this property to break the security of the scheme.

2. **Adversary's Strategy**: The adversary can submit the challenge ciphertext \[ c \] (which is the encryption of either \[ m_0 \] or \[ m_1 \]) to the decryption oracle. Since the encryption is deterministic, the decryption oracle will always return the same plaintext for the same ciphertext. The adversary can then compare the decrypted plaintext with \[ m_0 \] and \[ m_1 \] to determine which message was encrypted.

3. **Breaking the Security**: By submitting the challenge ciphertext to the decryption oracle, the adversary can effectively decrypt the challenge ciphertext and determine the bit \[ b \] used by the challenger. This means that the adversary can distinguish between the encryptions of \[ m_0 \] and \[ m_1 \] with high probability, violating the IND-CCA security notion.

### Conclusion

Deterministic encryption schemes are inherently vulnerable to chosen ciphertext attacks because the same plaintext always produces the same ciphertext. This property allows an adversary to break the IND-CCA security of the scheme by submitting the challenge ciphertext to the decryption oracle and comparing the decrypted plaintext with the original messages. Therefore, a PKE scheme in which Enc is deterministic cannot be IND-CCA secure.