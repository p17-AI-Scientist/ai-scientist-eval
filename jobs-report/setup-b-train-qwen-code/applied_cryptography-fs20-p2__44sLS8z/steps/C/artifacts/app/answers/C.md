# Problem 2C: Generic Security and E&M Construction

## Generic Security in Authenticated Encryption

Generic security refers to the security of a cryptographic construction that holds regardless of the specific implementation of the underlying primitives, as long as those primitives are secure. In the context of AE schemes, generic security means that the composition of a symmetric encryption scheme and a MAC scheme should be secure as long as the encryption scheme is IND-CPA secure and the MAC scheme is secure (e.g., unforgeable under chosen-message attacks).

### Definition:

1. **Generic Security**:
   - A cryptographic construction is generically secure if its security can be reduced to the security of the underlying primitives.
   - This means that if the underlying primitives (e.g., encryption and MAC schemes) are secure, then the construction is secure, regardless of the specific details of the implementation.

2. **Security Reduction**:
   - To prove generic security, one typically shows a security reduction. This involves demonstrating that if an adversary can break the security of the construction, then that adversary can be used to break the security of at least one of the underlying primitives.
   - The security reduction should hold for any secure implementation of the underlying primitives.

## Why E&M is Not Generically Secure

The E&M (Encrypt-and-MAC) construction is not generically secure because its security depends on the specific implementation of the underlying primitives and how they are composed. Specifically, E&M can be vulnerable to certain types of attacks, such as chosen-ciphertext attacks, if the encryption scheme is not secure against these attacks.

### Demonstration:

1. **Chosen-Ciphertext Attacks (CCA)**:
   - In a chosen-ciphertext attack, the adversary has access to a decryption oracle and can submit ciphertexts to be decrypted.
   - The adversary can use this oracle to gain information about the plaintexts and potentially forge valid ciphertexts.

2. **Vulnerability of E&M**:
   - In the E&M construction, the plaintext is encrypted and then the MAC is computed on the plaintext.
   - An adversary can submit a ciphertext to the decryption oracle and observe whether the decryption succeeds or fails.
   - If the decryption fails, the adversary can infer that the ciphertext is not valid, and thus the MAC is not valid.
   - The adversary can use this information to forge valid ciphertexts by encrypting plaintexts and appending valid MAC tags.

3. **Example Attack**:
   - Suppose the adversary wants to forge a ciphertext for a plaintext m^*.
   - The adversary encrypts m^* to get the ciphertext c^* = Enc(k_E, m^*).
   - The adversary computes the MAC tag t^* = Tag(k_M, m^*) on the plaintext m^*.
   - The adversary submits the ciphertext (c^*, t^*) to the decryption oracle.
   - If the decryption succeeds, the adversary knows that (c^*, t^*) is a valid ciphertext for m^*.
   - If the decryption fails, the adversary can infer that the MAC tag t^* is not valid and can try again with a different MAC tag.

### Conclusion:

The E&M construction is not generically secure because its security depends on the specific implementation of the underlying primitives and how they are composed. The E&M construction can be vulnerable to chosen-ciphertext attacks, which means that it does not achieve generic security.
