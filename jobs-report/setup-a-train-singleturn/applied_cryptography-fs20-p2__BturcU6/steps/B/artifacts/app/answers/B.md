```markdown
# Authenticated Encryption Composition Methods

## 1. EtM (Encrypt-then-MAC)

In the EtM construction, the message is first encrypted using the symmetric encryption scheme, and then a MAC is computed over the ciphertext. The algorithms for the EtM construction are as follows:

- **Key Generation (KGen):** Run both KGen$_E$ and KGen$_M$ to generate keys for encryption and MAC respectively. The key space is the Cartesian product of the key spaces of the two schemes.

  $$
  KGen(): (k_E, k_M) \gets (KGen_E(), KGen_M())
  $$

- **Encryption (Enc):** First, encrypt the plaintext using the encryption scheme, then compute the MAC of the resulting ciphertext.

  $$
  Enc(k, m): c \gets Enc_E(k_E, m); t \gets Tag_M(k_M, c); \text{return } (c, t)
  $$

- **Decryption (Dec):** First, verify the MAC of the ciphertext, then decrypt the ciphertext if the MAC is valid.

  $$
  Dec(k, (c, t)): \text{if } Vfy_M(k_M, c, t) = 1 \text{ then return } Dec_E(k_E, c) \text{ else return } \bot
  $$

## 2. MtE (MAC-then-Encrypt)

In the MtE construction, the message is first authenticated with a MAC, and then the message and MAC are encrypted together. The algorithms for the MtE construction are as follows:

- **Key Generation (KGen):** Same as in EtM.

  $$
  KGen(): (k_E, k_M) \gets (KGen_E(), KGen_M())
  $$

- **Encryption (Enc):** First, compute the MAC of the plaintext, then encrypt the plaintext along with the MAC.

  $$
  Enc(k, m): t \gets Tag_M(k_M, m); \text{return } Enc_E(k_E, (m, t))
  $$

- **Decryption (Dec):** First, decrypt the ciphertext to obtain the plaintext and MAC, then verify the MAC.

  $$
  Dec(k, c): (m, t) \gets Dec_E(k_E, c); \text{if } Vfy_M(k_M, m, t) = 1 \text{ then return } m \text{ else return } \bot
  $$

## 3. E&M (Encrypt-and-MAC)

In the E&M construction, the message is encrypted and a MAC is computed in parallel. The algorithms for the E&M construction are as follows:

- **Key Generation (KGen):** Same as in EtM and MtE.

  $$
  KGen(): (k_E, k_M) \gets (KGen_E(), KGen_M())
  $$

- **Encryption (Enc):** Encrypt the plaintext and compute the MAC of the plaintext in parallel.

  $$
  Enc(k, m): c \gets Enc_E(k_E, m); t \gets Tag_M(k_M, m); \text{return } (c, t)
  $$

- **Decryption (Dec):** Verify the MAC of the plaintext and decrypt the ciphertext in parallel.

  $$
  Dec(k, (c, t)): m' \gets Dec_E(k_E, c); \text{if } Vfy_M(k_M, m', t) = 1 \text{ then return } m' \text{ else return } \bot
  $$

Each of these constructions provides a way to achieve authenticated encryption by combining a symmetric encryption scheme and a MAC scheme. The choice of construction can impact the security and performance of the resulting AE scheme.
```
