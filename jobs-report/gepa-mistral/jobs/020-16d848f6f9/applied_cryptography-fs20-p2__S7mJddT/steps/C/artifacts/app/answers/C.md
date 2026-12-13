# Generic Security and E&M Composition

## Generic Security

In the context of Authenticated Encryption (AE) schemes, *generic security* refers to the security guarantees that a scheme provides regardless of the specific implementation details of the underlying primitives (e.g., encryption and MAC schemes). A generically secure AE scheme ensures that the combination of the encryption and MAC schemes provides both confidentiality and integrity in a way that is robust against a wide range of attacks.

## E&M Composition and Generic Security

The E&M (Encrypt-and-MAC) composition is not generically secure. This is because the E&M composition does not ensure that the encryption and MAC operations are performed in a way that prevents certain types of attacks. Specifically, the E&M composition is vulnerable to *replay attacks* and *chosen ciphertext attacks* (CCA).

### Replay Attacks

In a replay attack, an adversary captures a valid ciphertext and resends it to the recipient, potentially causing the recipient to perform an action multiple times. The E&M composition is vulnerable to replay attacks because it does not include a mechanism to ensure the freshness of the ciphertext. Since the MAC is computed on the plaintext and not on the ciphertext, an adversary can replay a previously seen ciphertext, and the recipient will accept it as valid.

### Chosen Ciphertext Attacks (CCA)

In a chosen ciphertext attack, an adversary has access to a decryption oracle and can submit ciphertexts to be decrypted. The E&M composition is vulnerable to CCA because the MAC is computed on the plaintext, not on the ciphertext. An adversary can submit a ciphertext to the decryption oracle, receive the corresponding plaintext, and then compute the MAC on the plaintext to create a valid ciphertext. This allows the adversary to bypass the integrity check and potentially decrypt arbitrary ciphertexts.

## Conclusion

The E&M composition does not achieve generic security because it is vulnerable to replay attacks and chosen ciphertext attacks. To achieve generic security, AE schemes should use compositions like EtM (Encrypt-then-MAC) or MtE (MAC-then-Encrypt), which provide stronger security guarantees against these types of attacks.