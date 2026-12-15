# Answer to Question C

## Generic Security

Generic security in the context of authenticated encryption refers to the security of a construction that holds for any underlying symmetric encryption scheme and MAC scheme, assuming they are secure on their own. In other words, a generically secure construction does not rely on specific properties or structures of the individual components but rather ensures security based on the composition of the components.

## E&M Construction and Generic Security

The E&M (Encrypt-and-MAC) construction involves encrypting the plaintext using a symmetric encryption scheme and then generating a MAC tag for the plaintext. The final ciphertext consists of the ciphertext and the MAC tag.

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

## Why E&M is Not Generically Secure

The E&M construction is not generically secure because it relies on the assumption that the encryption scheme and the MAC scheme are secure and that the plaintext is authenticated independently of the ciphertext. However, this assumption does not hold in general. Specifically, the E&M construction is vulnerable to certain types of attacks, such as the "plaintext-checking attack," where an adversary can verify if a plaintext was encrypted without knowing the encryption key.

In this attack, the adversary can generate a ciphertext for a guessed plaintext and then verify if the plaintext is correct by checking if the MAC tag is valid for the guessed plaintext. This violates the integrity of the ciphertext and demonstrates that the E&M construction does not achieve generic security.