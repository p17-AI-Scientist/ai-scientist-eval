# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question B: Composition of Symmetric Encryption and MAC Schemes

There are three main options for composing a symmetric encryption scheme and a MAC scheme to achieve authenticated encryption (AE): Encrypt-then-MAC (EtM), MAC-then-Encrypt (MtE), and Encrypt-and-MAC (E&M). Below, we describe each of these options in detail.

### 1. Encrypt-then-MAC (EtM)

In the EtM construction, the plaintext is first encrypted using the symmetric encryption scheme, and then the ciphertext is authenticated using the MAC scheme. The algorithms for this construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, compute the ciphertext $c = Enc_{k_E}(m)$.
   - Compute the MAC tag $t = Tag_{k_M}(c)$.
   - The authenticated ciphertext is $(c, t)$.

3. **Decryption (Dec):**
   - Given an authenticated ciphertext $(c, t)$, verify the MAC tag using $Vfy_{k_M}(c, t)$. If the verification fails, output $\bot$.
   - If the verification succeeds, decrypt the ciphertext using $Dec_{k_E}(c)$ to obtain the plaintext $m$.

The EtM construction ensures that the ciphertext is authenticated, providing both confidentiality and integrity. It is generally considered secure against various attacks, including those that exploit the interaction between encryption and authentication.

### 2. MAC-then-Encrypt (MtE)

In the MtE construction, the plaintext is first authenticated using the MAC scheme, and then the resulting tag and plaintext are encrypted together. The algorithms for this construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, compute the MAC tag $t = Tag_{k_M}(m)$.
   - Encrypt the concatenation of the plaintext and the tag, $c = Enc_{k_E}(m \| t)$.
   - The authenticated ciphertext is $c$.

3. **Decryption (Dec):**
   - Given a ciphertext $c$, decrypt it using $Dec_{k_E}(c)$ to obtain $(m, t)$.
   - Verify the MAC tag using $Vfy_{k_M}(m, t)$. If the verification fails, output $\bot$.
   - If the verification succeeds, output the plaintext $m$.

The MtE construction ensures that the plaintext is authenticated before encryption. However, it may be vulnerable to certain attacks if the encryption scheme does not provide sufficient integrity protection.

### 3. Encrypt-and-MAC (E&M)

In the E&M construction, the plaintext is encrypted and authenticated in parallel. The algorithms for this construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, compute the ciphertext $c = Enc_{k_E}(m)$.
   - Compute the MAC tag $t = Tag_{k_M}(m)$.
   - The authenticated ciphertext is $(c, t)$.

3. **Decryption (Dec):**
   - Given an authenticated ciphertext $(c, t)$, verify the MAC tag using $Vfy_{k_M}(m, t)$. If the verification fails, output $\bot$.
   - If the verification succeeds, decrypt the ciphertext using $Dec_{k_E}(c)$ to obtain the plaintext $m$.

The E&M construction provides both confidentiality and integrity. However, it may be vulnerable to certain attacks if the encryption and authentication schemes are not carefully chosen or if the implementation is not secure.

### Summary

- **EtM (Encrypt-then-MAC):** Encrypts the plaintext first, then authenticates the ciphertext. Generally secure against various attacks.
- **MtE (MAC-then-Encrypt):** Authenticates the plaintext first, then encrypts the plaintext and tag. May be vulnerable to certain attacks if the encryption scheme does not provide sufficient integrity protection.
- **E&M (Encrypt-and-MAC):** Encrypts and authenticates the plaintext in parallel. Provides both confidentiality and integrity but may be vulnerable to certain attacks if not implemented securely.

Each of these constructions has its own advantages and potential vulnerabilities, and the choice between them depends on the specific security requirements and the properties of the underlying encryption and MAC schemes.