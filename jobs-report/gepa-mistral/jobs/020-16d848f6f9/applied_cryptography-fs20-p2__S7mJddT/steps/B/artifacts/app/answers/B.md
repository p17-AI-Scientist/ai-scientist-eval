# Composition of Symmetric Encryption and MAC Schemes

## EtM (Encrypt-then-MAC)

In the EtM (Encrypt-then-MAC) composition, the plaintext is first encrypted using the symmetric encryption scheme, and then the ciphertext is authenticated using the MAC scheme. The algorithms for EtM are as follows:

- **KGen**: Generate two keys, one for encryption (kE) and one for MAC (kM).
- **Enc**: Encrypt the plaintext using the encryption key kE.
- **Tag**: Compute the MAC tag on the ciphertext using the MAC key kM.
- **Dec**: Decrypt the ciphertext using the encryption key kE.
- **Vfy**: Verify the MAC tag on the ciphertext using the MAC key kM.

The EtM composition ensures that the ciphertext is both confidential and integrity-protected.

## MtE (MAC-then-Encrypt)

In the MtE (MAC-then-Encrypt) composition, the plaintext is first authenticated using the MAC scheme, and then the authenticated plaintext is encrypted using the symmetric encryption scheme. The algorithms for MtE are as follows:

- **KGen**: Generate two keys, one for encryption (kE) and one for MAC (kM).
- **Tag**: Compute the MAC tag on the plaintext using the MAC key kM.
- **Enc**: Encrypt the plaintext and the MAC tag using the encryption key kE.
- **Dec**: Decrypt the ciphertext using the encryption key kE.
- **Vfy**: Verify the MAC tag on the decrypted plaintext using the MAC key kM.

The MtE composition ensures that the plaintext is authenticated before encryption, providing both confidentiality and integrity.

## E&M (Encrypt-and-MAC)

In the E&M (Encrypt-and-MAC) composition, the plaintext is encrypted using the symmetric encryption scheme, and the plaintext is also authenticated using the MAC scheme. The algorithms for E&M are as follows:

- **KGen**: Generate two keys, one for encryption (kE) and one for MAC (kM).
- **Enc**: Encrypt the plaintext using the encryption key kE.
- **Tag**: Compute the MAC tag on the plaintext using the MAC key kM.
- **Dec**: Decrypt the ciphertext using the encryption key kE.
- **Vfy**: Verify the MAC tag on the plaintext using the MAC key kM.

The E&M composition ensures that the plaintext is both encrypted and authenticated, providing confidentiality and integrity.

Each of these compositions has its own advantages and trade-offs in terms of security and performance.