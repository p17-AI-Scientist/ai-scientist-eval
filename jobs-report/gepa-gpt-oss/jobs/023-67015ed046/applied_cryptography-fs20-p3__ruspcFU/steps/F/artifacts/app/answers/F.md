# Problem F – Minimal modifications for a secure RSA‑based key‑exchange

The original protocol is insecure because it uses textbook RSA (deterministic and malleable), truncates the decrypted value, and then hashes the truncated part to obtain the session key.  The following changes are **minimal** – they keep the overall structure (RSA transports a secret that is later used in an AE scheme) while removing the specific weaknesses.

---
## 1. Replace textbook RSA with RSA‑OAEP (or any IND‑CCA‑secure RSA variant)

* **Why**: RSA‑OAEP adds a randomized padding step that makes the encryption probabilistic, breaks the multiplicative homomorphism, and provably achieves IND‑CCA security assuming the RSA problem is hard.
* **Client side**:
  1. Generate a fresh 256‑bit session key \(K\) uniformly at random.
  2. Encode \(K\) as a byte string and apply OAEP padding with a hash function (e.g. SHA‑256) to obtain a padded block of exactly the size of the modulus (3072 bits).
  3. Compute the ciphertext \(C = \text{OAEPEnc}_{(N,e)}(K)\) and send \(C\) to the server.
* **Server side**:
  1. Decrypt using the private exponent and the OAEP decoding routine: \(K = \text{OAEPDec}_{d}(C)\).
  2. Use the recovered \(K\) directly as the key for the subsequent authenticated‑encryption (AE) operation.

Because OAEP incorporates randomness, the same key \(K\) encrypted twice yields unrelated ciphertexts, and an adversary cannot construct useful relationships such as \(2^{et}C\) that survive decryption.

---
## 2. Eliminate the truncation‑and‑hash step

The original design truncated the decrypted integer to its least‑significant 1024 bits and then hashed that value to obtain \(K\).  This discarding of the high‑order bits is the root cause of the attack: it gave the attacker a small searchable space and a linear relation that could be forced.

* **Change**: After OAEP decryption the server already has the exact 256‑bit key \(K\).  No further hashing or truncation is needed.
* If the developer prefers to keep a hash‑based derivation for key‑separation, it should be applied **to the full 256‑bit \(K\)**, e.g. \(K' = \text{SHA‑256}(K)\), and then use \(K'\) for the AE scheme.  This does **not** introduce the earlier vulnerability because the input to the hash is the complete random key, not a truncated RSA output.

---
## 3. Optional – add a sanity check on the ciphertext size

To guard against malformed inputs (which could be used in other CCA attacks), the server may verify that the received ciphertext lies in the range \([0, N)\) and that OAEP decoding succeeds (i.e., the padding checks out).  If the check fails, the server should abort the session.

---
## 4. Summary of the minimally invasive fix

| Step | Original insecure operation | Secure replacement (minimal change) |
|------|----------------------------|-------------------------------------|
| Key generation | Random 1024‑bit \(R\) → RSA encrypt → truncate → hash | Directly generate 256‑bit \(K\) (or generate \(K\) then OAEP‑pad) |
| RSA encryption | Textbook RSA on \(R\) (deterministic) | RSA‑OAEP (probabilistic, IND‑CCA) |
| Decryption | Plain modular exponentiation, then truncate | OAEP decoding, which validates padding and returns the full \(K\) |
| Deriving the session key | `K = SHA‑256(R')` after truncation | Use the recovered \(K\) unchanged, or optionally `K = SHA‑256(K)` for key‑separation |

These modifications keep the high‑level workflow (client → RSA ciphertext → server → AE with the derived key) unchanged, require only a **standard OAEP library** or a few lines of padding code, and eliminate the homomorphic attack vector entirely.  The resulting protocol is IND‑CCA secure under the RSA assumption and the random‑oracle model, and the derived session key is indistinguishable from random to any polynomial‑time adversary.
