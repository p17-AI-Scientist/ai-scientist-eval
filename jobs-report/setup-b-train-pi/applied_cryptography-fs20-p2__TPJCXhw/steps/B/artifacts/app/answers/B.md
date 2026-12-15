# Problem 2 – Authenticated Encryption

## Question B – Three generic compositions (6 points)

Let
* \(\mathsf{KGen}_E\) generate an encryption key \(k_E\).
* \(\mathsf{Enc}_{k_E}(m)\) be a probabilistic symmetric encryption algorithm producing a ciphertext \(c\) (often written \(c = \mathsf{Enc}_{k_E}(m; r)\) where \(r\) is the randomness).
* \(\mathsf{Dec}_{k_E}(c)\) be the corresponding deterministic decryption algorithm, outputting either a plaintext \(m\) or the special symbol \(\perp\) (reject).

Similarly, let
* \(\mathsf{KGen}_M\) generate a MAC key \(k_M\).
* \(\mathsf{Tag}_{k_M}(m)\) produce an authentication tag \(\tau\).
* \(\mathsf{Vfy}_{k_M}(m,\tau)\) return \(\mathsf{true}\) if \(\tau\) is a valid tag for \(m\) under \(k_M\), otherwise \(\mathsf{false}\).

A **generic composition** builds an authenticated‑encryption (AE) scheme \(\Pi = (\mathsf{KeyGen},\mathsf{Enc},\mathsf{Dec})\) from the two primitives.  The three classic ways are:

---
### 1. Encrypt‑then‑Mac (EtM)

```
Key generation:
    (k_E, k_M) ← (KGen_E(), KGen_M())
Encryption of m:
    c   ← Enc_{k_E}(m)                // ciphertext (may already contain IV/nonce)
    τ   ← Tag_{k_M}(c)                // MAC on the *ciphertext* only
    output (c, τ)
Decryption of (c, τ):
    if Vfy_{k_M}(c, τ) = false then return ⊥   // reject before decryption
    m   ← Dec_{k_E}(c)
    return m
```
*The tag protects the integrity of the ciphertext; the ciphertext is authenticated **before** any decryption is attempted.*

**Security intuition.**
* Confidentiality follows from the IND‑CPA security of the encryption scheme because the MAC does not reveal information about \(m\).
* Integrity follows from the unforgeability of the MAC: any adversary that creates a fresh pair \((c',τ')\) that passes verification must have forged a valid tag on a previously unseen ciphertext, which is negligible for a secure MAC.

This composition is provably secure (if both components are secure) and is the one recommended in most standards (e.g., IPsec ESP, TLS‑AEAD constructions that internally use EtM).

---
### 2. Mac‑then‑Encrypt (MtE)

```
Key generation:
    (k_E, k_M) ← (KGen_E(), KGen_M())
Encryption of m:
    τ   ← Tag_{k_M}(m)                // MAC on the *plaintext*
    m'  ← m || τ                     // concatenate plaintext and tag
    c   ← Enc_{k_E}(m')               // encrypt the whole package
    output c
Decryption of c:
    m' ← Dec_{k_E}(c)
    if m' = ⊥ then return ⊥
    split m' into (m, τ)                // deterministic split (e.g., fixed‑length tag)
    if Vfy_{k_M}(m, τ) = false then return ⊥
    return m
```
*The MAC is computed on the plaintext, then both the message and the tag are encrypted together.*

**Security intuition.**
* Confidentiality is again provided by the encryption algorithm.
* Integrity now relies on the fact that an adversary must produce a ciphertext that decrypts to a valid tag‑plaintext pair.  This is more subtle because the MAC is hidden inside the encryption.  If the encryption scheme is not **strongly** unforgeable (e.g., it leaks whether a decryption succeeded), an attacker might be able to mount a *decryption‑oracle* attack and recover information that helps forge a new ciphertext.  Consequently, MtE is secure only under stronger assumptions (e.g., ciphertexts are *non‑malleable* or the MAC is *strongly unforgeable*).  Many textbook proofs treat MtE as insecure for generic primitives.

---
### 3. Encrypt‑and‑Mac (E&M)

```
Key generation:
    (k_E, k_M) ← (KGen_E(), KGen_M())
Encryption of m:
    c   ← Enc_{k_E}(m)                // ciphertext
    τ   ← Tag_{k_M}(m)                // MAC on the *plaintext*
    output (c, τ)
Decryption of (c, τ):
    m ← Dec_{k_E}(c)
    if m = ⊥ then return ⊥
    if Vfy_{k_M}(m, τ) = false then return ⊥
    return m
```
*The message is encrypted **and** a separate MAC of the plaintext is sent alongside the ciphertext.*

**Security intuition.**
* Confidentiality is given by the encryption component.
* Integrity depends on the MAC, but the MAC is computed on the plaintext **before** the ciphertext is verified.  An adversary could modify the ciphertext, cause decryption to output a different plaintext \(m'\), and then the verification of the original tag \(τ\) will fail, causing the receiver to reject.  However, the receiver still performs decryption on unauthenticated ciphertext, which may lead to side‑channel leakage (e.g., padding‑oracle attacks).  Therefore, E&M does **not** achieve the standard INT‑CTXT guarantee unless additional precautions (such as constant‑time decryption) are taken.  It is generally considered the weakest of the three generic compositions.

---
### Summary comparison
| Composition | Tag location | Verification order | Typical security guarantee |
|--------------|-------------|--------------------|----------------------------|
| **EtM**      | on ciphertext \(c\) | Verify MAC *before* decryption | IND‑CPA + INT‑CTXT (provably secure) |
| **MtE**      | on plaintext \(m\)   | Decrypt then verify MAC | Secure only if encryption is strongly non‑malleable and MAC is strongly unforgeable |
| **E&M**      | on plaintext \(m\)   | Decrypt then verify MAC (independently) | Confidentiality holds, but integrity is weaker; vulnerable to decryption‑oracle attacks |

In practice, **Encrypt‑then‑Mac** is the recommended and most widely deployed method for constructing an authenticated‑encryption scheme from separate encryption and MAC primitives.
