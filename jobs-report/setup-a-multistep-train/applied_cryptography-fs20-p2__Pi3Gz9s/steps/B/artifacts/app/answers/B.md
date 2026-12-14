```markdown
# Problem 2, Question B: Composition of Symmetric Encryption and MAC Schemes

## Encrypt-then-MAC (EtM)

**Description:**
In the EtM construction, the plaintext is first encrypted using the symmetric encryption scheme, and then the resulting ciphertext is authenticated using the MAC scheme.

**Algorithms:**
- **Key Generation (KGen):** Generate two keys, one for encryption and one for authentication:
  \[
  (k_E, k_M) \gets (KGen_E(), KGen_M())
  \]
- **Encryption (Enc):** Encrypt the plaintext \(m\) and then compute the MAC of the ciphertext \(c\):
  \[
  c \gets \text{Enc}_{k_E}(m)
  \]
  \[
  t \gets \text{Tag}_{k_M}(c)
  \]
  The output is the ciphertext \(c\) concatenated with the tag \(t\): \((c, t)\).
- **Decryption (Dec):** Verify the MAC of the ciphertext \(c\) and then decrypt if the verification is successful:
  \[
  \text{If } \text{Vfy}_{k_M}(c, t) = 1 \text{ then } m \gets \text{Dec}_{k_E}(c) \text{ else } \bot
  \]

## MAC-then-Encrypt (MtE)

**Description:**
In the MtE construction, the plaintext is first authenticated using the MAC scheme, and then the resulting plaintext-tag pair is encrypted using the symmetric encryption scheme.

**Algorithms:**
- **Key Generation (KGen):** Generate two keys, one for encryption and one for authentication:
  \[
  (k_E, k_M) \gets (KGen_E(), KGen_M())
  \]
- **Encryption (Enc):** Compute the MAC of the plaintext \(m\) and then encrypt the plaintext-tag pair:
  \[
  t \gets \text{Tag}_{k_M}(m)
  \]
  \[
  c \gets \text{Enc}_{k_E}((m, t))
  \]
  The output is the ciphertext \(c\).
- **Decryption (Dec):** Decrypt the ciphertext \(c\) to obtain the plaintext-tag pair and then verify the MAC:
  \[
  (m, t) \gets \text{Dec}_{k_E}(c)
  \]
  \[
  \text{If } \text{Vfy}_{k_M}(m, t) = 1 \text{ then output } m \text{ else } \bot
  \]

## Encrypt-and-MAC (E&M)

**Description:**
In the E&M construction, the plaintext is encrypted using the symmetric encryption scheme, and the plaintext is also authenticated using the MAC scheme. Both the ciphertext and the tag are output.

**Algorithms:**
- **Key Generation (KGen):** Generate two keys, one for encryption and one for authentication:
  \[
  (k_E, k_M) \gets (KGen_E(), KGen_M())
  \]
- **Encryption (Enc):** Encrypt the plaintext \(m\) and compute the MAC of the plaintext:
  \[
  c \gets \text{Enc}_{k_E}(m)
  \]
  \[
  t \gets \text{Tag}_{k_M}(m)
  \]
  The output is the ciphertext \(c\) concatenated with the tag \(t\): \((c, t)\).
- **Decryption (Dec):** Decrypt the ciphertext \(c\) to obtain the plaintext \(m\) and then verify the MAC of the plaintext:
  \[
  m \gets \text{Dec}_{k_E}(c)
  \]
  \[
  \text{If } \text{Vfy}_{k_M}(m, t) = 1 \text{ then output } m \text{ else } \bot
  \]
```
