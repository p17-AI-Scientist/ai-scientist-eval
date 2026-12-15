# Question B – Composition of Encryption and MAC

We are given two primitive families:

- A **symmetric encryption scheme** \(\mathcal{E}= (KGen_E,\;Enc,\;Dec)\)
  - \(KGen_E(1^\lambda) \rightarrow k_E\) generates a secret encryption key.
  - \(Enc_{k_E}(m; r) \rightarrow c\) encrypts a plaintext \(m\) (optionally using randomness \(r\)) producing a ciphertext \(c\).
  - \(Dec_{k_E}(c) \rightarrow m\) or \(\bot\) decrypts, outputting the original message or a failure symbol.
- A **MAC scheme** \(\mathcal{M}= (KGen_M,\;Tag,\;Vfy)\)
  - \(KGen_M(1^\lambda) \rightarrow k_M\) generates a secret MAC key.
  - \(Tag_{k_M}(m) \rightarrow t\) computes a tag (also called a MAC) on a message.
  - \(Vfy_{k_M}(m, t) \rightarrow \text{true/false}\) verifies the tag; it returns *true* iff \(t\) is a valid tag for \(m\) under key \(k_M\).

An authenticated‑encryption (AE) scheme can be obtained by **composing** these two primitives.  Three classic composition patterns are considered:

1. **Encrypt‑then‑MAC (EtM)**
2. **MAC‑then‑Encrypt (MtE)**
3. **Encrypt‑and‑MAC (E&M)**

Below we give a precise description of each construction, the keys used, the format of the resulting ciphertext, and the verification step at decryption.  We also comment on which security properties each composition achieves in the standard model.

---

## 1. Encrypt‑then‑MAC (EtM)

### Construction
1. **Key generation**
   - Run \(k_E \leftarrow KGen_E(1^\lambda)\).
   - Run \(k_M \leftarrow KGen_M(1^\lambda)\).
   - The combined key is \(k = (k_E, k_M)\).
2. **Encryption** on a plaintext \(m\) (optionally with randomness \(r\)):
   - Compute the ciphertext of the encryption primitive:
     \[c \leftarrow Enc_{k_E}(m; r).\]
   - Compute a MAC over the *whole* ciphertext (including any IV/nonce that is part of \(c\)):
     \[t \leftarrow Tag_{k_M}(c).\]
   - Output the authenticated ciphertext \(C = (c, t)\).
3. **Decryption/Verification** on a received pair \((c, t)\):
   - First verify the tag: if \(Vfy_{k_M}(c, t) = \text{false}\) output \(\bot\).
   - Otherwise run the decryption algorithm:
     \[m \leftarrow Dec_{k_E}(c).\]
   - Return \(m\) (or \(\bot\) if decryption fails).

### Diagram
```
Sender:                     Receiver:
   k_E, k_M                     k_E, k_M
   m ──Enc──► c ──Tag──► t      ──Vfy(c,t)?─► Dec(c) ──► m
          │               │
          └─────► (c, t) ◄─────┘
```

### Security remarks
- **Ciphertext integrity:** The MAC is computed *after* encryption, so any alteration of the ciphertext is detected before decryption.  This prevents decryption‑oracle attacks.
- **IND‑CPA:** The underlying encryption scheme is unchanged; if \(Enc\) is IND‑CPA secure, the EtM construction remains IND‑CPA secure.
- **AE security:** It can be proven that if \(Enc\) is IND‑CPA secure and \(Tag\) is a strongly unforgeable MAC, then EtM yields a secure AE scheme (IND‑CPA + INT‑CTXT).  This is the most widely recommended composition.

---

## 2. MAC‑then‑Encrypt (MtE)

### Construction
1. **Key generation** – identical to EtM: obtain \(k_E\) and \(k_M\).
2. **Encryption** on a plaintext \(m\):
   - Compute a MAC on the *plaintext*:
     \[t \leftarrow Tag_{k_M}(m).\]
   - Form the string consisting of the plaintext concatenated with its tag, e.g. \(m\|t\).
   - Encrypt the whole package with the encryption primitive (again possibly using randomness \(r\)):
     \[c \leftarrow Enc_{k_E}(m\|t; r).\]
   - Output the ciphertext \(C = c\) (no separate tag is transmitted).
3. **Decryption/Verification** on received \(c\):
   - Decrypt first:
     \[m\|t \leftarrow Dec_{k_E}(c).\]
   - Split the output into \(m\) and \(t\).
   - Verify the tag: if \(Vfy_{k_M}(m, t) = \text{false}\) output \(\bot\); otherwise output \(m\).

### Diagram
```
Sender:                     Receiver:
   k_E, k_M                     k_E, k_M
   m ──Tag──► t               ──Dec──► (m,t) ──Vfy──► m
   │                               │
   └─────► (m||t) ──Enc──► c ◄─────┘
```

### Security remarks
- The MAC protects the *plaintext* but is hidden inside the encryption envelope.  An attacker who can modify the ciphertext may cause decryption to output a malformed \(m\|t\) that fails verification; however, the decryption algorithm is executed **before** integrity checking.
- This ordering can lead to **decryption‑oracle attacks** when the encryption scheme is malleable (e.g., CBC without integrity checks).  An adversary may manipulate \(c\) to influence the decrypted \(m\) and learn information about the MAC verification outcome.
- The construction is **secure** only when the encryption scheme is **CCA‑secure** (or at least provides ciphertext integrity).  If \(Enc\) already provides authenticity (e.g., an authenticated encryption primitive), then MtE reduces to a redundant wrapper.

---

## 3. Encrypt‑and‑MAC (E&M)

### Construction
1. **Key generation** – same as above, yielding independent keys \(k_E\) and \(k_M\).
2. **Encryption** on a plaintext \(m\):
   - Encrypt the message:
     \[c \leftarrow Enc_{k_E}(m; r).\]
   - Independently compute a MAC **over the original plaintext** (or optionally over the ciphertext – the two common variants are distinguished below):
     - *Variant A (MAC on plaintext):* \(t \leftarrow Tag_{k_M}(m)\).
     - *Variant B (MAC on ciphertext):* \(t \leftarrow Tag_{k_M}(c)\).
   - Output the pair \(C = (c, t)\).
3. **Decryption/Verification** on received \((c, t)\):
   - First **verify** the tag according to the chosen variant:
     - If the tag was over the plaintext, the receiver must first decrypt to obtain \(m\) before checking: \(Vfy_{k_M}(m, t)\).
     - If the tag was over the ciphertext, the receiver can verify before decryption: \(Vfy_{k_M}(c, t)\).
   - If verification fails, output \(\bot\).  Otherwise, decrypt (if not already done) and output \(m\).

### Diagram (MAC‑on‑ciphertext variant, which is the most common E&M)
```
Sender:                     Receiver:
   k_E, k_M                     k_E, k_M
   m ──Enc──► c               ──Vfy(c,t)?─► Dec(c) ──► m
   │                           │
   └─────► Tag(c) ──► t ◄─────┘
   Output (c, t)
```

### Security remarks
- **Variant A (MAC on plaintext)** suffers from the same weakness as MtE: decryption is performed before integrity verification, opening the construction to chosen‑ciphertext attacks unless the encryption scheme already provides integrity.
- **Variant B (MAC on ciphertext)** is essentially identical to **Encrypt‑then‑MAC**; the only difference is that the MAC is computed *in parallel* with encryption rather than sequentially.  Since the MAC does not depend on any data produced after the ciphertext, the security proof is the same as EtM.
- When the MAC is over the ciphertext, the construction enjoys the same strong security guarantees as EtM (assuming a strongly unforgeable MAC).  When the MAC is over the plaintext, it is insecure under generic assumptions.

---

## Summary of the three composition methods
| Method | Order of operations | What is MACed? | Verification point | Typical security guarantee |
|--------|--------------------|----------------|--------------------|----------------------------|
| **EtM** (Encrypt‑then‑MAC) | `Enc` → `Tag` | Ciphertext (including IV/nonce) | Before decryption (verify MAC first) | Secure if Enc is IND‑CPA and MAC is strongly unforgeable; yields IND‑CPA + INT‑CTXT → AE security |
| **MtE** (MAC‑then‑Encrypt) | `Tag` → `Enc` | Plaintext (or plaintext‖tag) | After decryption (verify MAC on recovered data) | Secure only if the encryption scheme already provides ciphertext integrity (e.g., CCA‑secure).  Otherwise vulnerable to CCA attacks |
| **E&M** (Encrypt‑and‑MAC) | `Enc` **and** `Tag` (parallel) | Either ciphertext (common) **or** plaintext (variant) | Either before decryption (ciphertext‑MAC) or after (plaintext‑MAC) | Ciphertext‑MAC variant = EtM; plaintext‑MAC variant inherits MtE’s weakness |

Thus, the academically endorsed way to obtain a provably secure AE scheme from a generic IND‑CPA encryption primitive and a secure MAC is the **Encrypt‑then‑MAC** composition.
