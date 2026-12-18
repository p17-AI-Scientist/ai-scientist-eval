```markdown
# Problem 3 - Question A

## Algorithms in a Public Key Encryption (PKE) Scheme

1. **Key Generation (KGen)**:
   - **Function**: The KGen algorithm generates a pair of keys, a public key (PK) and a private key (SK). These keys are used for encryption and decryption respectively.
   - **Mathematically**: \( (PK, SK) \leftarrow \text{KGen}(1^n) \), where \(1^n\) represents the security parameter.

2. **Encryption (Enc)**:
   - **Function**: The Enc algorithm takes a plaintext message \( m \) and the recipient's public key \( PK \) to produce a ciphertext \( c \). The ciphertext is intended to be unintelligible to anyone who does not possess the corresponding private key.
   - **Mathematically**: \( c \leftarrow \text{Enc}(PK, m) \).

3. **Decryption (Dec)**:
   - **Function**: The Dec algorithm takes a ciphertext \( c \) and the corresponding private key \( SK \) to recover the original plaintext message \( m \).
   - **Mathematically**: \( m \leftarrow \text{Dec}(SK, c) \).

## Correctness of a PKE Scheme

The correctness of a PKE scheme is a fundamental security requirement. It ensures that the decryption of an encryption of a plaintext message yields back the original plaintext message with overwhelming probability. Formally, for all \( n \), all \( (PK, SK) \) output by KGen on input \( 1^n \), and all plaintext messages \( m \), the following probability should be 1 (or very close to 1):

\[ \Pr[\text{Dec}(SK, \text{Enc}(PK, m)) = m] = 1 \]

In other words, for any message \( m \), if you encrypt \( m \) with the public key \( PK \) and then decrypt the resulting ciphertext with the corresponding private key \( SK \), you should get back the original message \( m \). This property is essential for the practical use of the encryption scheme.
```
