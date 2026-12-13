# Question F – Minimal secure modification of the protocol

The original construction is insecure because it uses **textbook (deterministic) RSA** and then **truncates** the decrypted value before hashing.  The multiplicative homomorphism of RSA allows an active attacker to force the server to reuse the same 1024‑bit value and recover the session key.

A **minimal, standards‑compliant change** consists of two small replacements while leaving the rest of the protocol untouched:

---

## 1. Replace textbook RSA with a *randomised* RSA encryption scheme

- **RSA‑OAEP** (PKCS #1 v2.2) is the de‑facto secure wrapper for RSA.  It adds a random seed and a mask‑generation function, turning the otherwise deterministic exponentiation into a probabilistic encryption.
- The client now generates a fresh random 256‑bit (or longer) value **K** that will be used as the symmetric key **directly**.
- The client encrypts it:
  
  ```
  C = RSA_OAEP_Enc(pk, K; label = "")
  ```
  The label may be left empty or set to a protocol‑specific identifier.
- The server decrypts with the matching OAEP routine:
  
  ```
  K = RSA_OAEP_Dec(sk, C)
  ```

Because OAEP ciphertexts are **not multiplicative**, the attacker cannot craft a ciphertext of the form \(2^{e t} C\) that results in a predictable plaintext.  The attack from Question E therefore fails.

---

## 2. Derive the session key from the *full* OAEP plaintext (or run a KDF)

- The OAEP output already gives the exact symmetric key required, so **no truncation** is necessary.
- If the protocol prefers a key of a different length, apply a standard **key‑derivation function (KDF)** such as HKDF‑SHA‑256:
  
  ```
  K' = HKDF_SHA256( K || "session" )   // yields the desired key size
  ```
- The server then uses `K'` (or `K` if no KDF is needed) in the authenticated‑encryption (AE) scheme to encrypt the fixed confirmation message and for all subsequent communication.

---

## 3. Why this is minimally invasive

| Aspect | Original design | Revised design | Change required |
|--------|----------------|----------------|-----------------|
| RSA primitive | Textbook RSA (`C = R^e mod N`) | RSA‑OAEP (`C = RSA_OAEP_Enc(pk, K)`) | Swap the encryption/decryption routine (library call) |
| Post‑processing | Truncate to 1024 bits, then `SHA‑256` | Directly use OAEP plaintext (or apply a KDF) | Remove truncation step; optional KDF call |
| Rest of protocol | AE encryption of a fixed message, later data exchange | Unchanged – same AE scheme, same message format | No modifications needed |

Only two function calls are added/changed; the overall message flow remains identical: the client sends a single ciphertext, the server replies with an AE ciphertext, and both parties use the derived key thereafter.

---

## 4. Security justification

1. **IND‑CCA security** – RSA‑OAEP is proven IND‑CCA secure under the RSA assumption (the hardness of the RSA problem) in the random‑oracle model.  This guarantees that even an active adversary who can query the decryption oracle cannot distinguish encryptions of chosen messages.
2. **Key integrity** – Because the full OAEP plaintext is used, the derived key is a one‑to‑one function of the ciphertext.  No information is lost, eliminating the possibility of forcing the server to reuse the same truncated value.
3. **Collision resistance** – The optional KDF inherits the collision resistance of the underlying hash (SHA‑256), but collisions are not required for security; the KDF merely expands or formats the key.

Consequently the modified protocol satisfies the usual security goals for key transport: confidentiality of the session key, authenticity of the server’s confirmation message (provided by the AE scheme), and resistance to chosen‑ciphertext attacks.

---

**In summary**, replace textbook RSA with RSA‑OAEP (or another randomized padding scheme), stop discarding bits, and optionally run a standard KDF on the recovered key.  This fixes the protocol with the smallest possible change while preserving its overall structure.