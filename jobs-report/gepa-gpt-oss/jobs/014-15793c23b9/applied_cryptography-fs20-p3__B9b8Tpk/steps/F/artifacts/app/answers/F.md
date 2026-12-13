# Problem 3 – Question F (2 points)

**How to harden the developer’s key‑transport protocol with minimal changes**

The original construction fails because it uses *textbook RSA* (a deterministic, multiplicatively homomorphic encryption) and then applies a *truncation‑then‑hash* operation that can be forced to a constant value.  The fix therefore has to address **two independent weaknesses**:

1. **Lack of semantic security** – textbook RSA leaks linear relationships between ciphertexts.
2. **Deterministic post‑processing** – the server discards part of the decrypted value before hashing, which allows an attacker to influence the hashed input.

Both problems are eliminated by the standard, minimally invasive transformation used in practice: **apply a proven RSA padding scheme and derive the session key with a KDF**.  The changes are limited to the client‑side encryption step and the server‑side decryption step; the rest of the protocol (the AE‑encrypted confirmation and subsequent data exchange) can stay unchanged.

---
## 1. Replace textbook RSA with RSA‑OAEP

RSA‑OAEP (Optimal Asymmetric Encryption Padding) is a randomized padding algorithm that turns RSA into an IND‑CCA secure public‑key encryption scheme (provided the underlying hash function is a random oracle).  The transformation is:

* **Client side**
  1. Generate a fresh 256‑bit session key `K` (instead of a 1024‑bit random `R`).
  2. Encode `K` with OAEP using a hash function `H` (e.g., SHA‑256) and a mask‑generation function `MGF1`:
     
     \[\text{EM} = \text{OAEPEncode}(K;\,\text{label}=\emptyset)\] 
  3. Compute the RSA ciphertext
     \[ C = \text{Enc}_{\text{RSA‑OAEP}}(pk, \text{EM}) = \text{EM}^{\,e} \bmod N .\]
  4. Send `C` to the server.

* **Server side**
  1. Decrypt with RSA‑OAEP to recover the exact 256‑bit `K`:
     \[ K = \text{OAEPDecode}(C^{d}\bmod N).\]
  2. Use `K` directly as the symmetric key for the AE scheme.

**Why this is sufficient**
* OAEP adds randomness (a seed) and a hash‑based encoding, destroying the multiplicative homomorphism – an attacker can no longer construct useful relations such as `2^{et}C`.
* The decoding step either returns the original `K` or aborts (returning `⊥`).  Hence any malformed ciphertext—whether forged or the result of a malleability attack—will be rejected before any key material is derived.
* OAEP is proven IND‑CCA under the random‑oracle model, which matches the security requirement for the key‑transport step.

---
## 2. Remove the unsafe “truncate‑then‑hash” step

The original scheme took the *least‑significant* 1024 bits of the decrypted integer and hashed them with SHA‑256.  This linear operation is unnecessary once OAEP is used because OAEP already guarantees that the recovered value is exactly the 256‑bit session key.  Consequently we **delete** the truncation entirely and **use the OAEP‑decoded key directly**.

If the developer still wishes to derive a longer key from `K` (e.g., for an AE scheme that expects a 256‑bit key), a standard **KDF** such as HKDF‑SHA‑256 can be applied:

```
K_enc = HKDF‑SHA256(K, info="AE key", L=32)   // 32 bytes = 256 bits
```

This KDF is also deterministic but its input is now a *secret* uniformly random value, so the output is pseudorandom and independent of any attacker‑controlled manipulation.

---
## 3. Minimal code‑level changes

| Component | Original code (conceptual) | Modified code (conceptual) |
|-----------|----------------------------|----------------------------|
| Client    | `R ← {0,1}^{1024}`<br>`C = R^e mod N` | `K ← {0,1}^{256}`<br>`EM = OAEPEncode(K)`<br>`C = EM^e mod N` |
| Server    | `R' = C^d mod N`<br>`R'_low = low1024(R')`<br>`K = SHA256(R'_low)` | `EM = C^d mod N`<br>`K = OAEPDecode(EM)` (or `K_enc = HKDF‑SHA256(K, …)`) |

Only two library calls are added (OAEP encode/decode, optional HKDF) and the rest of the protocol—sending the AE‑encrypted confirmation and using `K` for later messages—remains untouched.

---
## 4. Security argument (compact)
1. **IND‑CCA security** of RSA‑OAEP ensures that any polynomial‑time adversary, even with a decryption oracle, cannot distinguish the encrypted session key from random.  Therefore the attacker cannot learn `K` from the ciphertext.
2. **Authentication** is provided by the AE scheme; any malformed ciphertext will cause the OAEP decode to output `⊥`, and the server will abort before using a key derived from invalid data.
3. **No leakage through truncation** because the truncation step is eliminated; the key material is exactly the output of OAEP, which is uniformly random.
4. **Efficiency** – OAEP adds a single hash‑function pass and a mask‑generation loop (linear in the RSA modulus size).  The overhead is negligible compared with RSA exponentiation and is already standard in all cryptographic libraries.

---
## 5. Summary of the minimally invasive fix
1. **Replace textbook RSA with RSA‑OAEP** (or any IND‑CCA‑secure padding such as RSA‑PKCS#1 v2.2).  This removes multiplicative malleability.
2. **Generate the session key directly** (256‑bit random) and let OAEP encode it; **remove the truncate‑then‑hash** step.
3. **Optionally run a KDF** on the recovered key if the downstream AE scheme requires a derived key of a specific length.

These three small changes turn the protocol from insecure to provably secure under the standard RSA‑OAEP IND‑CCA assumption, while preserving the original high‑level flow and requiring only minor adjustments to the client and server code.