# Problem 2, Question B: Composition of Symmetric Encryption and MAC Schemes

## Encrypt-then-Mac (EtM)

**Description:**

In the EtM composition, the plaintext is first encrypted using the symmetric encryption scheme, and then the ciphertext is authenticated using the MAC scheme. The algorithms for EtM are defined as follows:

1. Key Generation:
   - Generate a key for encryption, KE ← KGen_E(1^n)
   - Generate a key for MAC, KM ← KGen_M(1^n)
   - The combined key is K = (KE, KM)

2. Encryption:
   - Encrypt the plaintext P using the encryption key KE: C ← Enc(KE, P)
   - Generate a MAC tag for the ciphertext C using the MAC key KM: T ← Tag(KM, C)
   - The ciphertext is the pair (C, T)

3. Decryption:
   - Verify the MAC tag T using the MAC key KM: Vfy(KM, C, T)
   - If the verification fails, output ⊥ (indicating an invalid ciphertext)
   - Otherwise, decrypt the ciphertext C using the encryption key KE: P ← Dec(KE, C)
   - Output the plaintext P

**Advantages:**

- Provides both confidentiality and integrity
- Secure against chosen ciphertext attacks (CCA)
- Parallelizable encryption and authentication steps

## Mac-then-Encrypt (MtE)

**Description:**

In the MtE composition, the plaintext is first authenticated using the MAC scheme, and then the authenticated plaintext is encrypted using the symmetric encryption scheme. The algorithms for MtE are defined as follows:

1. Key Generation:
   - Generate a key for encryption, KE ← KGen_E(1^n)
   - Generate a key for MAC, KM ← KGen_M(1^n)
   - The combined key is K = (KE, KM)

2. Encryption:
   - Generate a MAC tag for the plaintext P using the MAC key KM: T ← Tag(KM, P)
   - Encrypt the plaintext P and the MAC tag T using the encryption key KE: C ← Enc(KE, (P, T))
   - The ciphertext is C

3. Decryption:
   - Decrypt the ciphertext C using the encryption key KE: (P, T) ← Dec(KE, C)
   - Verify the MAC tag T using the MAC key KM: Vfy(KM, P, T)
   - If the verification fails, output ⊥ (indicating an invalid ciphertext)
   - Otherwise, output the plaintext P

**Advantages:**

- Provides both confidentiality and integrity
- Secure against chosen plaintext attacks (CPA)
- Efficient for streaming data

## Encrypt-and-Mac (E&M)

**Description:**

In the E&M composition, the plaintext is encrypted using the symmetric encryption scheme, and the plaintext is authenticated using the MAC scheme. The algorithms for E&M are defined as follows:

1. Key Generation:
   - Generate a key for encryption, KE ← KGen_E(1^n)
   - Generate a key for MAC, KM ← KGen_M(1^n)
   - The combined key is K = (KE, KM)

2. Encryption:
   - Encrypt the plaintext P using the encryption key KE: C ← Enc(KE, P)
   - Generate a MAC tag for the plaintext P using the MAC key KM: T ← Tag(KM, P)
   - The ciphertext is the pair (C, T)

3. Decryption:
   - Decrypt the ciphertext C using the encryption key KE: P ← Dec(KE, C)
   - Verify the MAC tag T using the MAC key KM: Vfy(KM, P, T)
   - If the verification fails, output ⊥ (indicating an invalid ciphertext)
   - Otherwise, output the plaintext P

**Advantages:**

- Provides both confidentiality and integrity
- Secure against chosen plaintext attacks (CPA)
- Simple and straightforward implementation

## Comparison and Security Considerations

Each composition method has its own advantages and security considerations. EtM is generally preferred for its security against CCA and parallelizable steps. MtE is efficient for streaming data but may be vulnerable to certain attacks if not implemented carefully. E&M is simple and secure against CPA but may not provide the same level of security as EtM against CCA.
