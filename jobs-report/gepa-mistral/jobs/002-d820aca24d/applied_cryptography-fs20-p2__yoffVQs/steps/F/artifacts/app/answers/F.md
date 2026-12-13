# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question F (2 points)

### Key Derivation Function (KDF)

A Key Derivation Function (KDF) is a cryptographic function that derives one or more secret keys from a secret value, such as a master key or a password. KDFs are designed to be computationally intensive, making brute-force attacks more difficult. They can also incorporate additional data, such as salt, to ensure that the derived keys are unique even if the same secret value is used.

### Addressing Issues in EtM Example with KDF

In the EtM example discussed earlier, the same key is used for both the symmetric encryption scheme and the MAC scheme. This leads to security vulnerabilities, as demonstrated by the attacks on confidentiality and integrity. A KDF can be used to address these issues by deriving separate keys for the symmetric encryption scheme and the MAC scheme from a single master key. This ensures that the keys used in the two schemes are independent and cryptographically secure.

The steps to use a KDF to address the issues in the EtM example are as follows:

1. **Key Generation (KGen):**
   - Generate a master key $mk$ uniformly at random.
   - Use a KDF to derive a key $k_E$ for the symmetric encryption scheme from $mk$.
   - Use a KDF to derive a key $k_M$ for the MAC scheme from $mk$.
   - The AE key is $(mk)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, use the KDF to derive the key $k_E$ for the symmetric encryption scheme from the master key $mk$.
   - Encrypt the plaintext using the symmetric encryption scheme to get the ciphertext $c = \text{Enc}(k_E, m)$.
   - Use the KDF to derive the key $k_M$ for the MAC scheme from the master key $mk$.
   - Compute the MAC tag $t = \text{Tag}(k_M, c)$.
   - The ciphertext is $(c, t)$.

3. **Decryption (Dec):**
   - Given a ciphertext $(c, t)$, use the KDF to derive the key $k_M$ for the MAC scheme from the master key $mk$.
   - Verify the MAC tag using $t' = \text{Vfy}(k_M, c)$.
   - If the verification fails, output $\bot$.
   - Otherwise, use the KDF to derive the key $k_E$ for the symmetric encryption scheme from the master key $mk$.
   - Decrypt the ciphertext using the symmetric encryption scheme to get the plaintext $m = \text{Dec}(k_E, c)$.

By using a KDF to derive separate keys for the symmetric encryption scheme and the MAC scheme, the EtM construction can achieve generic security as an AE scheme. This is because the keys used in the two schemes are independent and cryptographically secure, making it difficult for an adversary to exploit the relationship between the keys to break the security of the construction.