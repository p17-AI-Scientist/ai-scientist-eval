# Problem 3, Question A: RSA Encryption

## Description of PKE Scheme Algorithms

1. **Key Generation (KGen)**:
   - **Function**: The KGen algorithm generates a pair of cryptographic keys: a public key and a private key.
   - **Process**: It takes a security parameter \`1^n\` as input and outputs a public key (PK) and a private key (SK):
     ```
     (PK, SK) \leftarrow \text{KGen}(1^n)
     ```

2. **Encryption (Enc)**:
   - **Function**: The Enc algorithm encrypts a plaintext message using the recipient's public key.
   - **Process**: It takes a plaintext message (M) and the recipient's public key (PK) as input, and outputs a ciphertext (C):
     ```
     C \leftarrow \text{Enc}(PK, M)
     ```

3. **Decryption (Dec)**:
   - **Function**: The Dec algorithm decrypts a ciphertext back into the original plaintext message using the recipient's private key.
   - **Process**: It takes a ciphertext (C) and the recipient's private key (SK) as input, and outputs the original plaintext message (M):
     ```
     M \leftarrow \text{Dec}(SK, C)
     ```

## Correctness of a PKE Scheme

The correctness of a public key encryption scheme ensures that a message encrypted with the public key can be correctly decrypted with the corresponding private key. Formally, for all security parameters \`1^n\` and all plaintext messages \`M\`:

```
\text{Dec}(SK, \text{Enc}(PK, M)) = M
```

where (PK, SK) \leftarrow \text{KGen}(1^n).

This property guarantees the reliability and security of the encryption scheme.
