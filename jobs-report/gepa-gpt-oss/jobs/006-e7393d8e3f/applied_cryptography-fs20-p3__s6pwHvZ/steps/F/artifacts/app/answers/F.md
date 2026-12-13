# Problem F – Making the protocol secure (minimal changes)

The current construction suffers from a classic RSA‑multiplicative malleability attack (see Problem E).  The easiest way to fix it is to **eliminate the raw RSA operation on a value that is later truncated** and to **introduce a proper randomized padding / key‑derivation step**.  The changes below require only a few lines of code on both client and server and preserve the overall design (the server still receives a single RSA ciphertext and derives a symmetric key from it).

---

## 1. Use RSA OAEP (or PKCS#1 v2.2) encryption

* Replace the textbook computation
  
  ```
  C = R^e mod N
  ```
  
  with
  
  ```
  C = OAEP_Enc_{(N,e)}(R)
  ```
  where `R` is a uniformly random *256‑bit* session key (or a 256‑bit seed for a KDF).
* OAEP adds a **random oracle‑style mask** before exponentiation, destroying RSA’s multiplicative homomorphism and providing IND‑CCA security under the RSA‑OAEP theorem.
* The server runs the corresponding OAEP decryption to obtain the exact same 256‑bit value; no truncation is needed.

### Minimal code impact
```python
# client (original) – insecure
R = os.urandom(128)               # 1024‑bit random string
C = pow(int.from_bytes(R, 'big'), e, N)

# client (secure) – only two lines change
R = os.urandom(32)                # 256‑bit session key
C = rsa_oaep_encrypt(R, N, e)     # library call that implements OAEP
```
```python
# server (original) – insecure
Rprime = pow(C, d, N)
K = hashlib.sha256(Rprime.to_bytes(128, 'big')).digest()

# server (secure) – only two lines change
R = rsa_oaep_decrypt(C, N, d)     # returns exactly the 256‑bit value
K = R                             # or K = HKDF(R) if a longer key is required
```
Only the encryption/decryption primitives are swapped; the surrounding protocol (the AE‑encrypted confirmation message) stays unchanged.

---

## 2. Derive the symmetric key with a proper KDF

Even when OAEP is used, best practice is to feed the recovered random value into a **Key‑Derivation Function** (e.g., HKDF‑SHA‑256) rather than a bare hash.  This:
1. Expands the 256‑bit seed to any required key length (e.g., 256‑bit AE key + 128‑bit MAC key).
2. Provides domain separation and resistance against related‑key attacks.

```python
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes

# After OAEP decryption
seed = R                         # 32‑byte value
hkdf = HKDF(algorithm=hashes.SHA256(), length=64, salt=None, info=b"session")
K_material = hkdf.derive(seed)   # 64 bytes = 256‑bit AE key || 256‑bit MAC key
AE_key, MAC_key = K_material[:32], K_material[32:]
```
The rest of the protocol can continue to use `AE_key` for authenticated encryption of the confirmation message and all subsequent data.

---

## 3. Why these minimal changes achieve security

| Issue in the original design | Fix introduced | Security effect |
|------------------------------|----------------|-----------------|
| **Multiplicative malleability** – attacker can create `2^{et}·C` and learn bits of `R`. | OAEP randomises the plaintext before exponentiation, breaking the homomorphism. | The attacker can no longer relate ciphertexts to each other; IND‑CCA security holds. |
| **Truncation of RSA output** – discarding high bits leaks information and enables the bit‑recovery attack. | No truncation; the entire OAEP‑decoded block (exactly the 256‑bit seed) is used. | The server never discards part of the secret; the attacker receives no usable side‑channel. |
| **Plain SHA‑256 of RSA output** – deterministic, no key‑separation. | HKDF (or at least a fresh hash) on the OAEP‑decoded seed. | Guarantees a uniformly random key for the symmetric primitive and allows easy expansion to required key sizes. |

All three fixes are **standard, well‑studied primitives** and can be implemented with existing cryptographic libraries.  They require only a few lines of code, no change to the network message format, and preserve the original high‑level workflow: the client sends a single RSA ciphertext, the server decrypts once, derives a symmetric key, and proceeds with authenticated encryption.

---

## 4. Summary of the minimally invasive transformation
1. Generate a *256‑bit* session key (or seed) on the client.
2. Encrypt it with **RSA‑OAEP** using the existing public key `(N,e)`.
3. Send the OAEP ciphertext `C` to the server.
4. Server decrypts with RSA‑OAEP, obtaining the exact 256‑bit seed.
5. Run a **KDF** (e.g., HKDF‑SHA‑256) on the seed to obtain the symmetric keys needed for the AE scheme.
6. Continue the protocol unchanged.

With these two small replacements the protocol becomes IND‑CCA secure under the standard RSA‑OAEP assumption, eliminates the exploitable truncation, and provides a sound basis for the subsequent symmetric encryption. This is the minimal set of changes that restores security without redesigning the whole protocol.

---

*End of answer.*