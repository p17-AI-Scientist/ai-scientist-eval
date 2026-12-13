# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question A (4 points)

A public key encryption (PKE) scheme consists of a triple of algorithms (KGen, Enc, Dec). Describe the function of each of these algorithms and explain what is meant by the correctness of a PKE scheme.

### Solution

A public key encryption (PKE) scheme is composed of three main algorithms:

1. **Key Generation (KGen):**
   - **Function:** The KGen algorithm generates a pair of keys: a public key and a private key.
   - **Description:** The public key is used for encryption and can be shared openly, while the private key is used for decryption and must be kept secret. The security of the PKE scheme relies on the computational difficulty of deriving the private key from the public key.

2. **Encryption (Enc):**
   - **Function:** The Enc algorithm takes a plaintext message and a public key as inputs and produces a ciphertext.
   - **Description:** The encryption process transforms the plaintext into a ciphertext using the public key. This ensures that only someone with the corresponding private key can decrypt the ciphertext back to the original plaintext.

3. **Decryption (Dec):**
   - **Function:** The Dec algorithm takes a ciphertext and a private key as inputs and produces the original plaintext.
   - **Description:** The decryption process reverses the encryption process, transforming the ciphertext back into the plaintext using the private key.

### Correctness of a PKE Scheme

The correctness of a PKE scheme is a fundamental property that ensures the decryption of an encrypted message yields the original plaintext with high probability. Formally, for a PKE scheme to be correct, the following must hold:

For all security parameters λ, for all (pk, sk) output by KGen(1^λ), and for all messages m in the message space M:

Dec(sk, Enc(pk, m)) = m

This means that when a message m is encrypted using the public key pk and then decrypted using the corresponding private key sk, the original message m is recovered. The correctness property is essential for the practical use of a PKE scheme, as it guarantees that the encryption and decryption processes are inverses of each other, ensuring reliable communication.