### Answer to Problem 3, Question C

A deterministic encryption scheme is one where the same plaintext always produces the same ciphertext when encrypted with the same public key. This property can lead to serious security vulnerabilities, particularly in the context of IND-CCA security.

### Why a Deterministic PKE Scheme Cannot Be IND-CCA Secure

1. **Indistinguishability Under Chosen Plaintext Attack (IND-CPA)**:
   - In IND-CPA security, the adversary should not be able to distinguish between the encryptions of two chosen plaintexts. A deterministic encryption scheme inherently fails this notion because the same plaintext will always encrypt to the same ciphertext. This means that an adversary can trivially distinguish between the encryptions of two plaintexts by comparing the ciphertexts.

2. **Chosen Ciphertext Attack (CCA) Implications**:
   - IND-CCA security is a stronger notion that includes resistance to chosen ciphertext attacks. In a deterministic encryption scheme, if an adversary can obtain the encryption of a specific plaintext, they can use this ciphertext to decrypt other ciphertexts that encrypt to the same plaintext. This is because the ciphertext directly reveals the plaintext in a deterministic scheme.
   - Furthermore, in a deterministic scheme, an adversary can create a ciphertext by encrypting a guessed plaintext and then submit it to the decryption oracle to check if the guess is correct. This adaptive chosen ciphertext attack can be used to decrypt any ciphertext, completely breaking the security of the scheme.

3. **Example Attack Scenario**:
   - Suppose an adversary wants to decrypt a challenge ciphertext \[c^*\]. In a deterministic scheme, the adversary can encrypt a guessed plaintext \[m'\] and compare it to \[c^*\]. If they match, the adversary has successfully decrypted \[c^*\]. This attack leverages the deterministic nature of the encryption scheme to bypass the need for a private key.

4. **Conclusion**:
   - The deterministic nature of the encryption scheme allows an adversary to trivially break the IND-CCA security notion. Therefore, a PKE scheme in which the Enc algorithm is deterministic cannot be IND-CCA secure. To achieve IND-CCA security, the encryption scheme must be probabilistic, ensuring that the same plaintext encrypts to different ciphertexts each time, making it difficult for an adversary to distinguish or decrypt ciphertexts without the private key.
