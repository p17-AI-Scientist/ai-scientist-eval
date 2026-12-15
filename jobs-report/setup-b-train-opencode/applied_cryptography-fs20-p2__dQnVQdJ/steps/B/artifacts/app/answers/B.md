# Answer to Question B

## Encrypt-then-MAC (EtM)

In the EtM construction, the plaintext is first encrypted using the symmetric encryption scheme, and then the ciphertext is authenticated using the MAC scheme.

**Algorithms:**

1. **Key Generation:**
   $$\n   \text{KGen}(1^\lambda) \rightarrow (K_E, K_M)\n   $$
   - Generate a key $K_E$ for the encryption scheme using $\text{KGen}_E$.
   - Generate a key $K_M$ for the MAC scheme using $\text{KGen}_M$.

2. **Encryption:**
   $$\n   \text{Enc}(K_E, m) \rightarrow c\n   $$
   - Encrypt the plaintext $m$ using the encryption scheme to get the ciphertext $c$.

3. **Authentication:**
   $$\n   \text{Tag}(K_M, c) \rightarrow \tau\n   $$
   - Generate a tag $\tau$ for the ciphertext $c$ using the MAC scheme.

4. **Final Ciphertext:**
   $$\n   \text{Final Ciphertext} = (c, \tau)\n   $$

5. **Decryption and Verification:**
   $$\n   \text{Dec}(K_E, c) \rightarrow m \\\quad \text{and} \\\quad \text{Vfy}(K_M, c, \tau) \rightarrow \text{valid}\n   $$
   - Decrypt the ciphertext $c$ using the encryption scheme to get the plaintext $m$.
   - Verify the tag $\tau$ for the ciphertext $c$ using the MAC scheme.

## MAC-then-Encrypt (MtE)

In the MtE construction, the plaintext is first authenticated using the MAC scheme, and then the plaintext and the tag are encrypted using the symmetric encryption scheme.

**Algorithms:**

1. **Key Generation:**
   $$\n   \text{KGen}(1^\lambda) \rightarrow (K_E, K_M)\n   $$
   - Generate a key $K_E$ for the encryption scheme using $\text{KGen}_E$.
   - Generate a key $K_M$ for the MAC scheme using $\text{KGen}_M$.

2. **Authentication:**
   $$\n   \text{Tag}(K_M, m) \rightarrow \tau\n   $$
   - Generate a tag $\tau$ for the plaintext $m$ using the MAC scheme.

3. **Encryption:**
   $$\n   \text{Enc}(K_E, (m, \tau)) \rightarrow c\n   $$
   - Encrypt the plaintext $m$ and the tag $\tau$ using the encryption scheme to get the ciphertext $c$.

4. **Final Ciphertext:**
   $$\n   \text{Final Ciphertext} = c\n   $$

5. **Decryption and Verification:**
   $$\n   \text{Dec}(K_E, c) \rightarrow (m, \tau) \\\quad \text{and} \\\quad \text{Vfy}(K_M, m, \tau) \rightarrow \text{valid}\n   $$
   - Decrypt the ciphertext $c$ using the encryption scheme to get the plaintext $m$ and the tag $\tau$.
   - Verify the tag $\tau$ for the plaintext $m$ using the MAC scheme.

## Encrypt-and-MAC (E&M)

In the E&M construction, the plaintext is encrypted using the symmetric encryption scheme, and the plaintext is authenticated using the MAC scheme. Both the ciphertext and the tag are included in the final ciphertext.

**Algorithms:**

1. **Key Generation:**
   $$\n   \text{KGen}(1^\lambda) \rightarrow (K_E, K_M)\n   $$
   - Generate a key $K_E$ for the encryption scheme using $\text{KGen}_E$.
   - Generate a key $K_M$ for the MAC scheme using $\text{KGen}_M$.

2. **Encryption:**
   $$\n   \text{Enc}(K_E, m) \rightarrow c\n   $$
   - Encrypt the plaintext $m$ using the encryption scheme to get the ciphertext $c$.

3. **Authentication:**
   $$\n   \text{Tag}(K_M, m) \rightarrow \tau\n   $$
   - Generate a tag $\tau$ for the plaintext $m$ using the MAC scheme.

4. **Final Ciphertext:**
   $$\n   \text{Final Ciphertext} = (c, \tau)\n   $$

5. **Decryption and Verification:**
   $$\n   \text{Dec}(K_E, c) \rightarrow m \\\quad \text{and} \\\quad \text{Vfy}(K_M, m, \tau) \rightarrow \text{valid}\n   $$
   - Decrypt the ciphertext $c$ using the encryption scheme to get the plaintext $m$.
   - Verify the tag $\tau$ for the plaintext $m$ using the MAC scheme.