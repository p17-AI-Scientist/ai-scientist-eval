# Problem 3, Question F — Minimally Insecure Fix

## The Fix: Replace Textbook RSA with RSAES-OAEP

The most straightforward minimally invasive change is to **replace the textbook RSA encryption and decryption steps with a properly padded randomized encryption scheme such as RSAES-OAEP** (Optimal Asymmetric Encryption Padding, defined in RSA PKCS #1 v2.2, RFC 8017).

### What changes

| Step | Before (insecure) | After (secure) |
|---|---|---|
| Client encrypts \(R\) | \(C = R^e \bmod N\) (textbook RSA) | \(C = \text{RSAES-OAEP.Enc}_{pk}(R)\) |
| Server decrypts \(C\) | \(R' = C^d \bmod N\) (textbook RSA) | \(R' = \text{RSAES-OAEP.Dec}_{sk}(C)\) |
| Everything else | Unchanged | Unchanged |

- The random value \(R\), its length (1024 bits), and the key derivation \(K = \text{SHA-256}(R')\) remain identical.
- The AE channel, the session key usage, and the protocol flow are all unaffected.
- Only the RSA encryption and decryption algorithms are swapped.

### Why this works

RSAES-OAEP provides **IND-CCA security** (proven in the random-oracle model under the RSA assumption). This means:

1. **No malleability:** Any modification of a valid ciphertext by an adversary yields a uniformly random (and therefore incorrect) plaintext. The attacker cannot compute \(C_1 = 2^e \cdot C^* \bmod N\) and get a related plaintext, because OAEP destroys all algebraic structure.

2. **Decryption failures reveal nothing:** If the server rejects an invalid ciphertext, it outputs a random failure symbol rather than any error information that could serve as a decryption oracle. This prevents the padding-oracle attacks that motivated the chosen-ciphertext model.

3. **The attack from Question E is impossible:** The attacker's forged ciphertext \(C_1 = 2^e \cdot C^* \bmod N\) decrypts under OAEP to a random-looking value unrelated to \(R\), providing no information about the session key.

### Alternative: Digital signatures (for authentication)

A second minimal addition — if the protocol also requires authentication of the client to the server — would be to **sign the message** or use a message authentication code (MAC). For example, the server could append an OAEP-based signature to the key transport message, ensuring the client's identity. However, this addresses a different threat model (authentication vs. confidentiality) and is not necessary if the question focuses solely on the confidentiality issue exposed in Question E.

### Summary

The minimally invasive fix is a **drop-in replacement** of textbook RSA with RSAES-OAEP in the encryption and decryption steps. This is a standard, well-analyzed, widely-deployed primitive that requires no changes to the random value generation, key derivation, or AE channel — only the RSA transform itself is modified.
