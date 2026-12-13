# Problem 2E: Example of EtM Construction Failure with Shared Key

## Example Involving CBC-mode Encryption and CBC-MAC

### Message Space

For this example, we consider a restricted message space where all messages are exactly one block long. This means that each message $ M$ can be represented as a single block $ M$.

### CBC-mode Encryption

CBC-mode encryption uses an initialization vector (IV) and a block cipher to encrypt plaintexts. The encryption process is as follows:

1. **Key Generation**: Generate a key $ K$ for the block cipher.
2. **Encryption**:
   - Choose a random IV $ IV$.
   - For a plaintext $ M$, compute the ciphertext block $ C$ as follows:
     ```
     C = E_K(M \oplus IV)
     ```
   - The ciphertext is the pair $ (IV, C)$.

### CBC-MAC

CBC-MAC uses the same block cipher and key $ K$ to compute a message authentication code (MAC). The MAC computation process is as follows:

1. **Key Generation**: Use the same key $ K$ as the encryption scheme.
2. **MAC Computation**:
   - Choose a fixed IV $ IV_{MAC}$ (often zero).
   - For a plaintext $ M$, compute the MAC tag $ T$ as follows:
     ```
     T = E_K(M \oplus IV_{MAC})
     ```

### EtM Construction with Shared Key

In the EtM construction with a shared key, the plaintext is first encrypted using CBC-mode encryption, and then the MAC is applied to the ciphertext using CBC-MAC. The encryption process is as follows:

1. **Key Generation**: Generate a key $ K$ for both the encryption and MAC schemes.
2. **Encryption**:
   - Encrypt the plaintext $ M$ using CBC-mode encryption to get the ciphertext $ (IV, C)$.
   - Compute the MAC tag $ T$ of the ciphertext $ (IV, C)$ using CBC-MAC.
   - The final ciphertext is the triple $ (IV, C, T)$.

### Attacks on Confidentiality and Integrity

#### Attack on Confidentiality

An adversary can exploit the shared key to break the confidentiality of the EtM construction. Here's how:

1. **Adversary's Goal**: The adversary wants to distinguish between the encryptions of two plaintexts $ M_0$ and $ M_1$.

2. **Challenge Phase**:
   - The adversary submits two plaintexts $ M_0$ and $ M_1$ of equal length to the challenger.
   - The challenger flips a fair coin $ b \in \{0, 1\}$ and computes the ciphertext $ (IV, C) = (IV, E_K(M_b \oplus IV))$.
   - The challenger then computes the MAC tag $ T = E_K((IV, C) \oplus IV_{MAC})$ and returns the triple $ (IV, C, T)$ to the adversary.

3. **Adversary's Advantage**:
   - The adversary can compute the MAC tag $ T$ for both $ (IV, E_K(M_0 \oplus IV))$ and $ (IV, E_K(M_1 \oplus IV))$ using the same key $ K$.
   - By comparing the observed tag $ T$ with the computed tags, the adversary can determine the value of $ b$.

4. **Conclusion**: The adversary's advantage in distinguishing between the encryptions of $ M_0$ and $ M_1$ is significant, demonstrating that the EtM construction fails to provide confidentiality when the same key is used for both encryption and MAC schemes.

#### Attack on Integrity

An adversary can also exploit the shared key to break the integrity of the EtM construction. Here's how:

1. **Adversary's Goal**: The adversary wants to produce a valid ciphertext $ (IV^*, C^*, T^*)$ that the decryption algorithm accepts as valid, but $ (IV^*, C^*, T^*)$ was not produced by the encryption algorithm.

2. **Query Phase**:
   - The adversary can query the encryption oracle with plaintexts of its choice and receive the corresponding ciphertexts and MAC tags.
   - The adversary can also query the decryption oracle with ciphertexts and MAC tags of its choice and receive the corresponding plaintexts or an error message.

3. **Forgery Attempt**:
   - The adversary chooses a ciphertext $ (IV^*, C^*)$ and computes the MAC tag $ T^* = E_K((IV^*, C^*) \oplus IV_{MAC})$ using the same key $ K$.
   - The adversary then submits the triple $ (IV^*, C^*, T^*)$ to the decryption oracle.

4. **Adversary's Advantage**:
   - Since the MAC tag $ T^*$ is computed using the same key $ K$ as the encryption scheme, the decryption algorithm will accept $ (IV^*, C^*, T^*)$ as valid.
   - The adversary can produce a valid ciphertext without knowing the plaintext, demonstrating that the EtM construction fails to provide integrity when the same key is used for both encryption and MAC schemes.

### Summary

- **Confidentiality**: The EtM construction fails to provide confidentiality when the same key is used for both encryption and MAC schemes. An adversary can exploit the shared key to distinguish between the encryptions of two plaintexts.
- **Integrity**: The EtM construction fails to provide integrity when the same key is used for both encryption and MAC schemes. An adversary can produce a valid ciphertext without knowing the plaintext.

This example demonstrates that the EtM construction can fail to provide authenticated encryption security if the same key is used in both the symmetric encryption and MAC scheme components.