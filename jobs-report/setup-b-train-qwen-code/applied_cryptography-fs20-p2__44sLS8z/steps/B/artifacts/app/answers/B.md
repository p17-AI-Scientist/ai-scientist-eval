# Problem 2B: Composition of Symmetric Encryption and MAC Schemes

## EtM (Encrypt-then-MAC)

In the EtM construction, the plaintext is first encrypted, and then the ciphertext is authenticated.

### Description:

1. **Key Generation**:
   - Generate an encryption key k_E using KGen_E.
   - Generate a MAC key k_M using KGen_M.

2. **Encryption**:
   - Encrypt the plaintext m using the encryption algorithm Enc with key k_E to get the ciphertext c = Enc(k_E, m).
   - Compute the MAC tag t = Tag(k_M, c) on the ciphertext c.
   - The final ciphertext is (c, t).

3. **Decryption**:
   - Verify the MAC tag t on the ciphertext c using the verification algorithm Vfy with key k_M.
   - If the verification fails, output \bot.
   - If the verification succeeds, decrypt the ciphertext c using the decryption algorithm Dec with key k_E to get the plaintext m = Dec(k_E, c).

### Advantages:

- **Security**: EtM provides both confidentiality and integrity. The encryption of the plaintext ensures confidentiality, and the MAC on the ciphertext ensures integrity.
- **Simplicity**: The construction is straightforward and easy to understand.

### Disadvantages:

- **Performance**: The EtM construction requires two passes over the data, which can be less efficient compared to other constructions.

## MtE (MAC-then-Encrypt)

In the MtE construction, the plaintext is first authenticated, and then the authenticated data is encrypted.

### Description:

1. **Key Generation**:
   - Generate an encryption key k_E using KGen_E.
   - Generate a MAC key k_M using KGen_M.

2. **Encryption**:
   - Compute the MAC tag t = Tag(k_M, m) on the plaintext m.
   - Encrypt the plaintext m and the MAC tag t using the encryption algorithm Enc with key k_E to get the ciphertext c = Enc(k_E, (m, t)).
   - The final ciphertext is c.

3. **Decryption**:
   - Decrypt the ciphertext c using the decryption algorithm Dec with key k_E to get the plaintext and MAC tag (m, t) = Dec(k_E, c).
   - Verify the MAC tag t on the plaintext m using the verification algorithm Vfy with key k_M.
   - If the verification fails, output \bot.
   - If the verification succeeds, output the plaintext m.

### Advantages:

- **Security**: MtE provides both confidentiality and integrity. The MAC on the plaintext ensures integrity, and the encryption of the authenticated data ensures confidentiality.
- **Performance**: MtE can be more efficient than EtM in some cases, as it may require only one pass over the data.

### Disadvantages:

- **Security**: MtE can be vulnerable to certain types of attacks, such as chosen-ciphertext attacks, if the encryption scheme is not secure against these attacks.

## E&M (Encrypt-and-MAC)

In the E&M construction, the plaintext is encrypted and authenticated in parallel.

### Description:

1. **Key Generation**:
   - Generate an encryption key k_E using KGen_E.
   - Generate a MAC key k_M using KGen_M.

2. **Encryption**:
   - Encrypt the plaintext m using the encryption algorithm Enc with key k_E to get the ciphertext c = Enc(k_E, m).
   - Compute the MAC tag t = Tag(k_M, m) on the plaintext m.
   - The final ciphertext is (c, t).

3. **Decryption**:
   - Decrypt the ciphertext c using the decryption algorithm Dec with key k_E to get the plaintext m = Dec(k_E, c).
   - Verify the MAC tag t on the plaintext m using the verification algorithm Vfy with key k_M.
   - If the verification fails, output \bot.
   - If the verification succeeds, output the plaintext m.

### Advantages:

- **Security**: E&M provides both confidentiality and integrity. The encryption of the plaintext ensures confidentiality, and the MAC on the plaintext ensures integrity.
- **Performance**: E&M can be more efficient than EtM in some cases, as it may require only one pass over the data.

### Disadvantages:

- **Security**: E&M can be vulnerable to certain types of attacks, such as chosen-ciphertext attacks, if the encryption scheme is not secure against these attacks.
