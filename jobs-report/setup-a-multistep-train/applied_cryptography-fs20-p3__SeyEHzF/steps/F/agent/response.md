

To make the protocol secure with minimal changes to the existing structure, the developer should **replace the textbook RSA encryption and decryption algorithms with RSA-OAEP (Optimal Asymmetric Encryption Padding)**. This is the standard, secure padding scheme for RSA and only requires modifying the `Enc` and `Dec` steps while leaving the rest of the protocol (key derivation via truncation and hashing, and subsequent AE usage) completely intact.

### Modified Protocol Steps:
1. **Client-Side Encryption:** 
   Instead of computing $C = R^e \bmod N$, the client computes the RSA-OAEP ciphertext:
   $$C \leftarrow \text{RSA-OAEP}.\text{Enc}_{pk}(R)$$
   Here, OAEP automatically injects its own randomness to randomize the encryption.

2. **Server-Side Decryption:**
   Instead of computing $R' = C^d \bmod N$, the server uses the corresponding OAEP decryption:
   $$R' \leftarrow \text{RSA-OAEP}.\text{Dec}_{sk}(C)$$
   The server then proceeds exactly as before: truncating $R'$ to 1024 bits and computing $K = \text{SHA-256}(R')$.

### Why This Fixes the Security Flaws:
The attack in Problem E relied entirely on the **multiplicative homomorphism** of textbook RSA ($D(C_1 \cdot C_2) \equiv D(C_1) \cdot D(C_2) \pmod N$). This property allowed the adversary to algebraically manipulate the target ciphertext $C^*$ into a new valid ciphertext $C_t$ that would decrypt to a predictable, shifted version of $R$ (specifically $2^t R$). 

RSA-OAEP completely destroys this algebraic structure:
* **Randomization:** OAEP pads the message with a fresh, random string before encryption. Two encryptions of the same message $R$ will yield completely different ciphertexts, removing predictability.
* **Non-Malleability:** The OAEP padding scheme uses a Feistel-like structure involving hash functions ($G$ and $H$) to tightly bind the randomness to the plaintext. If an adversary modifies a valid OAEP ciphertext, the decryption process will fail with overwhelming probability (returning $\bot$ or a random-looking string), rather than producing a related plaintext. 
* Consequently, the adversary cannot craft a ciphertext $C_t$ that decrypts to a specific bit-shifted version of $R$, rendering the bit-by-bit leakage oracle infeasible.

### Minimally Invasive Justification:
This modification is minimally invasive because it requires **zero changes** to the client's message generation, the server's key derivation logic, or the application-layer authenticated encryption protocol. It only replaces the vulnerable cryptographic primitive (textbook RSA) with its secure, standardized counterpart (RSA-OAEP). The use of a 3072-bit modulus and $e = 2^{16} + 1$ are fully compatible with RSA-OAEP, ensuring the upgrade is strictly an implementation swap rather than a protocol redesign.