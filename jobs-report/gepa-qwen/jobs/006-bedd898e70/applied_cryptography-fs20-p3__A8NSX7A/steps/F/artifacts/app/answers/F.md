# Question F: Minimally Invasive Fix for the RSA Key Transport Protocol

## 1. The Core Problem

The original protocol fails because **textbook RSA is multiplicatively malleable**: given $C = R^e \bmod N$, an adversary can construct $C' = (s^e \cdot C) \bmod N$, which decrypts to $s \cdot R \bmod N$ without knowing $R$. The hash function applied *after* decryption cannot prevent this, since it operates on already-manipulated plaintext.

## 2. Recommended Fix: Replace Textbook RSA with RSA-OAEP

The **minimally invasive** fix is to replace the textbook RSA encryption/decryption with **RSA-OAEP** (Optimal Asymmetric Encryption Padding) while keeping the rest of the protocol unchanged. This requires modifying only **two lines** of the code: the encryption and decryption steps.

### 2.1 Modified Protocol

1. **Client (encryption):**
   - Select $R \in \{0, 1\}^{1024}$ uniformly at random.
   - Compute $C = \text{RSAES-OAEP-Enc}(\mathsf{pk}, R)$, where RSAES-OAEP applies a probabilistic padding scheme before the RSA modular exponentiation.
   - Send $C$ to the server.

2. **Server (decryption):**
   - Receive $C$.
   - Compute $R' = \text{RSAES-OAEP-Dec}(\mathsf{sk}, C)$, which first unpads and verifies the OAEP structure, then applies RSA modular exponentiation.
   - Truncate $R'$ to its least significant 1024 bits (as before).
   - Compute $K = \text{SHA-256}(R'_{\text{trunc}})$ and use $K$ for authenticated encryption (as before).

### 2.2 Why RSA-OAEP Prevents the Attack

RSA-OAEP is provably IND-CCA secure (under the RSA assumption and the random-oracle model). The OAEP padding works as follows:

1. **Encoding:** The input message $R$ is padded with random bits through two hash-based "oracles" (G and H) that intertwine a random mask, producing a padded ciphertext that is a permutation of the RSA input.
2. **Decryption:** After RSA modular exponentiation, the unpadded result is verified against the OAEP structure. If the padding is invalid (which happens with overwhelming probability for any tampered ciphertext), the decryption **rejects** the ciphertext and returns $\bot$.

Crucially, because the OAEP encoding includes a random component that is **unknown** to the adversary, there is no efficient way to construct a valid malleated ciphertext. Any modification to $C$ will corrupt the OAEP structure and be detected during decryption, causing the server to reject the ciphertext.

### 2.3 Why This Is Minimally Invasive

- **No changes to the protocol structure:** The client still selects a random value, sends it encrypted, and the server derives the key identically.
- **No changes to the hash function or key derivation:** SHA-256($R'_{\text{trunc}}$) remains unchanged.
- **No changes to the AE scheme or data exchange:** The session key usage is identical.
- **No changes to parameters:** The same modulus $N$ (3072 bits), same exponent $e = 65537$, same random value size (1024 bits) all remain valid — RSA-OAEP naturally handles these without modification.
- **Single substitution:** Only the textbook RSA call `R^e mod N` is replaced with the OAEP-encrypted call, and the decryption similarly uses OAEP-decode.

## 3. Alternative Minimal Fix (If OAEP Is Not Available)

If for some reason RSA-OAEP cannot be used, an equally minimal alternative is to **authenticate the ciphertext** with a Message Authentication Code (MAC):

1. Client computes $C = R^e \bmod N$ and a MAC tag $t = \text{MAC}(\mathsf{mac\_key}, C)$, where $\mathsf{mac\_key}$ is derived from a shared secret or a prior authenticated exchange.
2. Server verifies the MAC before performing decryption. If the MAC is invalid, the server rejects.

However, this introduces the complication of establishing a MAC key, making it **more invasive** than RSA-OAEP (which requires no additional shared state).

## 4. Summary

| Aspect | Original | Fixed (RSA-OAEP) |
|---|---|---|
| Encryption | Textbook RSA: $C = R^e \bmod N$ | RSAES-OAEP: probabilistic, CCA-secure |
| Decryption | Textbook RSA: $R = C^d \bmod N$ | RSAES-OAEP: verify padding, then decrypt |
| Malleability attack | **Possible** (multiplicative) | **Impossible** (OAEP structure verified) |
| Protocol changes | — | Only 2 lines (encrypt/decrypt calls) |

RSA-OAEP is the industry-standard solution for RSA-based key transport (used in TLS, PGP, and virtually all production systems), and it renders the malleability attack completely infeasible while being minimally invasive to the protocol.
