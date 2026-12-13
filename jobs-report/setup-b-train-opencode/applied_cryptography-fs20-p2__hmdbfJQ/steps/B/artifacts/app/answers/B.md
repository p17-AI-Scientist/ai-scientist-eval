# Problem 2B: Compositions of Symmetric Encryption and MAC Schemes

## EtM (Encrypt-then-MAC)

In the EtM construction, the plaintext is first encrypted, and then the MAC is applied to the ciphertext.

### Description:

1. **Key Generation**:
   - Generate a key for the encryption scheme: $ K_E \leftarrow KGen_E()$
   - Generate a key for the MAC scheme: $ K_M \leftarrow KGen_M()$

2. **Encryption**:
   - Encrypt the plaintext M using the encryption scheme: $ C \leftarrow Enc(K_E, M)$
   - Compute the MAC of the ciphertext C using the MAC scheme: $ T \leftarrow Tag(K_M, C)$
   - The ciphertext is the pair (C, T)

3. **Decryption**:
   - Verify the MAC of the ciphertext C using the MAC scheme: $ Vfy(K_M, C, T)$
   - If the MAC verification fails, output an error
   - Otherwise, decrypt the ciphertext C using the encryption scheme: $ M \leftarrow Dec(K_E, C)$

### Diagram:

```
Plaintext M
   |
   v
Encrypt (Enc)
   |
   v
Ciphertext C
   |
   v
MAC (Tag)
   |
   v
(C, T)
```

## MtE (MAC-then-Encrypt)

In the MtE construction, the plaintext is first MACed, and then the resulting tag and plaintext are encrypted together.

### Description:

1. **Key Generation**:
   - Generate a key for the encryption scheme: $ K_E \leftarrow KGen_E()$
   - Generate a key for the MAC scheme: $ K_M \leftarrow KGen_M()$

2. **Encryption**:
   - Compute the MAC of the plaintext M using the MAC scheme: $ T \leftarrow Tag(K_M, M)$
   - Encrypt the plaintext M and the tag T using the encryption scheme: $ C \leftarrow Enc(K_E, (M, T))$
   - The ciphertext is C

3. **Decryption**:
   - Decrypt the ciphertext C using the encryption scheme: $ (M, T) \leftarrow Dec(K_E, C)$
   - Verify the MAC of the plaintext M using the MAC scheme: $ Vfy(K_M, M, T)$
   - If the MAC verification fails, output an error
   - Otherwise, output the plaintext M

### Diagram:

```
Plaintext M
   |
   v
MAC (Tag)
   |
   v
(M, T)
   |
   v
Encrypt (Enc)
   |
   v
Ciphertext C
```

## E&M (Encrypt-and-MAC)

In the E&M construction, the plaintext is encrypted and MACed in parallel. The ciphertext and the MAC are then combined.

### Description:

1. **Key Generation**:
   - Generate a key for the encryption scheme: $ K_E \leftarrow KGen_E()$
   - Generate a key for the MAC scheme: $ K_M \leftarrow KGen_M()$

2. **Encryption**:
   - Encrypt the plaintext M using the encryption scheme: $ C \leftarrow Enc(K_E, M)$
   - Compute the MAC of the plaintext M using the MAC scheme: $ T \leftarrow Tag(K_M, M)$
   - The ciphertext is the pair (C, T)

3. **Decryption**:
   - Separate the ciphertext C and the tag T from the pair (C, T)
   - Verify the MAC of the plaintext M using the MAC scheme: $ Vfy(K_M, M, T)$
   - If the MAC verification fails, output an error
   - Otherwise, decrypt the ciphertext C using the encryption scheme: $ M \leftarrow Dec(K_E, C)$

### Diagram:

```
Plaintext M
   |
   +-----------------+
   |                 |
   v                 v
Encrypt (Enc)    MAC (Tag)
   |                 |
   v                 v
Ciphertext C     Tag T
   |                 |
   +-----------------+
         |
         v
(C, T)
```

## Summary

- **EtM (Encrypt-then-MAC)**: The plaintext is first encrypted, and then the MAC is applied to the ciphertext.
- **MtE (MAC-then-Encrypt)**: The plaintext is first MACed, and then the resulting tag and plaintext are encrypted together.
- **E&M (Encrypt-and-MAC)**: The plaintext is encrypted and MACed in parallel, and the ciphertext and the MAC are combined.

Each of these compositions provides different security guarantees and trade-offs. The EtM construction is generally considered the most secure as it provides both confidentiality and integrity in a way that is resistant to certain types of attacks.