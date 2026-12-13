# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question B (6 points)

### EtM (Encrypt-then-MAC)

In the EtM construction, the plaintext is first encrypted using the symmetric encryption scheme, and then a MAC is computed over the ciphertext. The algorithms for the EtM construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the symmetric encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, encrypt it using the symmetric encryption scheme to get the ciphertext $c = \text{Enc}(k_E, m)$.
   - Compute the MAC tag $t = \text{Tag}(k_M, c)$.
   - The ciphertext is $(c, t)$.

3. **Decryption (Dec):**
   - Given a ciphertext $(c, t)$, verify the MAC tag using $t' = \text{Vfy}(k_M, c)$.
   - If the verification fails, output $\bot$.
   - Otherwise, decrypt the ciphertext using the symmetric encryption scheme to get the plaintext $m = \text{Dec}(k_E, c)$.

### MtE (MAC-then-Encrypt)

In the MtE construction, the plaintext is first authenticated using the MAC scheme, and then the plaintext and the MAC tag are encrypted using the symmetric encryption scheme. The algorithms for the MtE construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the symmetric encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, compute the MAC tag $t = \text{Tag}(k_M, m)$.
   - Encrypt the plaintext and the MAC tag using the symmetric encryption scheme to get the ciphertext $c = \text{Enc}(k_E, (m, t))$.

3. **Decryption (Dec):**
   - Given a ciphertext $c$, decrypt it using the symmetric encryption scheme to get the plaintext and the MAC tag $(m, t) = \text{Dec}(k_E, c)$.
   - Verify the MAC tag using $t' = \text{Vfy}(k_M, m)$.
   - If the verification fails, output $\bot$.
   - Otherwise, output the plaintext $m$.

### E&M (Encrypt-and-MAC)

In the E&M construction, the plaintext is encrypted using the symmetric encryption scheme, and a MAC is computed over the plaintext. The algorithms for the E&M construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the symmetric encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, encrypt it using the symmetric encryption scheme to get the ciphertext $c = \text{Enc}(k_E, m)$.
   - Compute the MAC tag $t = \text{Tag}(k_M, m)$.
   - The ciphertext is $(c, t)$.

3. **Decryption (Dec):**
   - Given a ciphertext $(c, t)$, decrypt the ciphertext using the symmetric encryption scheme to get the plaintext $m = \text{Dec}(k_E, c)$.
   - Verify the MAC tag using $t' = \text{Vfy}(k_M, m)$.
   - If the verification fails, output $\bot$.
   - Otherwise, output the plaintext $m$.