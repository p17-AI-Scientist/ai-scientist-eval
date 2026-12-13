# Problem F – Fixing the protocol with minimal changes

The attack succeeds because textbook RSA is multiplicatively homomorphic and the server discards the high‑order bits of the decrypted value.  Both problems disappear if RSA is used **only as a randomized, non‑malleable encapsulation primitive**.  The smallest, standard modification is:

1. **Replace textbook RSA with RSA‑OAEP** (or any IND‑CCA secure padding such as RSA‑PKCS#1 v2.2).  The public key 
   \((N,e)\) and private exponent \(d\) remain unchanged; only the encryption and decryption algorithms change.

2. **Encrypt the actual session key (or a fresh 256‑bit random seed) directly**.
   - Client generates a 256‑bit random value \(K_{raw}\).
   - It builds the OAEP‑encoded message \(M = \text{OAEP-Enc}_{pk}(K_{raw})\) using SHA‑256 as the hash and MGF1 as the mask‑generation function.
   - It sends the ciphertext \(C = M^{e} \bmod N\) to the server.

3. **Server decrypts with OAEP and does *not* truncate**.
   - Server computes \(K_{raw} = \text{OAEP-Dec}_{sk}(C)\).
   - Optionally runs a key‑derivation function, e.g. \(K = \text{HKDF}_{\text{SHA-256}}(K_{raw},\"session\")\), to obtain the symmetric key used for the AE scheme.

4. **All remaining steps stay the same** – the server encrypts the fixed confirmation message with the AE scheme under \(K\) and sends it back; the same key is used for subsequent traffic.

### Why this is sufficient
* **IND‑CCA security**: RSA‑OAEP is provably IND‑CCA under the RSA assumption.  The homomorphic property exploited by the attack no longer holds because OAEP adds randomness and a non‑linear mask; multiplying a ciphertext by a known factor does *not* correspond to a predictable transformation of the underlying plaintext.
* **No information leakage**: The server now returns the full OAEP‑decoded value (or a derived key) without discarding bits, so the attacker cannot obtain a linear side‑channel.
* **Minimal invasiveness**: The key‑generation material (the 3072‑bit modulus and exponent) does not need to change, no extra protocol messages are introduced, and only the encryption/decryption primitives are swapped for their OAEP‑wrapped versions – a change that is a single function call in any modern cryptographic library.

Thus, by merely switching from textbook RSA to RSA‑OAEP (or any other IND‑CCA‑secure padding) and eliminating the truncation step, the protocol becomes secure against the described chosen‑ciphertext attack while requiring the smallest possible modification to the existing design.
