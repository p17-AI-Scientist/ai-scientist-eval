# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question A (4 points)

A public key encryption (PKE) scheme consists of a triple of algorithms (KGen, Enc, Dec). Describe the function of each of these algorithms and explain what is meant by the correctness of a PKE scheme.

### Answer

A public key encryption (PKE) scheme is composed of three main algorithms:

1. **Key Generation (KGen):**
   - **Function:** The KGen algorithm generates a pair of keys: a public key and a private key.
   - **Description:** The public key is used for encryption and can be shared openly, while the private key is used for decryption and must be kept secret. The algorithm typically takes a security parameter as input and outputs the key pair.

2. **Encryption (Enc):**
   - **Function:** The Enc algorithm takes a plaintext message and a public key as input and outputs a ciphertext.
   - **Description:** The ciphertext is an encrypted version of the plaintext that can only be decrypted using the corresponding private key. The encryption process ensures that the plaintext cannot be derived from the ciphertext without the private key.

3. **Decryption (Dec):**
   - **Function:** The Dec algorithm takes a ciphertext and a private key as input and outputs the original plaintext message.
   - **Description:** The decryption process reverses the encryption process, allowing the recipient to retrieve the original plaintext from the ciphertext using their private key.

### Correctness of a PKE Scheme

The correctness of a PKE scheme refers to the guarantee that the decryption of an encryption of a plaintext using the corresponding key pair will yield the original plaintext. Mathematically, for a PKE scheme to be correct, the following must hold for all possible plaintext messages `m`:

\boxed{\mathsf{Dec}(\mathsf{sk}, \mathsf{Enc}(\mathsf{pk}, m)) = m}

where `\mathsf{pk}` is the public key, `\mathsf{sk}` is the private key, and `m` is the plaintext message. This ensures that the encryption and decryption processes are inverses of each other, preserving the integrity and confidentiality of the message.