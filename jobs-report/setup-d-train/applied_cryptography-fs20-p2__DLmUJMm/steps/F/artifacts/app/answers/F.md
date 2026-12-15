# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question F: Using Key Derivation Function (KDF) to Address EtM Issues

### Key Separation
- **Problem**: In the EtM example, using the same key for both encryption and MAC leads to security vulnerabilities, as demonstrated by the confidentiality and integrity attacks.
- **Solution**: Use a KDF to derive two distinct keys from a single master key. One key will be used for encryption, and the other for MAC. This ensures that the compromise of one key does not automatically compromise the other.

### Implementation
- **Master Key**: Start with a single master key $K$.
- **Derivation**: Use a KDF to derive two keys:
  - $K_{\text{enc}} = \text{KDF}(K, \text{info}_1)$ for encryption.
  - $K_{\text{mac}} = \text{KDF}(K, \text{info}_2)$ for MAC.
- Here, $\text{info}_1$ and $\text{info}_2$ are distinct context strings or labels that ensure the derived keys are different.

### Security Benefits
- **Confidentiality**: The encryption key $K_{\text{enc}}$ is used solely for encrypting the plaintext. Even if an adversary gains access to the ciphertext and the MAC tag, they cannot easily derive the encryption key from the MAC key or vice versa.
- **Integrity**: The MAC key $K_{\text{mac}}$ is used solely for generating and verifying the MAC tag. This separation ensures that an adversary cannot forge a valid MAC tag for a tampered ciphertext without knowing the MAC key.

### Example Using HMAC-Based KDF
One common approach is to use HMAC (Hash-based Message Authentication Code) as a KDF. For instance:

- **Derivation**: 
  - $K_{\text{enc}} = \text{HMAC}(K, \"encryption_key\$)
  - $K_{\text{mac}} = \text{HMAC}(K, \"mac_key\$)

- **Usage**: 
  - **Encryption**: Use $K_{\text{enc}}$ to encrypt the plaintext.
  - **MAC Generation**: Use $K_{\text{mac}}$ to generate the MAC tag of the ciphertext.

### Conclusion
By using a KDF to derive separate keys for encryption and MAC, the EtM construction can achieve both confidentiality and integrity. This approach ensures that the same key is not used for both operations, thereby mitigating the vulnerabilities demonstrated in the example. The use of a KDF provides a robust and secure method for key separation, enhancing the overall security of the EtM construction.