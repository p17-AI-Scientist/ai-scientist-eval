# Problem 2, Question F: Using Key Derivation Function to Address EtM Issues

## Introduction

In the previous example, we demonstrated that the Encrypt-then-Mac (EtM) construction can fail to provide Authenticated Encryption (AE) security if the same key is used in both the symmetric encryption and MAC scheme components. In this answer, we will explain how a Key Derivation Function (KDF) can be used to address the issues arising in that EtM example.

## Key Derivation Function (KDF)

A Key Derivation Function is a cryptographic function that derives one or more secret keys from a secret value, such as a master key or a password. KDFs are designed to be computationally intensive, making brute-force attacks more difficult. They can also introduce randomness and salience into the derived keys, enhancing their security.

## Addressing EtM Issues with KDF

To address the issues arising in the EtM example, we can use a KDF to derive distinct keys for the symmetric encryption and MAC scheme components from a single master key. This approach ensures that the component schemes use different keys, mitigating the security implications demonstrated in the previous example.

### Key Derivation Process

1. **Master Key Generation:**
   - Generate a random master key MK ∈ {0,1}^n

2. **Key Derivation:**
   - Derive a key for the symmetric encryption scheme, KE, using the KDF:
     - KE ← KDF(MK, "EncryptionKey", n)
   - Derive a key for the MAC scheme, KM, using the KDF:
     - KM ← KDF(MK, "MACKey", n)

In this process, the KDF takes the master key MK, a label ("EncryptionKey" or "MACKey"), and the key length n as inputs and outputs a derived key. The label ensures that the derived keys are distinct, even if they are of the same length.

### EtM Construction with Derived Keys

Using the derived keys, the EtM construction can be defined as follows:

1. **Key Generation:**
   - Generate a random master key MK
   - Derive the keys KE and KM using the KDF as described above
   - The combined key is K = (KE, KM)

2. **Encryption:**
   - Encrypt the plaintext P using the encryption key KE: C ← Enc(KE, P)
   - Generate a MAC tag for the ciphertext C using the MAC key KM: T ← Tag(KM, C)
   - The ciphertext is the pair (C, T)

3. **Decryption:**
   - Verify the MAC tag T using the MAC key KM: Vfy(KM, C, T)
   - If the verification fails, output ⊥ (indicating an invalid ciphertext)
   - Otherwise, decrypt the ciphertext C using the encryption key KE: P ← Dec(KE, C)
   - Output the plaintext P

## Security Implications

By using a KDF to derive distinct keys for the symmetric encryption and MAC scheme components, we can address the issues arising in the EtM example. Here's how:

### Confidentiality

Using distinct keys for the encryption and MAC schemes ensures that the confidentiality of the encrypted messages is preserved. Even if an adversary observes multiple ciphertexts generated using the same master key, the distinct keys make it difficult to infer information about the plaintexts through XOR operations or other analyses.

### Integrity

Using distinct keys for the encryption and MAC schemes also ensures that the integrity of the ciphertexts is preserved. Since the MAC key is derived independently of the encryption key, an adversary cannot forge a valid ciphertext that decrypts to a different plaintext without knowledge of the MAC key. This protects against integrity attacks demonstrated in the previous example.

## Conclusion

In this answer, we have explained how a Key Derivation Function can be used to address the issues arising in the EtM example. By deriving distinct keys for the symmetric encryption and MAC scheme components from a single master key, we can ensure the confidentiality and integrity of the encrypted messages. This approach provides a secure and modular way to build AE schemes using well-established primitives.