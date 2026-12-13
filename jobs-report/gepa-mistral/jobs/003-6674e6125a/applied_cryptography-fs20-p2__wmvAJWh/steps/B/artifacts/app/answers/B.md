### Description of Authenticated Encryption (AE) Composition Options

When building an Authenticated Encryption (AE) scheme by composing a symmetric encryption scheme and a Message Authentication Code (MAC) scheme, there are three primary options: Encrypt-then-MAC (EtM), MAC-then-Encrypt (MtE), and Encrypt-and-MAC (E&M). Each option has its own characteristics and security implications.

#### 1. Encrypt-then-MAC (EtM)

**Description:**
In the EtM approach, the plaintext is first encrypted using the symmetric encryption scheme, and then the ciphertext is authenticated using the MAC scheme.

**Algorithms:**
- **Key Generation:** Generate two keys, one for encryption (KGen$_E$) and one for MAC (KGen$_M$).
- **Encryption:** Encrypt the plaintext using the encryption key: $c = \\text{Enc}(k_e, m)$.
- **Authentication:** Compute the MAC tag on the ciphertext using the MAC key: $t = \\text{Tag}(k_m, c)$.
- **Decryption and Verification:** Verify the MAC tag on the ciphertext using the MAC key: $\\text{Vfy}(k_m, c, t)$. If the verification succeeds, decrypt the ciphertext using the encryption key: $m = \\text{Dec}(k_e, c)$.

**Security Implications:**
- **IND-CPA Security:** EtM provides IND-CPA security because the plaintext is encrypted before the MAC is applied, ensuring that the ciphertext is indistinguishable from a random string.
- **INT-CTXT Security:** EtM provides INT-CTXT security because the MAC is applied to the ciphertext, ensuring that any modification to the ciphertext will be detected during verification.

#### 2. MAC-then-Encrypt (MtE)

**Description:**
In the MtE approach, the plaintext is first authenticated using the MAC scheme, and then the authenticated plaintext is encrypted using the symmetric encryption scheme.

**Algorithms:**
- **Key Generation:** Generate two keys, one for encryption (KGen$_E$) and one for MAC (KGen$_M$).
- **Authentication:** Compute the MAC tag on the plaintext using the MAC key: $t = \\text{Tag}(k_m, m)$.
- **Encryption:** Encrypt the plaintext and the MAC tag using the encryption key: $c = \\text{Enc}(k_e, m || t)$.
- **Decryption and Verification:** Decrypt the ciphertext using the encryption key: $m || t = \\text{Dec}(k_e, c)$. Verify the MAC tag on the plaintext using the MAC key: $\\text{Vfy}(k_m, m, t)$.

**Security Implications:**
- **IND-CPA Security:** MtE provides IND-CPA security because the plaintext is encrypted, ensuring that the ciphertext is indistinguishable from a random string.
- **INT-CTXT Security:** MtE may not provide INT-CTXT security because the MAC is applied to the plaintext before encryption. An adversary could potentially modify the ciphertext in a way that results in a valid decryption to a different plaintext.

#### 3. Encrypt-and-MAC (E&M)

**Description:**
In the E&M approach, the plaintext is encrypted using the symmetric encryption scheme, and the plaintext is also authenticated using the MAC scheme. Both the ciphertext and the MAC tag are sent to the recipient.

**Algorithms:**
- **Key Generation:** Generate two keys, one for encryption (KGen$_E$) and one for MAC (KGen$_M$).
- **Encryption:** Encrypt the plaintext using the encryption key: $c = \\text{Enc}(k_e, m)$.
- **Authentication:** Compute the MAC tag on the plaintext using the MAC key: $t = \\text{Tag}(k_m, m)$.
- **Decryption and Verification:** Decrypt the ciphertext using the encryption key: $m = \\text{Dec}(k_e, c)$. Verify the MAC tag on the plaintext using the MAC key: $\\text{Vfy}(k_m, m, t)$.

**Security Implications:**
- **IND-CPA Security:** E&M provides IND-CPA security because the plaintext is encrypted, ensuring that the ciphertext is indistinguishable from a random string.
- **INT-CTXT Security:** E&M provides INT-CTXT security because the MAC is applied to the plaintext, ensuring that any modification to the plaintext will be detected during verification.