## Answer to Question C

A public key encryption (PKE) scheme in which the encryption algorithm (Enc) is deterministic cannot be IND-CCA secure. The reason for this is rooted in the definition of the IND-CCA security notion and the properties of deterministic encryption schemes.

**Deterministic Encryption**
A deterministic encryption scheme is one in which the encryption of a given plaintext message always yields the same ciphertext. In other words, for a deterministic encryption scheme, Enc(pk, m) = c for all executions of the encryption algorithm, where pk is the public key and m is the plaintext message.

**IND-CCA Security**
The IND-CCA (indistinguishability under chosen ciphertext attack) security notion is a strong security guarantee for PKE schemes. It ensures that an adversary cannot distinguish between the encryptions of two plaintext messages of its choice, even if it is allowed to make decryption queries on ciphertexts of its choice, with the restriction that it cannot submit the challenge ciphertext for decryption.

**Why Deterministic PKE Schemes Cannot Be IND-CCA Secure**
To see why a deterministic PKE scheme cannot be IND-CCA secure, consider the following attack scenario:

1. **Setup**: The adversary obtains the public key pk of the deterministic PKE scheme.

2. **Phase 1**: The adversary makes decryption queries on ciphertexts of its choice. Since the encryption scheme is deterministic, the adversary can observe the plaintext-ciphertext pairs and learn the encryption of specific plaintext messages.

3. **Challenge**: The adversary submits two equal-length plaintext messages, m0 and m1, on which it wishes to be challenged. The challenger selects a random bit b ∈ {0, 1} and computes the challenge ciphertext c* as c* = Enc(pk, mb). The challenger gives c* to the adversary.

4. **Phase 2**: The adversary can again make decryption queries, with the restriction that it cannot submit the challenge ciphertext c* for decryption. However, since the encryption scheme is deterministic, the adversary can simply submit c* for decryption in Phase 1 or Phase 2. This is because the deterministic property ensures that Enc(pk, mb) = c* for the bit b used by the challenger.

5. **Guess**: The adversary can now trivially determine the bit b used by the challenger by comparing the challenge ciphertext c* with the ciphertexts it obtained during its decryption queries. If c* matches the ciphertext corresponding to m0, then the adversary guesses b = 0; otherwise, it guesses b = 1.

This attack shows that an adversary can distinguish between the encryptions of two plaintext messages with high probability, even if it is allowed to make decryption queries. Therefore, a deterministic PKE scheme cannot be IND-CCA secure.

In summary, the deterministic property of a PKE scheme allows an adversary to trivially break the IND-CCA security notion by simply observing the encryption of specific plaintext messages and comparing them with the challenge ciphertext. This is why deterministic PKE schemes cannot provide the strong security guarantees required by the IND-CCA notion.