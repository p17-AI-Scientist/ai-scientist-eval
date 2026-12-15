# Answer to Problem F

## Minimal, safe modifications to the protocol

The current scheme fails because it uses **textbook RSA** (no padding) and then discards the high‑order bits of the decrypted integer.  The attack in Problem E exploits the multiplicative property of RSA together with the deterministic truncation.  To obtain security we only need to eliminate these two weaknesses; the rest of the protocol (the AE encryption of the confirmation message and the use of a 256‑bit key) can stay unchanged.

### 1. Replace textbook RSA with an IND‑CCA‑secure RSA KEM

* **Use RSA‑OAEP (or RSA‑PKCS#1 v2.2) as the public‑key encryption primitive.**
  * The client first generates a fresh 256‑bit random value \(X\).
  * It encrypts \(X\) with the server’s public key using RSA‑OAEP:
    \[ C = \text{RSA‑OAEP}_{\mathsf{pk}}(X). \]
  * RSA‑OAEP adds a random mask and a hash‑based formatting step, destroying the simple multiplicative relationship that the attack relies on.
* **Derive the session key from the KEM output via a KDF**:
  \[ K = \text{KDF}(X \|\| \text{``session''}). \]
  The KDF (e.g., HKDF‑SHA‑256) expands the 256‑bit secret to the required key length and binds the purpose of the key to the protocol.
* **No truncation** is performed.  The entire secret \(X\) (or the KDF output) is used, so the server cannot be forced to output a predictable low‑order block.

### 2. Keep the remainder of the protocol unchanged
* The server decrypts \(C\) with RSA‑OAEP, obtains \(X\), runs the same KDF, and obtains the identical \(K\).
* The server then uses \(K\) in the already‑chosen Authenticated Encryption (AE) scheme to encrypt the confirmation message and for all subsequent traffic.

### 3. Why this is minimally invasive
| Aspect | Original | Modified (minimal change) |
|--------|----------|---------------------------|
| Public‑key operation | Textbook RSA, deterministic, 1024‑bit random \(R\) | RSA‑OAEP (still a single RSA exponentiation, but with padding) |
| Random secret size | 1024‑bit \(R\) (later truncated) | 256‑bit \(X\) (or keep 1024‑bit and feed whole value to KDF) |
| Derivation of \(K\) | `K = SHA‑256(R')` after truncation | `K = KDF(X)` (single function call) |
| Server behaviour | Truncate low 1024 bits, then hash | No truncation; directly use KDF output |
| Compatibility | Client already sends a ciphertext and receives an AE‑encrypted response | Only the client’s code that builds the plaintext for RSA changes; the AE part is untouched |

The only additional code required is:
* a call to a standard RSA‑OAEP implementation (available in any crypto library),
* a call to a KDF (e.g., `hashlib.pbkdf2_hmac` or `hkdf`),
* removal of the bit‑truncation step.
All other components—message formats, the AE algorithm, and the network flow—remain exactly as before.

### 4. Security justification
* **IND‑CCA security**: RSA‑OAEP is proven IND‑CCA under the RSA assumption (or the more general RSA‑OAEP theorem).  The attacker can no longer create related ciphertexts that lead to a predictable decryption output.
* **Key‑derivation security**: Using a KDF guarantees that even if an adversary learns part of the RSA‑encrypted secret (which is unlikely under RSA‑OAEP), the derived key is pseudorandom and bound to the session.
* **No algebraic attacks**: The random padding in OAEP makes the ciphertext non‑multiplicative; the relation
  \(C^{*}_{t}=2^{et}C^{*}\) no longer leads to a controllable plaintext because the OAEP encoding mixes the random seed with the message via hashes.

### 5. Optional further hardening (still minimal)
* **Use a 3072‑bit modulus** (already present) and the standard public exponent \(e=65537\) – the developer’s “avoid small e” concern is already satisfied.
* **Add explicit integrity check** on the KEM output (e.g., include a MAC of \(X\) inside the OAEP label) – this is part of OAEP’s design.

---
**In summary**, the protocol becomes secure by switching the RSA operation to RSA‑OAEP (or any IND‑CCA‑secure RSA KEM) and by deriving the session key with a standard KDF instead of truncating and hashing a decrypted integer.  This change requires only a few lines of code and leaves the rest of the system untouched, satisfying the “minimally invasive” requirement.
