# Question B – Authenticated‑Encryption Composition (6 points)

We are given two independent symmetric primitives:

* **Encryption scheme**  \(\Pi_E = (\text{KGen}_E,\;\text{Enc},\;\text{Dec})\)
* **MAC scheme**         \(\Pi_M = (\text{KGen}_M,\;\text{Tag},\;\text{Vfy})\)

Both schemes are assumed to be *correct*: for any key \(k\) and any message \(m\) we have
\[ \text{Dec}_k(\text{Enc}_k(m)) = m \qquad\text{and}\qquad \text{Vfy}_k(m,\text{Tag}_k(m)) = \text{accept}. \]

The three standard generic compositions that turn \((\Pi_E,\Pi_M)\) into an **authenticated‑encryption (AE) scheme** are:

---

## 1. Encrypt‑then‑MAC (EtM)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Generate independent keys
\[ k_E \leftarrow \text{KGen}_E(),\quad k_M \leftarrow \text{KGen}_M() \]
| **Encryption** | 1. Compute the ciphertext \(c = \text{Enc}_{k_E}(m)\).
2. Compute a tag over the *ciphertext* (and optionally associated data \(ad\))
   \[ t = \text{Tag}_{k_M}(c) \] (or \(t = \text{Tag}_{k_M}(c \| ad)\) ).
3. Output the pair \((c, t)\).
| **Decryption** | 1. Verify the tag first:
   \[ \text{Vfy}_{k_M}(c, t) = \text{accept}? \]
   If verification fails, output \(\perp\).
2. Otherwise decrypt:
   \[ m = \text{Dec}_{k_E}(c) \] and output \(m\).

**Rationale.**  The MAC authenticates the *ciphertext*, which is already the result of the confidentiality transformation.  Any modification of \(c\) is detected before the potentially dangerous decryption step, eliminating ciphertext‑malleability attacks.  If \(\Pi_E\) is IND‑CPA and \(\Pi_M\) is strongly unforgeable (UF‑CMA), the resulting construction is IND‑CCA and INT‑CTXT secure, i.e. a secure AE scheme.

---

## 2. MAC‑then‑Encrypt (MtE)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Same as EtM: \(k_E \leftarrow \text{KGen}_E(),\; k_M \leftarrow \text{KGen}_M()\).
| **Encryption** | 1. Compute a MAC on the *plaintext* (and optional associated data \(ad\)):
   \[ t = \text{Tag}_{k_M}(m) \] (or \(t = \text{Tag}_{k_M}(m \| ad)\)).
2. Concatenate the message and the tag, then encrypt the whole string:
   \[ c = \text{Enc}_{k_E}(m \| t) \].
3. Output the ciphertext \(c\) alone (the tag is hidden inside).
| **Decryption** | 1. Decrypt the ciphertext:
   \[ m\|t = \text{Dec}_{k_E}(c) \].
2. Split the result into a candidate message \(m'\) and tag \(t'\).
3. Verify the tag with the MAC key:
   \[ \text{Vfy}_{k_M}(m', t') = \text{accept}? \]
   If verification succeeds output \(m'\), otherwise output \(\perp\).

**Rationale.**  The MAC protects the *plaintext* but is itself encrypted.  Correctness follows because decryption recovers exactly the original \((m,t)\).  However, security is weaker: an attacker who can modify the ciphertext may cause controlled changes in the decrypted plaintext before verification, potentially leading to *chosen‑ciphertext* attacks unless the encryption scheme is already CCA‑secure.  Consequently, MtE does **not** automatically yield a secure AE scheme from merely IND‑CPA encryption and a UF‑CMA MAC.

---

## 3. Encrypt‑and‑MAC (E&M)

| Phase | Operation |
|-------|-----------|
| **Key generation** | Independent keys as before: \(k_E \leftarrow \text{KGen}_E(),\; k_M \leftarrow \text{KGen}_M()\).
| **Encryption** | 1. Encrypt the plaintext:
   \[ c = \text{Enc}_{k_E}(m) \].
2. Compute a MAC *directly on the plaintext* (or on associated data):
   \[ t = \text{Tag}_{k_M}(m) \] (or \(t = \text{Tag}_{k_M}(m \| ad)\)).
3. Output the pair \((c, t)\).
| **Decryption** | 1. Decrypt the ciphertext to obtain a candidate message \(m' = \text{Dec}_{k_E}(c)\).
2. Verify the MAC on \(m'\):
   \[ \text{Vfy}_{k_M}(m', t) = \text{accept}? \]
   If verification passes output \(m'\); otherwise output \(\perp\).

**Rationale.**  The MAC authenticates the *plaintext* while the ciphertext provides confidentiality.  Because verification happens **after** decryption, the construction is vulnerable to the same type of malleability issues as MtE unless the encryption algorithm is already CCA‑secure.  When the encryption scheme is IND‑CCA (or an authenticated‑encryption scheme by itself) and the MAC is UF‑CMA, the E&M composition is secure, but the security guarantee does not follow from IND‑CPA alone.

---

## Summary of the three generic compositions

| Construction | What is MAC’ed? | Order of operations | Typical security guarantee (assuming only IND‑CPA encryption + UF‑CMA MAC) |
|--------------|----------------|--------------------|---------------------------------------------------|
| **EtM**      | Ciphertext (or ciphertext‖AD) | Encrypt → MAC | Provides IND‑CCA and INT‑CTXT, i.e. a *secure* AE scheme |
| **MtE**      | Plaintext (tag is encrypted) | MAC → Encrypt | Does **not** automatically give CCA security; can be broken with ciphertext‑malleability attacks |
| **E&M**      | Plaintext (tag sent separately) | Encrypt **and** MAC (parallel) | Same limitation as MtE – security depends on the encryption being already CCA‑secure |

All three constructions use *independent* keys \(k_E\) and \(k_M\); re‑using a key across the two primitives would invalidate the security proofs.

---

*The above description fully specifies the algorithms for each composition and explains why **Encrypt‑then‑MAC** is the preferred generic method for building a provably secure authenticated‑encryption scheme.*