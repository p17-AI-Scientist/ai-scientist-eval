

**Question F**

To make the protocol secure in a minimally invasive way, the developer should replace the deterministic textbook RSA encryption with **RSA with Optimal Asymmetric Encryption Padding (RSA-OAEP)**.

**Modification:**
Instead of computing the ciphertext as $C = R^e \bmod N$, the client should compute $C = \text{OAEP.Enc}(N, e, R)$, where `OAEP.Enc` is the standard RSA-OAEP encoding and encryption algorithm using the public key $(N, e)$. Upon receiving $C$, the server should recover the random value by computing $R = \text{OAEP.Dec}(N, d, C)$ using the private key $d$, rather than performing raw textbook modular exponentiation. The subsequent steps of the protocol—including deriving $K = \text{SHA-256}(R)$ and using $K$ in the authenticated encryption scheme—remain completely unchanged.

**Reasoning:**
The insecurity of the original scheme stems from the algebraic structure of textbook RSA, specifically its determinism and multiplicative homomorphism: $D(C_1 \cdot C_2 \bmod N) = D(C_1) \cdot D(C_2) \bmod N$. This property allows an adversary to craft related ciphertexts (such as the multiplicative blinding attack hinted at in Question E, where $C_{new} = 2^{et}C^* \bmod N$) to correlate the server's outputs with known values, eventually leaking information about $R$ and the session key $K$. 

RSA-OAEP is the cryptographic standard designed to fix this vulnerability. It introduces a randomized, non-linear padding scheme using a Mask Generation Function (MGF) based on a cryptographic hash. In the random oracle model, RSA-OAEP is provably IND-CCA secure. The padding process destroys the multiplicative relationship between plaintexts, rendering the blinding attack ineffective because multiplying the ciphertexts no longer corresponds to a simple algebraic operation on the underlying padded messages. This modification is minimally invasive because it only replaces the low-level encryption/decryption steps while preserving the high-level protocol architecture, the random-value strategy, and the key derivation mechanism.