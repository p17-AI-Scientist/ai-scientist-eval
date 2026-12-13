# Problem 2 – Question B (6 points)

## Composition of Symmetric Encryption and MAC
Let the **encryption primitive** be
\[\Pi_E = (\mathsf{KGen}_E,\;\mathsf{Enc},\;\mathsf{Dec})\]
and the **MAC primitive** be
\[\Pi_M = (\mathsf{KGen}_M,\;\mathsf{Tag},\;\mathsf{Vfy})\].
Both primitives operate on a security parameter \(\lambda\) and output keys of appropriate length.

When we combine them we obtain an **authenticated‑encryption (AE) scheme** \(\Pi_{AE}\) whose algorithms are derived from the two sub‑schemes.  Three classical ways of composition are widely discussed in the literature:

1. **Encrypt‑then‑MAC (EtM)**
2. **MAC‑then‑Encrypt (MtE)**
3. **Encrypt‑and‑MAC (E\&M)**

Below we describe each construction formally, list the concrete steps for the three algorithms \((\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\) of the resulting AE scheme, and comment on the typical security intuition.

---

## 1. Encrypt‑then‑MAC (EtM)
### Key generation
1. Sample an encryption key \(k_E \leftarrow \mathsf{KGen}_E(1^\lambda)\).
2. Sample a MAC key \(k_M \leftarrow \mathsf{KGen}_M(1^\lambda)\).
3. Output the combined key \(k = (k_E, k_M)\).

### Encryption \(\mathsf{Enc}_{k}(m)\)
1. Compute the ciphertext of the plaintext: \(c \gets \mathsf{Enc}_{k_E}(m)\).
2. Compute a tag over the *entire* ciphertext (including any IV/nonce if the encryption scheme is probabilistic): \(\tau \gets \mathsf{Tag}_{k_M}(c)\).
3. Output the authenticated ciphertext \(C \gets (c,\tau)\).

### Decryption \(\mathsf{Dec}_{k}(C)\)
1. Parse the input as \(C=(c,\tau)\).
2. Verify the MAC: reject if \(\mathsf{Vfy}_{k_M}(c,\tau) = \bot\).
3. If verification succeeds, decrypt: \(m \gets \mathsf{Dec}_{k_E}(c)\).
4. Return \(m\) (or \(\bot\) on any failure).

### Security intuition
* The MAC authenticates **exactly** what the receiver will later decrypt, so any modification of the ciphertext is detected before decryption.
* Under the standard assumption that \(\Pi_E\) is IND‑CPA and \(\Pi_M\) is strongly unforgeable, EtM provably achieves IND‑CPA + INT‑CTXT, i.e. full AE security.
* This is the construction recommended by modern standards (e.g., TLS 1.2+ and many NIST modes).

---

## 2. MAC‑then‑Encrypt (MtE)
### Key generation
Same as EtM: generate independent keys \(k_E\) and \(k_M\); output \(k=(k_E,k_M)\).

### Encryption \(\mathsf{Enc}_{k}(m)\)
1. Compute a MAC on the plaintext: \(\tau \gets \mathsf{Tag}_{k_M}(m)\).
2. Form the *augmented plaintext* \(m' \gets (m,\tau)\).
3. Encrypt the augmented plaintext: \(c \gets \mathsf{Enc}_{k_E}(m')\).
4. Output the ciphertext \(C \gets c\) (the tag is now hidden inside the ciphertext).

### Decryption \(\mathsf{Dec}_{k}(C)\)
1. Decrypt: \(m' \gets \mathsf{Dec}_{k_E}(C)\).  If decryption fails, output \(\bot\).
2. Parse \(m'\) as \((m,\tau)\).
3. Verify the MAC on the recovered plaintext: accept if \(\mathsf{Vfy}_{k_M}(m,\tau)=\text{accept}\), otherwise output \(\bot\).

### Security intuition
* The MAC authenticates the *original* plaintext; the integrity check occurs **after** decryption.
* If the encryption scheme is not *integrity‑preserving* (e.g., a deterministic or malleable cipher), an adversary might tamper with the ciphertext in a way that causes a predictable change in the decrypted plaintext **and** the attached tag, potentially leading to a forgery.
* Provably, MtE can fail to achieve INT‑CTXT unless the encryption scheme is also *CMA‑secure* (i.e., provides ciphertext integrity).  Consequently, MtE is not recommended for generic composition without additional assumptions.

---

## 3. Encrypt‑and‑MAC (E\&M)
### Key generation
Again generate independent keys \(k_E\) and \(k_M\); output \(k=(k_E,k_M)\).

### Encryption \(\mathsf{Enc}_{k}(m)\)
1. Encrypt the plaintext: \(c \gets \mathsf{Enc}_{k_E}(m)\).
2. Independently compute a MAC on the *plaintext* (or on the ciphertext – the definition varies; we adopt the standard version where the MAC is on the plaintext): \(\tau \gets \mathsf{Tag}_{k_M}(m)\).
3. Output the pair \(C \gets (c,\tau)\).

### Decryption \(\mathsf{Dec}_{k}(C)\)
1. Parse \(C=(c,\tau)\).
2. Decrypt to recover the candidate plaintext: \(m \gets \mathsf{Dec}_{k_E}(c)\).  If decryption fails, output \(\bot\).
3. Verify the MAC on the recovered plaintext: accept if \(\mathsf{Vfy}_{k_M}(m,\tau)=\text{accept}\), otherwise output \(\bot\).

### Security intuition
* Two independent authenticity checks are performed: one hidden inside the ciphertext (the MAC on the plaintext) and one visible outside (the ciphertext itself).
* Because the MAC is computed **before** encryption, an attacker who modifies the ciphertext cannot influence the MAC value; the verification step after decryption will reject any altered plaintext.
* However, the MAC does **not** protect the ciphertext itself; an adversary may still learn information from the ciphertext (e.g., length or pattern) unless the underlying encryption is IND‑CPA.  Moreover, if the MAC verification is performed *after* decryption, a malformed ciphertext might cause decryption errors that leak side‑channel information.
* Formal proofs show that E\&M attains AE security only when the encryption scheme is IND‑CPA and the MAC is strongly unforgeable **and** the MAC is computed on the plaintext (or on the ciphertext with a domain‑separated key).  In practice EtM is preferred because it cleanly separates confidentiality and integrity checks.

---

## Summary table
| Composition | How the keys are generated | What is MAC‑ed | Order of operations | Typical security guarantee |
|--------------|----------------------------|----------------|---------------------|----------------------------|
| **Encrypt‑then‑MAC (EtM)** | Independent \(k_E, k_M\) | Ciphertext (including nonce/IV) | Encrypt → MAC | Provably IND‑CPA + INT‑CTXT (full AE) |
| **MAC‑then‑Encrypt (MtE)** | Independent \(k_E, k_M\) | Plaintext (tag appended) | MAC → Encrypt | May fail INT‑CTXT if encryption is malleable; needs extra integrity of encryption |
| **Encrypt‑and‑MAC (E\&M)** | Independent \(k_E, k_M\) | Plaintext (or optionally ciphertext) | Encrypt **and** MAC in parallel | Secure under stronger assumptions; EtM is simpler and preferred |

The three constructions illustrate that **the placement of the MAC relative to encryption matters critically for security**.  The standard recommendation in modern cryptography is to use **Encrypt‑then‑MAC** because it cleanly guarantees both confidentiality and integrity without additional constraints on the encryption primitive.
