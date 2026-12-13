# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question C (2 points)

Explain why a PKE scheme in which Enc is deterministic cannot be IND-CCA secure.

### Answer

A public key encryption (PKE) scheme in which the encryption algorithm (Enc) is deterministic cannot be IND-CCA secure. Here's the reasoning:

1. **Deterministic Encryption:** In a deterministic encryption scheme, the same plaintext message always produces the same ciphertext when encrypted with the same public key. This means that the encryption process is not randomized.

2. **IND-CCA Security:** The IND-CCA (Indistinguishability under Chosen Ciphertext Attack) security notion requires that an adversary cannot distinguish between the encryptions of two plaintext messages of its choice, even if it can ask for the decryptions of chosen ciphertexts. This notion ensures that the encryption scheme is secure against adaptive chosen ciphertext attacks.

3. **Security Flaw:** If the encryption scheme is deterministic, an adversary can exploit this property to break the IND-CCA security. Specifically, the adversary can submit the challenge ciphertext (which is the encryption of one of the two plaintext messages) to the decryption oracle during the decryption queries phase. Since the encryption is deterministic, the decryption oracle will return the corresponding plaintext. This allows the adversary to determine which plaintext was encrypted, thereby violating the IND-CCA security notion.

4. **Conclusion:** Therefore, a PKE scheme with a deterministic encryption algorithm cannot be IND-CCA secure because it allows an adversary to distinguish between the encryptions of two plaintext messages by using the decryption oracle. This highlights the importance of using randomized encryption schemes to achieve IND-CCA security.