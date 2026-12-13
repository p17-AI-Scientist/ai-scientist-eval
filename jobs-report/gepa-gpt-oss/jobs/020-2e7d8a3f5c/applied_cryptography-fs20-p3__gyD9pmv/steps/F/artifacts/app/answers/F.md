# Problem F – Making the RSA key‑transport protocol secure (2 points)

### Minimal, sound modifications

1. **Replace textbook RSA with RSA‑OAEP**
   * Use the standard Optimal Asymmetric Encryption Padding (OAEP) scheme (e.g. SHA‑256 based) with the same modulus `N` and exponent `e`.
   * OAEP introduces a random seed `r` for every encryption, turning the otherwise deterministic map `M ↦ M^e mod N` into a probabilistic one that is IND‑CCA secure under the RSA assumption.
   * The client now encrypts a *random 256‑bit session key* `K` directly:
   
   ```
   C = RSA‑OAEP‑Enc_{pk}(K).
   ```

2. **Derive the AE key from the RSA‑OAEP output**
   * After decryption, the server obtains exactly the same `K` (no truncation needed).  The key is already of the required length, so no hash‑truncation step is required.
   * If a larger key is desired, run a standard key‑derivation function (KDF) such as HKDF‑SHA‑256 on `K` to obtain the AE key:
   
   ```
   K_{AE} = HKDF‑SHA256(salt=∅, info="session‑key", IKM=K).
   ```

3. **Keep the rest of the protocol unchanged**
   * The server continues to use `K_{AE}` in the authenticated‑encryption scheme to encrypt the fixed confirmation message and to protect subsequent traffic.
   * No changes are required to the AE algorithm, the message format, or the network flow – only the RSA encryption/decryption primitives are swapped.

### Why these changes are sufficient
* **IND‑CCA security:** OAEP satisfies the IND‑CCA definition (Bellare–Rogaway proof) assuming the RSA problem is hard.  The multiplicative homomorphism that broke the original scheme no longer exists because OAEP masks the plaintext with a random padding block before the RSA exponentiation.
* **No deterministic mapping:** Each session uses fresh randomness, so an adversary cannot craft related ciphertexts such as `2^{et}C` that lead to predictable plaintext transformations.
* **Eliminate truncation:** The server now uses the full decrypted value; there is no information loss that an attacker could exploit by shifting bits.
* **Minimal invasiveness:** Only the two one‑way functions (`RSA‑OAEP‑Enc` and `RSA‑OAEP‑Dec`) are changed.  All other components—key sizes, the public modulus, the AE scheme, the protocol messages—remain untouched, satisfying the developer’s desire for the smallest possible alteration.

In summary, swapping textbook RSA for RSA‑OAEP (or any proven CCA‑secure hybrid encryption wrapper) and removing the ad‑hoc truncation‑‑hash step yields a protocol that is provably secure under the standard RSA hardness assumption while requiring only a tiny change to the existing code base.
