# Problem 2B: Composing Symmetric Encryption and MAC Schemes

## EtM (Encrypt-then-MAC)

In the EtM construction, the plaintext is first encrypted, and then the MAC is applied to the ciphertext.

### Description:

1. **Key Generation**:
   - Generate an encryption key $k_E$ using $KGen_E$.
   - Generate a MAC key $k_M$ using $KGen_M$.

2. **Encryption**:
   - Encrypt the plaintext $m$ using the encryption key $k_E$ to get the ciphertext $c = \text{Enc}(k_E, m)$.
   - Compute the MAC tag $t = \text{Tag}(k_M, c)$ on the ciphertext $c$.
   - The final ciphertext is $(c, t)$.

3. **Decryption**:
   - Verify the MAC tag $t$ on the ciphertext $c$ using the MAC key $k_M$.
   - If the verification fails, output $\bot$.
   - If the verification succeeds, decrypt the ciphertext $c$ using the encryption key $k_E$ to get the plaintext $m = \text{Dec}(k_E, c)$.

### Diagram:

```
Plaintext m
   |
   v
Encryption (Enc)
   |
   v
Ciphertext c
   |
   v
MAC (Tag)
   |
   v
Ciphertext with MAC (c, t)
```

## MtE (MAC-then-Encrypt)

In the MtE construction, the plaintext is first MAC'ed, and then the resulting tag and plaintext are encrypted together.

### Description:

1. **Key Generation**:
   - Generate an encryption key $k_E$ using $KGen_E$.
   - Generate a MAC key $k_M$ using $KGen_M$.

2. **Encryption**:
   - Compute the MAC tag $t = \text{Tag}(k_M, m)$ on the plaintext $m$.
   - Encrypt the plaintext $m$ and the MAC tag $t$ using the encryption key $k_E$ to get the ciphertext $c = \text{Enc}(k_E, (m, t))$.
   - The final ciphertext is $c$.

3. **Decryption**:
   - Decrypt the ciphertext $c$ using the encryption key $k_E$ to get the plaintext $m$ and the MAC tag $t$.
   - Verify the MAC tag $t$ on the plaintext $m$ using the MAC key $k_M$.
   - If the verification fails, output $\bot$.
   - If the verification succeeds, output the plaintext $m$.

### Diagram:

```
Plaintext m
   |
   v
MAC (Tag)
   |
   v
Plaintext with MAC (m, t)
   |
   v
Encryption (Enc)
   |
   v
Ciphertext c
```

## E&M (Encrypt-and-MAC)

In the E&M construction, the plaintext is encrypted and MAC'ed in parallel. The ciphertext and the MAC tag are then combined.

### Description:

1. **Key Generation**:
   - Generate an encryption key $k_E$ using $KGen_E$.
   - Generate a MAC key $k_M$ using $KGen_M$.

2. **Encryption**:
   - Encrypt the plaintext $m$ using the encryption key $k_E$ to get the ciphertext $c = \text{Enc}(k_E, m)$.
   - Compute the MAC tag $t = \text{Tag}(k_M, m)$ on the plaintext $m$.
   - The final ciphertext is $(c, t)$.

3. **Decryption**:
   - Decrypt the ciphertext $c$ using the encryption key $k_E$ to get the plaintext $m$.
   - Verify the MAC tag $t$ on the plaintext $m$ using the MAC key $k_M$.
   - If the verification fails, output $\bot$.
   - If the verification succeeds, output the plaintext $m$.

### Diagram:

```
Plaintext m
   |
   +-----------------+
   |                 |
   v                 v
Encryption (Enc)  MAC (Tag)
   |                 |
   v                 v
Ciphertext c     MAC tag t
   |                 |
   +-----------------+
   |
   v
Ciphertext with MAC (c, t)
```

## Summary

- **EtM (Encrypt-then-MAC)**: The plaintext is encrypted first, and then the MAC is applied to the ciphertext.
- **MtE (MAC-then-Encrypt)**: The plaintext is MAC'ed first, and then the resulting tag and plaintext are encrypted together.
- **E&M (Encrypt-and-MAC)**: The plaintext is encrypted and MAC'ed in parallel, and the ciphertext and MAC tag are combined.

Each of these compositions has its own security properties and trade-offs. The EtM construction is generally considered the most secure as it provides both confidentiality and integrity in a way that is resistant to various attacks.