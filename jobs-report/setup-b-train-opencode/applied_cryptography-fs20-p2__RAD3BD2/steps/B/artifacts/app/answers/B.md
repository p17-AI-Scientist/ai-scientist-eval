# Problem 2 – Authenticated Encryption

## Question B – Three generic composition methods (6 points)

We are given two independent primitive families:
- A **symmetric‑encryption** scheme \(\Pi_E = (\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\).
- A **message‑authentication‑code** (MAC) scheme \(\Pi_M = (\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\).
Both are assumed to be **PPT‑secure**: \(\mathsf{Enc}\) is IND‑CPA secure and \(\mathsf{Tag}\)/\(\mathsf{Vfy}\) satisfy strong unforgeability (SUF‑CMA).

A generic composition aims to obtain an **authenticated‑encryption** (AE) scheme \(\Pi = (\mathsf{KeyGen},\mathsf{Enc}^\*,\mathsf{Dec}^\*)\) that provides both confidentiality (IND‑CPA) and integrity (INT‑CTXT).  Three canonical ways are:

---
### 1. Encrypt‑then‑MAC (EtM)

```
Key generation:    k_E ← KGen_E() ,   k_M ← KGen_M()
                k ← (k_E , k_M)

Encryption (m, ad):
    c ← Enc_{k_E}(ad , m)          // ciphertext (may include IV/nonce)
    t ← Tag_{k_M}(c)               // MAC is computed over the *ciphertext*
    output (c , t)

Decryption (c , t):
    if Vfy_{k_M}(c , t) = ⊥ then return ⊥   // reject immediately
    m ← Dec_{k_E}(c)                // only after MAC acceptance
    return m
```

**Rationale.**  The MAC protects the *entire ciphertext* (including any nonce/IV and optional associated data).  Because the MAC verification is performed **before** decryption, any tampered ciphertext is rejected without invoking the decryption algorithm, preventing decryption‑related side‑channel attacks.  Under the standard assumptions (IND‑CPA encryption + SUF‑CMA MAC), EtM provably yields an AE scheme: confidentiality follows from the IND‑CPA security of \(\Pi_E\) (the MAC does not reveal information about the plaintext) and integrity follows from the unforgeability of the MAC: a successful ciphertext forgery would imply a MAC forgery.

---
### 2. MAC‑then‑Encrypt (MtE)

```
Key generation:    k_E ← KGen_E() ,   k_M ← KGen_M()
                k ← (k_E , k_M)

Encryption (m, ad):
    t ← Tag_{k_M}(m)               // MAC on the *plaintext*
    c ← Enc_{k_E}(ad , (m , t))    // encrypt both message and tag together
    output c

Decryption (c):
    (m , t) ← Dec_{k_E}(c)
    if Vfy_{k_M}(m , t) = ⊥ then return ⊥
    return m
```

**Rationale.**  The MAC is computed over the plaintext, then the pair \((m,t)\) is encrypted.  The receiver first decrypts, then verifies the MAC.  Confidentiality still follows from the IND‑CPA security of \(\Pi_E\).  Integrity, however, is more delicate: a ciphertext forgery that results in a valid \((m',t')\) could be interpreted as a MAC forgery *after* decryption.  The security proof usually requires the encryption scheme to be **authenticated** (i.e. already IND‑CCA) or at least to be *injective* and to provide ciphertext integrity on its own.  In the vanilla setting where \(\Pi_E\) is only IND‑CPA, MtE does **not** automatically give INT‑CTXT security; a counterexample is the classic CBC‑mode encryption without integrity checks, which can be manipulated to cause valid‑looking ciphertexts after decryption.

---
### 3. Encrypt‑and‑MAC (E&M) – parallel composition

```
Key generation:    k_E ← KGen_E() ,   k_M ← KGen_M()
                k ← (k_E , k_M)

Encryption (m, ad):
    c ← Enc_{k_E}(ad , m)          // ciphertext
    t ← Tag_{k_M}(m)               // MAC of the *plaintext*
    output (c , t)

Decryption (c , t):
    m ← Dec_{k_E}(c)
    if Vfy_{k_M}(m , t) = ⊥ then return ⊥
    return m
```

**Rationale.**  The encryption and MAC are performed **independently** on the same plaintext.  The ciphertext and the tag are transmitted together.  Confidentiality again follows from IND‑CPA encryption.  Integrity, however, reduces to the unforgeability of the MAC *and* to the fact that the adversary cannot obtain a valid tag for a plaintext it has not previously seen.  Since the MAC is computed on the cleartext (which the adversary never learns unless it can decrypt), a forgery would require producing a tag for a new plaintext, which is prevented by the MAC’s SUF‑CMA property.  Nevertheless, the scheme suffers from the same weakness as MtE regarding **malleability** of the encryption: an attacker could modify the ciphertext to obtain a different plaintext that still passes MAC verification if the MAC key is independent and the attacker cannot compute a new tag.  In practice, E&M is rarely used because the tag does not protect the ciphertext itself; an active attacker can still cause decryption of malformed ciphertexts before the MAC check.

---
### Summary of the three constructions
| Construction | What is MACed? | Verification order | Security guarantees (under standard assumptions) |
|--------------|----------------|--------------------|---------------------------------------------------|
| **EtM**      | Ciphertext \(c\) (including nonce/IV) | Verify MAC **before** decryption | Provides both IND‑CPA and INT‑CTXT ⇒ full AE security |
| **MtE**      | Plaintext \(m\) (tag is encrypted) | Decrypt **then** verify MAC | Confidentiality holds; integrity only if the encryption scheme already provides ciphertext integrity (e.g. IND‑CCA) |
| **E&M**      | Plaintext \(m\) (independent tag) | Decrypt, then verify MAC | Confidentiality holds; integrity relies solely on MAC unforgeability, but the construction is vulnerable to decryption‑side attacks and is not recommended |

All three constructions are *generic* – they treat the encryption and MAC as black‑boxes.  The widely‑accepted best practice in modern cryptography is **Encrypt‑then‑MAC**, because its security proof is the simplest and it does not require any additional property of the encryption primitive beyond IND‑CPA.
