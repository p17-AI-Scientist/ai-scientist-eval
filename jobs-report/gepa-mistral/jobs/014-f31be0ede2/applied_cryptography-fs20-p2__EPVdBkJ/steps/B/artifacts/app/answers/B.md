## Description of Composition Options

### Encrypt-then-Mac (EtM)

**Description:**
In the EtM composition, the plaintext is first encrypted using the symmetric encryption scheme, and then the ciphertext is authenticated using the MAC scheme.

**Algorithms:**
1. **Key Generation:**
   - Generate an encryption key $k_E$ using $KGen_E$.
   - Generate a MAC key $k_M$ using $KGen_M$.

2. **Encryption:**
   - Encrypt the plaintext $m$ using the encryption key $k_E$ to get the ciphertext $c$: $c = Enc(k_E, m)$.
   - Compute the MAC tag $t$ on the ciphertext $c$ using the MAC key $k_M$: $t = Tag(k_M, c)$.
   - The final output is the ciphertext $c$ concatenated with the MAC tag $t$: $(c, t)$.

3. **Decryption:**
   - Parse the input as $(c, t)$.
   - Verify the MAC tag $t$ on the ciphertext $c$ using the MAC key $k_M$: $Vfy(k_M, c, t)$.
   - If the verification fails, output an error.
   - If the verification succeeds, decrypt the ciphertext $c$ using the encryption key $k_E$ to get the plaintext $m$: $m = Dec(k_E, c)$.

**Advantages:**
- Provides both confidentiality and integrity.
- Secure against chosen ciphertext attacks (CCA) if the underlying encryption scheme is secure and the MAC scheme is secure.

### Mac-then-Encrypt (MtE)

**Description:**
In the MtE composition, the plaintext is first authenticated using the MAC scheme, and then the plaintext and MAC tag are encrypted using the symmetric encryption scheme.

**Algorithms:**
1. **Key Generation:**
   - Generate an encryption key $k_E$ using $KGen_E$.
   - Generate a MAC key $k_M$ using $KGen_M$.

2. **Encryption:**
   - Compute the MAC tag $t$ on the plaintext $m$ using the MAC key $k_M$: $t = Tag(k_M, m)$.
   - Encrypt the plaintext $m$ concatenated with the MAC tag $t$ using the encryption key $k_E$: $c = Enc(k_E, (m, t))$.
   - The final output is the ciphertext $c$.

3. **Decryption:**
   - Decrypt the ciphertext $c$ using the encryption key $k_E$ to get the plaintext $m$ and MAC tag $t$: $(m, t) = Dec(k_E, c)$.
   - Verify the MAC tag $t$ on the plaintext $m$ using the MAC key $k_M$: $Vfy(k_M, m, t)$.
   - If the verification fails, output an error.
   - If the verification succeeds, output the plaintext $m$.

**Advantages:**
- Provides both confidentiality and integrity.
- Can be more efficient than EtM in some cases, as it only encrypts the plaintext once.

### Encrypt-and-Mac (E&M)

**Description:**
In the E&M composition, the plaintext is encrypted using the symmetric encryption scheme, and the plaintext is authenticated using the MAC scheme. Both the ciphertext and the MAC tag are sent.

**Algorithms:**
1. **Key Generation:**
   - Generate an encryption key $k_E$ using $KGen_E$.
   - Generate a MAC key $k_M$ using $KGen_M$.

2. **Encryption:**
   - Encrypt the plaintext $m$ using the encryption key $k_E$ to get the ciphertext $c$: $c = Enc(k_E, m)$.
   - Compute the MAC tag $t$ on the plaintext $m$ using the MAC key $k_M$: $t = Tag(k_M, m)$.
   - The final output is the ciphertext $c$ concatenated with the MAC tag $t$: $(c, t)$.

3. **Decryption:**
   - Parse the input as $(c, t)$.
   - Decrypt the ciphertext $c$ using the encryption key $k_E$ to get the plaintext $m$: $m = Dec(k_E, c)$.
   - Verify the MAC tag $t$ on the plaintext $m$ using the MAC key $k_M$: $Vfy(k_M, m, t)$.
   - If the verification fails, output an error.
   - If the verification succeeds, output the plaintext $m$.

**Advantages:**
- Provides both confidentiality and integrity.
- Allows for parallel computation of encryption and MAC tag.