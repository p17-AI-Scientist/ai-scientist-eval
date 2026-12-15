# Answer to Question F

## Goal
We must keep the overall structure (RSA‑based key transport, then an AE scheme for data) but remove the algebraic weakness that allowed the chosen‑ciphertext attack in part E.  The change should be *minimal* – we do not redesign the whole protocol, we only replace the insecure textbook RSA step with a standard, provably CCA‑secure construction and adjust the way the symmetric key is derived.

---

## 1. Replace textbook RSA with RSA‑OAEP (or RSA‑PKCS#1 v2.2)

* **Algorithmic change**
  1. **Client** generates a fresh 256‑bit session key `K` (or a 256‑bit random seed).  
  2. The client applies a *randomised* encoding `OAEP_{e,N}` to the key:
     
     ```
     M  =  K || 0^{(|N|-|K|-2hLen-2)}   // pad with zeroes to length |N|-1
     X  =  M ⊕ G(r)                     // G : {0,1}^{hLen} → {0,1}^{|M|}
     Y  =  r ⊕ H(X)                     // H : {0,1}^{|M|} → {0,1}^{hLen}
     Enc = (X‖Y)^{e} mod N
     ```
     where `r` is a fresh random string of length `hLen` (the output length of the hash used in OAEP) and `G`,`H` are hash‑derived mask‑generation functions.
  3. The client sends the OAEP ciphertext `Enc` to the server.
  4. **Server** decrypts using the private exponent `d` to obtain the encoded block, then runs the OAEP *decoding* algorithm to recover the original 256‑bit key `K`.

*Why this fixes the attack*  
  - OAEP introduces **randomness** that is *mixed* with the plaintext before the modular exponentiation.  The ciphertext no longer behaves multiplicatively: multiplying a ciphertext by `2^{et}` does **not** correspond to a predictable transformation of the decrypted key.
  - OAEP is proven IND‑CCA secure under the RSA assumption (the *RSA‑OAEP* theorem).  Hence any polynomial‑time adversary, even with a decryption oracle, cannot gain any advantage in distinguishing encryptions of two keys.
  - The public exponent `e = 2^{16}+1` is still acceptable; the security proof does not rely on the size of `e`.

---

## 2. Remove the unsafe *truncation* and use a proper KDF

The original scheme truncated the decrypted integer to its lowest 1024 bits before hashing.  This operation discards high‑order bits and creates a deterministic relation between `R` and the derived key, which the attack exploited.

**Fix:** after OAEP decryption the server obtains the **exact 256‑bit value `K`** (or a uniformly random 256‑bit seed).  No truncation is performed.  If a longer value is ever needed (e.g., to feed a downstream AE primitive that requires a 256‑bit key), apply a **key‑derivation function (KDF)** such as HKDF‑SHA‑256:

```
K' = HKDF-Extract( salt = 0^{256}, IKM = K )
K  = HKDF-Expand( K', info = "session", L = 256 )
```
Both extraction and expansion are public‑domain and provably pseudorandom assuming the underlying hash is a PRF.

*Why this helps*  
  - The key is now the direct output of a **collision‑resistant hash/KDF** applied to a value that is already uniformly random and secret; the adversary cannot influence it through chosen‑ciphertext manipulations.
  - The KDF prevents any structural leakage that could arise from raw RSA output (for instance, low‑order bits of the decrypted integer).  The derived key is computationally indistinguishable from random.

---

## 3. Keep the rest of the protocol unchanged (minimal invasiveness)

| Component | Original | Modified (minimal change) |
|-----------|----------|---------------------------|
| Key transport | `C = R^{e} mod N`, truncate → `SHA‑256(R)` | `C = RSA‑OAEP\_{e,N}(K)` (single RSA exponentiation) |
| Server processing | Decrypt → `R'`, truncate, hash | Decrypt → OAEP‑decode → obtain `K` directly (optional HKDF) |
| AE encryption of confirmation | Deterministic AE of a *fixed* message using `K` | Same AE, now with a CCA‑secure `K` |
| Subsequent data protection | AE with `K` | Unchanged |

Only the *encoding* of the plaintext before RSA exponentiation and the *post‑decryption* handling are altered.  No change to the RSA key pair, the exponent, or the AE primitive is required.

---

## 4. Security argument (rigorous)

1. **IND‑CCA of the key‑transport phase** – By construction the client encrypts the session key with RSA‑OAEP.  The RSA‑OAEP theorem (Bellare‑Rogaway 1997) states that if the RSA problem is hard, then RSA‑OAEP is IND‑CCA secure.  Hence an adversary that can make adaptive decryption queries cannot distinguish the encryption of two independent 256‑bit keys.
2. **Key secrecy** – The output of OAEP decoding is exactly the 256‑bit key `K`.  Because OAEP provides semantic security, `K` is computationally indistinguishable from a uniformly random string to any PPT adversary.  Applying a cryptographic KDF (HKDF) on `K` preserves this indistinguishability.
3. **AE layer** – The subsequent authenticated‑encryption scheme is assumed to be IND‑CCA secure itself; using a truly random key (as guaranteed above) preserves the overall IND‑CCA security of the whole protocol.
4. **No algebraic manipulation** – The multiplicative homomorphism of raw RSA is hidden by the OAEP padding; an adversary cannot craft a ciphertext that results in a predictable modification of the decrypted key.  Therefore the attack described in part E no longer applies.

Consequently, the modified protocol satisfies the standard security model for hybrid encryption: *IND‑CCA* for the public‑key component and *IND‑CCA* for the symmetric component, which together give IND‑CCA for the whole scheme.

---

## 5. Practical considerations

* **Implementation overhead** – OAEP adds a single hash‑based mask‑generation step and a few extra modular multiplications; on a 3072‑bit modulus this is negligible compared to the original RSA exponentiation.
* **Compatibility** – Most cryptographic libraries already provide `RSA_encrypt`/`RSA_decrypt` with OAEP padding (e.g., OpenSSL `RSA_public_encrypt(..., RSA_PKCS1_OAEP_PADDING)`).  Replacing the padding flag is all that is required.
* **Key size** – The RSA modulus size (3072 bits) is still adequate for 128‑bit security against current factoring algorithms.
* **No change to `e`** – The public exponent can stay as `65537`; OAEP’s security does not depend on enlarging `e`.

---

## 6. Summary of the minimal fix
1. **Encode the 256‑bit session key with RSA‑OAEP** before the exponentiation.  This removes the multiplicative homomorphism and provides IND‑CCA security.
2. **Do not truncate the decrypted value**; recover the exact key from OAEP decoding and, if needed, run a standard KDF (HKDF‑SHA‑256) to obtain the symmetric key used by the AE scheme.
3. **Keep the rest of the protocol unchanged** – the same RSA key pair and the same AE primitive are reused.

With these two small changes the protocol becomes a textbook example of a *secure hybrid encryption* scheme and defeats the practical attack illustrated in part E.
