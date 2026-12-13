# Problem 2 – Question B

**Authenticated Encryption by Composition**

We are given a symmetric encryption scheme
\[ (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec}) \]
and a MAC scheme
\[ (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy}) .\]
Both schemes use independent secret keys.  Three canonical ways to combine them into an **AE** (Authenticated Encryption) construction are:

---

## 1. Encrypt‑then‑Mac (EtM)

### Construction
1. **Key generation**:  Generate two independent keys
   \[ k_E \leftarrow \mathsf{KGen}_E(1^\lambda),\qquad k_M \leftarrow \mathsf{KGen}_M(1^\lambda). \]
2. **Encryption** (on a plaintext \(m\)):
   * Compute the ciphertext of the encryption layer
     \[ c \gets \mathsf{Enc}_{k_E}(m). \]
   * Compute a MAC over the *entire* ciphertext
     \[ t \gets \mathsf{Tag}_{k_M}(c). \]
   * Output the authenticated ciphertext \( (c, t) \).
3. **Decryption** (on an authenticated ciphertext \((c, t)\)):
   * Verify the tag first:
     \[ \text{if }\; \neg\mathsf{Vfy}_{k_M}(c, t) \;\text{ then output } \bot. \]
   * If the tag is valid, decrypt the ciphertext:
     \[ m \gets \mathsf{Dec}_{k_E}(c). \]
   * Output \(m\).

### Rationale & Security
* The MAC authenticates the *ciphertext* **before** any decryption is attempted, eliminating any possibility of decryption‑oracle attacks on the underlying encryption scheme.
* If \(\mathsf{Enc}\) is IND‑CPA secure and \(\mathsf{Tag}\) is strongly unforgeable, the resulting construction is provably IND‑CPA‑secure **and** INT‑CTXT‑secure.  This is the standard and most widely recommended composition.

---

## 2. Mac‑then‑Encrypt (MtE)

### Construction
1. **Key generation**: As above, obtain independent keys \(k_E\) and \(k_M\).
2. **Encryption** (on \(m\)):
   * Compute the MAC of the plaintext
     \[ t \gets \mathsf{Tag}_{k_M}(m). \]
   * Concatenate the tag with the plaintext, forming the augmented message
     \[ m' \gets m \|\| t. \]
   * Encrypt the whole thing
     \[ c \gets \mathsf{Enc}_{k_E}(m'). \]
   * Output the ciphertext \(c\) (the tag is now hidden inside the encryption).
3. **Decryption** (on \(c\)):
   * Decrypt first
     \[ m' \gets \mathsf{Dec}_{k_E}(c). \]
   * Split \(m'\) into \(m\) and \(t\).
   * Verify the tag on the recovered plaintext:
     \[ \text{if } \neg\mathsf{Vfy}_{k_M}(m, t) \;\text{ then output } \bot,\;\text{ else output } m. \]

### Remarks
* The MAC is *encrypted*, so an adversary cannot see the tag directly.  However, the tag is not protected against *modification* before decryption – an attacker could flip bits in the ciphertext that, after decryption, corrupt the tag in a way that still passes verification with non‑negligible probability for certain insecure MACs.
* Security proofs are more subtle.  MtE is secure **only** when the encryption scheme is **integrity‑preserving** (e.g., a ciphertext‑authentication‑code‑like encryption) and the MAC is strongly unforgeable.  In practice MtE is discouraged because many common encryption modes (e.g., CBC without integrity checks) do not satisfy the required integrity property.

---

## 3. Encrypt‑and‑Mac (E&M)

### Construction
1. **Key generation**: Generate independent keys \(k_E\) and \(k_M\) as before.
2. **Encryption** (on \(m\)):
   * Compute the ciphertext
     \[ c \gets \mathsf{Enc}_{k_E}(m). \]
   * Compute a MAC *directly on the original plaintext* (or on the ciphertext – both variants exist; the classic E&M uses the plaintext):
     \[ t \gets \mathsf{Tag}_{k_M}(m). \]
   * Output the pair \( (c, t) \).
3. **Decryption** (on \((c, t)\)):
   * Decrypt the ciphertext first:
     \[ m \gets \mathsf{Dec}_{k_E}(c). \]
   * Verify the MAC on the recovered plaintext:
     \[ \text{if } \neg\mathsf{Vfy}_{k_M}(m, t) \;\text{ then output } \bot,\;\text{ else output } m. \]

### Observations
* The MAC authenticates the plaintext, whereas the ciphertext provides confidentiality.  Because verification happens **after** decryption, a malformed ciphertext can cause the decryption algorithm to misbehave before the MAC check (e.g., padding‑oracle attacks) if the underlying encryption scheme leaks information during decryption error handling.
* When the encryption algorithm is **C‑CA (ciphertext‑authentication)** – meaning it already offers INT‑CTXT – adding a separate MAC does not increase security; it merely duplicates effort.  When the encryption lacks integrity, E&M does **not** achieve authenticated encryption unless the decryption routine is *constant‑time* and never reveals why it failed, which is difficult to guarantee.
* Consequently, E&M is the least recommended composition method in modern cryptography.

---

## 4. Summary Comparison

| Construction | Order of operations | What is MAC‑checked? | Where is verification performed? | Typical security stance |
|--------------|--------------------|----------------------|-----------------------------------|------------------------|
| **EtM**      | Encrypt → MAC      | Ciphertext \(c\)    | **Before** decryption (on \(c\)) | Strongest, standard choice |
| **MtE**      | MAC → Encrypt      | Plaintext \(m\)    | **After** decryption (on recovered \(m\)) | Requires integrity‑preserving encryption; rarely used |
| **E&M**      | Encrypt **and** MAC (independent) | Plaintext \(m\) (or ciphertext) | **After** decryption (on \(m\)) | May be insecure if decryption leaks info; not recommended |

---

**Conclusion**

For building a provably secure AE scheme from a stand‑alone encryption algorithm and a MAC, **Encrypt‑then‑Mac** is the preferred method.  It cleanly separates confidentiality and integrity, lets the MAC protect the ciphertext before any decryption is attempted, and its security proof follows directly from the IND‑CPA security of the encryption scheme and the strong unforgeability of the MAC.

---

*End of answer.*