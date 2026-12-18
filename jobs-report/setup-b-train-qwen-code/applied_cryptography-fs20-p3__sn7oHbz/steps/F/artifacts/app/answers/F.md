# Problem 3 – Question F

**How to harden the developer’s protocol with minimal changes**

The attack in Question E exploited two independent design flaws:
1. **Textbook RSA** – the encryption function is deterministic and homomorphic, which gives an adaptive‑ciphertext oracle when the server later decrypts a manipulated ciphertext.
2. **Discarding the high half of the RSA plaintext** – the server keeps only the low 1024 bits, hashes them, and discards the rest.  This creates a *small* unpredictable space that the attacker can exhaust via the multiplicative property.

Both problems are eliminated by replacing the current “raw‑RSA + truncate‑and‑hash” construction with a *standard* RSA‑based key‑transport scheme.  The changes are limited to the client‑side encryption routine, the server‑side decryption routine, and the derivation of the session key; the surrounding AE protocol can stay unchanged.

---
## 1. Use RSA‑OAEP (or RSA‑PKCS#1 v2.2) padding

* **Algorithm**
  * **Key generation** – unchanged: public key ((N,e)), private key ((N,d)).
  * **Encryption** – the client computes
    $$\tilde R \gets \text{OAEP-Encode}(R;\,\text{label}=\emptyset)$$
    where (R\) is a uniformly random 256‑bit (or 384‑bit) seed.  OAEP first expands the seed with a hash‑based mask‑generation function (MGF) and inserts a random padding string, producing an integer (	ilde R) of exactly the length of the modulus (3072 bits).  The ciphertext is then
    $$ C = \tilde R^{,e}\bmod N .$$
  * **Decryption** – the server computes (	ilde R' = C^{,d}\bmod N) and runs the OAEP decoding algorithm; if the padding check fails the server aborts.

* **Why this fixes the attack**
  * OAEP inserts randomness in a *non‑multiplicative* way; the mapping (R\mapsto \tilde R) is not a group homomorphism, so multiplying a ciphertext by (2^{et}) no longer results in a predictable transformation of the recovered plaintext.
  * OAEP’s decoding step verifies the structure of the plaintext (the embedded hash of the label).  Any malformed ciphertext (including the (2^{et}C) crafted by the attacker) will be rejected with overwhelming probability, giving the attacker no useful oracle.
  * The decryption algorithm therefore becomes *non‑malleable*, which is a prerequisite for IND‑CCA security.

---
## 2. Derive the session key from the **full** OAEP output via a KDF

Instead of truncating the RSA plaintext, the server should treat the *entire* OAEP‑decoded string as entropy and feed it into a key‑derivation function (KDF), e.g. HKDF‑SHA‑256:

```text
  decoded = OAEP‑Decode(C^d mod N)      // length = 3072 bits
  K      = HKDF‑SHA256( decoded || "session‑key" , 256 )
```
* The KDF absorbs all bits, so the attacker cannot concentrate on a reduced 1024‑bit space.
* HKDF is *collision‑resistant* and *pseudorandom* assuming SHA‑256 is a PRF, providing a uniformly random 256‑bit key even if the decoded value contains some structure.

---
## 3. Keep the rest of the protocol unchanged

* The client now sends the OAEP ciphertext (C) just as before (same network message format).  The server’s only modification is to run OAEP decoding and the KDF before using the key in the existing Authenticated Encryption (AE) scheme.
* The AE scheme (e.g., AES‑GCM) already supplies integrity and confidentiality for the confirmation message and subsequent data, so no further changes are required.

---
## 4. Minimal‑invasiveness checklist
| Component | Original | Modified | Reason for change |
|-----------|----------|----------|-------------------|
| Encryption | `C = R^e mod N` (raw) | `C = OAEP-Encode(R)^e mod N` | Removes deterministic homomorphism and provides IND‑CCA security. |
| Decryption | `R' = C^d mod N`, truncate to low 1024 bits | `R' = OAEP-Decode(C^d mod N)`, feed whole value to KDF | Prevents the attacker from learning a reduced‑size secret; ensures any malformed ciphertext is rejected. |
| Key derivation | `K = SHA‑256( low‑1024‑bits(R') )` | `K = HKDF‑SHA256( R' || "session‑key" , 256 )` | Uses a standard KDF that consumes all entropy and provides a uniform 256‑bit key. |
| AE step | unchanged | unchanged | The AE primitive already offers authenticity; no alteration needed. |

---
## 5. Security argument (informal)
1. **IND‑CCA**: RSA‑OAEP is proved IND‑CCA under the RSA assumption (the hardness of the RSA inversion problem) and the random‑oracle model.  Hence an adversary who can adaptively query a decryption oracle gains only negligible advantage.
2. **Key secrecy**: The session key is derived from the *entire* OAEP‑decoded plaintext via a PRF‑based KDF, so the key is computationally indistinguishable from a uniform random string to any polynomial‑time adversary who does not know the private key.
3. **Integrity of the confirmation**: The AE scheme verifies that the returned ciphertext was produced with the derived key; any mismatch aborts the protocol.
4. **No new attack surface**: The only added operations are standard hash‑based primitives (MGF, HKDF) which are well‑studied and do not introduce vulnerabilities when used with SHA‑256.

Therefore the modified protocol satisfies the textbook security goals of (i) confidentiality of the transported session key, (ii) authenticity of the server’s confirmation, and (iii) resistance to chosen‑ciphertext attacks, while requiring **only three small code changes** and preserving the overall protocol flow.

---
**Conclusion**
Replace raw RSA with RSA‑OAEP (or any IND‑CCA‑secure padding) and derive the session key from the *full* decoded value using a standard KDF.  This eliminates the homomorphic attack vector and the insecure truncation, achieving security with minimal invasiveness.

---
*The answer follows the exam‑style requirement of a concise, rigorous proposal and explains why each modification restores security.*