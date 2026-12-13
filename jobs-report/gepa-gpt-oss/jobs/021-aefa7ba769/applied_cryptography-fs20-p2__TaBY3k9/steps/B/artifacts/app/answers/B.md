# Problem 2 – Question B (6 points)

In practice an **authenticated‑encryption (AE)** construction is often obtained by composing a symmetric encryption primitive \(\mathcal{E}= (\mathsf{KGen}_E,\;\mathsf{Enc},\;\mathsf{Dec})\) with a message‑authentication code (MAC) primitive \(\mathcal{M}= (\mathsf{KGen}_M,\;\mathsf{Tag},\;\mathsf{Vfy})\).  Three canonical ways of arranging the two primitives are known as:

* **Encrypt‑then‑Mac (EtM)**
* **Mac‑then‑Encrypt (MtE)**
* **Encrypt‑and‑Mac (E\&M)**

Below we describe each composition formally, give the concrete algorithms, and discuss the security intuition that makes the construction achieve authenticated‑encryption when the underlying building blocks are secure.

---

## 1. Encrypt‑then‑Mac (EtM)

**Key generation**
```
(k_E , k_M) ← (KGen_E(1^λ), KGen_M(1^λ))
```
Both keys are generated independently (or from a KDF using a master secret).

**Encryption (AE‑Enc)**
```
Input : key pair (k_E , k_M), plaintext m
c    ← Enc_{k_E}(m)          // ciphertext (often includes IV/nonce)
t    ← Tag_{k_M}(c)          // MAC of the *ciphertext*
output ← (c , t)
```
The MAC is computed **after** encryption and covers the entire ciphertext (including any nonce, associated data, etc.).

**Decryption (AE‑Dec)**
```
Input : key pair (k_E , k_M), (c , t)
if Vfy_{k_M}(c, t) = ⊥ then
    return ⊥                // reject immediately – integrity failure
m ← Dec_{k_E}(c)
return m
```
The verifier checks the tag first; only if it is valid do we decrypt.

### Security rationale
* If \(\mathcal{E}\) is IND‑CPA and \(\mathcal{M}\) is a strongly unforgeable MAC, then any adversary that could break confidentiality or integrity would either have to distinguish encryptions of chosen messages (breaking IND‑CPA) or forge a fresh valid tag on a ciphertext it never saw (breaking MAC unforgeability).  Both are impossible for PPT adversaries, therefore EtM yields a secure AE scheme.

---

## 2. Mac‑then‑Encrypt (MtE)

**Key generation**
```
(k_E , k_M) ← (KGen_E(1^λ), KGen_M(1^λ))
```

**Encryption (AE‑Enc)**
```
Input : (k_E , k_M), plaintext m
t    ← Tag_{k_M}(m)          // MAC of the *plaintext*
π    ← (m , t)               // concatenate (or encode) plaintext and tag
c    ← Enc_{k_E}(π)          // encrypt the pair
output ← c
```
Only the ciphertext \(c\) is transmitted; the tag is hidden inside the encryption.

**Decryption (AE‑Dec)**
```
Input : (k_E , k_M), ciphertext c
π    ← Dec_{k_E}(c)          // obtain (m , t)
Parse π as (m , t)
if Vfy_{k_M}(m, t) = ⊥ then
    return ⊥                // reject – integrity failure
return m
```
After decryption we verify the MAC on the recovered plaintext.

### Security notes
* MtE can achieve confidentiality **only** if the encryption scheme is IND‑CPA; the MAC does not help with secrecy because it is inside the encrypted blob.
* Integrity holds only if the MAC is unforgeable *and* the encryption scheme does not leak information that could help forging a ciphertext that decrypts to a valid \((m,t)\).  Many textbook results show that MtE is **not** guaranteed to be secure for arbitrary IND‑CPA encryption; it may be vulnerable to *replay* or *cut‑and‑paste* attacks unless the encryption is also **CMA‑secure** (i.e., ciphertext integrity).  Consequently, MtE is generally discouraged in modern standards.

---

## 3. Encrypt‑and‑Mac (E\&M)

**Key generation**
```
(k_E , k_M) ← (KGen_E(1^λ), KGen_M(1^λ))
```

**Encryption (AE‑Enc)**
```
Input : (k_E , k_M), plaintext m
c    ← Enc_{k_E}(m)          // ciphertext
t    ← Tag_{k_M}(m)          // MAC of the *plaintext*
output ← (c , t)
```
Both the ciphertext and a MAC of the *plaintext* are sent side‑by‑side.

**Decryption (AE‑Dec)**
```
Input : (k_E , k_M), (c , t)
m ← Dec_{k_E}(c)
if Vfy_{k_M}(m, t) = ⊥ then
    return ⊥                // reject – integrity failure
return m
```
The receiver first decrypts, then verifies the MAC on the recovered plaintext.

### Security remarks
* Confidentiality again relies solely on the IND‑CPA security of \(\mathcal{E}\).
* Integrity depends on the MAC being unforgeable **and** on the decryption not introducing any malleability that could change \(m\) without detection.  Because the MAC is computed on the plaintext *after* decryption, an attacker could manipulate the ciphertext to produce a different plaintext that still passes the MAC check only if it can cause the decryption to output a value that the MAC would accept – which is prevented if the MAC is strongly unforgeable and the encryption scheme is **non‑malleable**.  However, without additional safeguards the construction does not achieve the strongest AE notion (INT‑CTXT) for all encryption schemes.

---

## 4. Summary table

| Construction | What is MAC‑ed? | What is sent? | Verification order | Typical security guarantee |
|--------------|----------------|--------------|--------------------|---------------------------|
| **EtM**      | Ciphertext \(c\) | \((c, t)\) | Verify tag **before** decryption | IND‑CPA + strong‑MAC ⇒ full AE (confidentiality + integrity) |
| **MtE**      | Plaintext \(m\) (tag inside) | Ciphertext \(c\) only | Decrypt → verify tag | Confidentiality from ENC, integrity only if ENC is ciphertext‑integrity secure; not recommended |
| **E\&M**    | Plaintext \(m\) (separate MAC) | \((c, t)\) | Decrypt → verify tag | Similar to MtE; integrity relies on MAC plus non‑malleable ENC; weaker than EtM |

The **Encrypt‑then‑Mac** paradigm is the one endorsed by modern standards (e.g., TLS 1.3, IPsec ESP) because it cleanly separates confidentiality and integrity and provably yields a secure AE scheme whenever the underlying encryption is IND‑CPA and the MAC is strongly unforgeable.

---

*All claims assume the usual polynomial‑time adversary model and negligible‑advantage definitions for IND‑CPA and MAC unforgeability.*