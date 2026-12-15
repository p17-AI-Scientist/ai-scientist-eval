# Question F – Minimal Secure Modification of the Protocol

**Goal:** Transform the existing textbook‑RSA key‑transport protocol into one that provably satisfies IND‑CCA security while changing as little of the original design as possible.

---

## 1. What is insecure in the original protocol?
- The client encrypts a random 1024‑bit value `R` with **raw RSA** (`C = R^e mod N`).
- The server decrypts, *truncates* the result to the least‑significant 1024 bits, and hashes the truncated value (`K = SHA‑256(R')`).
- Raw RSA is *multiplicatively homomorphic*; together with the deterministic truncation it yields the chosen‑ciphertext attack described in part E.  Consequently the scheme is **not IND‑CCA**.

The only components that are fundamentally sound are the size of `N` and the use of a collision‑resistant hash.  All other aspects need to be changed.

---

## 2. Minimal invasive changes
| Change | Why it fixes the problem | How invasive it is |
|--------|--------------------------|--------------------|
| **Replace raw RSA with RSA‑OAEP** (PKCS#1 v2.2) using SHA‑256 as the hash function. | RSA‑OAEP is provably IND‑CCA under the RSA assumption. It removes the homomorphic property that the attack exploits. | One line change in the encryption/decryption routine; the public key, modulus, and exponent remain unchanged. |
| **Remove the truncation step** and treat the OAEP output (which is already 256 bits when the client supplies a 256‑bit session key) as the secret. | OAEP already produces a uniformly random string of the desired length; truncation is no longer needed and does not leak information. | Delete the `R' mod 2^{1024}` operation. |
| **Derive the final key with a KDF** (e.g. HKDF‑SHA‑256) applied to the OAEP plaintext. | Guarantees a fresh 256‑bit key even if the OAEP output length changes; a KDF is standard and adds negligible cost. | Add a single call `K = HKDF(s, 32, info="session-key")`. |
| **Enforce a single‑use policy for the ciphertext** (the server must reject any later decryption of a ciphertext not belonging to the current session). | Prevents an adversary from issuing the crafted ciphertexts `2^{et} C*` used in the attack. | Add a check that the received ciphertext matches the stored one for the session; otherwise abort. |

These four modifications are enough to obtain a protocol that meets current best‑practice security requirements while preserving the overall structure (client sends one ciphertext, server derives a symmetric key and uses it for AEAD).  No additional round‑trips, no new keys, and no change to the RSA parameters are required.

---

## 3. Secure protocol sketch (after the minimal changes)
1. **Key generation** – Server holds RSA key pair `(N, e, d)` as before.
2. **Client side**
   ```python
   from Crypto.Cipher import PKCS1_OAEP
   from Crypto.Hash import SHA256
   from Crypto.Protocol.KDF import HKDF

   # 256‑bit session key to be transported
   K_raw = os.urandom(32)
   # OAEP encrypt K_raw (the OAEP output length equals the RSA modulus size)
   cipher = PKCS1_OAEP.new(RSA.construct((N, e)), hashAlgo=SHA256)
   C = cipher.encrypt(K_raw)            # C is a byte string of length |N|/8
   send(C)
   ```
3. **Server side**
   ```python
   cipher = PKCS1_OAEP.new(RSA.construct((N, e, d)), hashAlgo=SHA256)
   K_raw = cipher.decrypt(C)            # OAEP checks padding → IND‑CCA security
   K = HKDF(K_raw, 32, salt=None, hashmod=SHA256, info=b"session-key")
   # Use K with an AEAD scheme (e.g. AES‑GCM) for the rest of the session.
   ```
4. **Session management** – Store `C` for the lifetime of the session; any later ciphertext that does not match is rejected.

---

## 4. Why the modified protocol is secure (concise proof sketch)
1. **IND‑CCA security** – RSA‑OAEP is IND‑CCA under the RSA problem (Fermat‑Pell‑variations) when the hash function is a random oracle (the standard assumption). The adversary therefore cannot distinguish encryptions of two chosen 256‑bit strings, even with decryption oracle access, because any malformed ciphertext is rejected during OAEP padding verification.
2. **Key secrecy** – `K_raw` is a uniformly random 256‑bit value chosen by the client; it is never revealed except inside the OAEP ciphertext.  The subsequent HKDF is a deterministic, collision‑resistant extractor, so `K` is also uniformly random from the attacker’s view.
3. **No information leakage** – The truncation that enabled the shift‑and‑guess attack is gone.  The server never performs any deterministic reduction of the decrypted integer; it only accepts the OAEP‑validated plaintext.
4. **Replay/Chosen‑ciphertext protection** – By binding each ciphertext to a single session and rejecting duplicates, the server eliminates the ability of an attacker to feed crafted multiples of a captured ciphertext to the decryption oracle.

Together these arguments give the standard IND‑CCA + authenticated‑encryption guarantees expected from modern key‑exchange constructions.

---

## 5. Implementation effort
| Task | Lines of code changed (approx.) |
|------|---------------------------------|
| Switch RSA primitive to OAEP | +1 import, replace `pow(R, e, N)` with `PKCS1_OAEP.encrypt` (≈ 2 lines) |
| Delete truncation | Remove 1 line (`R' = R' % 2**1024`) |
| Add HKDF call | +1 line |
| Session‑ID check | +2‑3 lines |

The total change is **under ten lines** in each of the client and server code bases – a truly minimal invasive modification.

---

## 6. Conclusion
By **(i)** swapping textbook RSA for RSA‑OAEP, **(ii)** eliminating the insecure truncation, **(iii)** applying a standard KDF, and **(iv)** enforcing a single‑use rule for the ciphertext, the protocol gains IND‑CCA security and prevents the attack from part E while requiring only a handful of lines of change.  All other parameters (modulus size, exponent, random‑value generation) can stay untouched, satisfying the developer’s request for a minimal, practical fix.
