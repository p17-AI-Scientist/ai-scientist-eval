### Problem 3: RSA Encryption

#### Question C: Deterministic Encryption and IND-CCA Security

A Public Key Encryption (PKE) scheme in which the Encryption (Enc) algorithm is deterministic cannot be IND-CCA secure. This is due to the fundamental properties of the IND-CCA security notion and the implications of deterministic encryption.

#### Deterministic Encryption

A deterministic encryption scheme is one where the same plaintext always produces the same ciphertext when encrypted with the same public key. This means that the Enc algorithm does not introduce any randomness during the encryption process.

#### IND-CCA Security

The IND-CCA (Indistinguishability under Chosen Ciphertext Attack) security notion requires that an adversary cannot distinguish between the encryptions of two plaintext messages of its choice, even if it can ask for the decryptions of other ciphertexts. This security notion is crucial for ensuring the confidentiality and integrity of encrypted messages.

#### Why Deterministic Encryption Cannot Be IND-CCA Secure

1. **Lack of Randomness**: In a deterministic encryption scheme, the same plaintext always produces the same ciphertext. This lack of randomness makes it easier for an adversary to gather information about the plaintext from the ciphertext. For example, if an adversary observes the same ciphertext multiple times, it can deduce that the underlying plaintext is also the same.

2. **Chosen Ciphertext Attacks**: In the IND-CCA security game, the adversary is allowed to make decryption queries. If the encryption scheme is deterministic, the adversary can use these queries to learn information about the plaintext. For instance, the adversary can submit a ciphertext it has observed and receive the corresponding plaintext. By repeating this process, the adversary can build a mapping between ciphertexts and plaintexts, effectively breaking the encryption scheme.

3. **Violation of Indistinguishability**: The IND-CCA security notion requires that the adversary cannot distinguish between the encryptions of two plaintext messages. In a deterministic encryption scheme, the adversary can simply compare the ciphertexts of the two plaintext messages. If the ciphertexts are the same, the adversary can conclude that the plaintexts are also the same, violating the indistinguishability property.

In summary, a PKE scheme with a deterministic Enc algorithm cannot be IND-CCA secure because the lack of randomness and the ability to make decryption queries allow an adversary to gather information about the plaintext and violate the indistinguishability property. Therefore, to achieve IND-CCA security, encryption schemes must incorporate randomness to ensure that the same plaintext produces different ciphertexts each time it is encrypted.