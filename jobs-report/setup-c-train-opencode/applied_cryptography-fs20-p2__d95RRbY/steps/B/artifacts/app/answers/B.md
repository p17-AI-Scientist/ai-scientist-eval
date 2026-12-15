# Problem 2 – Question B (6 points)

## Overview
We are given a symmetric encryption scheme
\[\Pi_E = (\mathsf{KGen}_E,\,\mathsf{Enc},\,\mathsf{Dec})\]
and a MAC scheme
\[\Pi_M = (\mathsf{KGen}_M,\,\mathsf{Tag},\,\mathsf{Vfy})\].
Both algorithms are deterministic for a fixed key and randomness (encryption may be probabilistic).  An **authenticated‑encryption (AE) construction** is obtained by combining the two primitives.  Three classic composition patterns are considered:

1. **Encrypt‑then‑MAC (EtM)**
2. **MAC‑then‑Encrypt (MtE)**
3. **Encrypt‑and‑MAC (E&M)**

Below each option is described in terms of the derived algorithms \(\mathsf{KeyGen},\,\mathsf{AEEnc},\,\mathsf{AEDec}\).  We also comment on the security intuition and typical caveats.
---
## 1. Encrypt‑then‑MAC (EtM)
### Construction
* **Key generation**
  \[ (K_E, K_M) \leftarrow (\mathsf{KGen}_E(1^\lambda),\;\mathsf{KGen}_M(1^\lambda)). \]
  Two independent keys are generated – one for encryption, one for the MAC.

* **Encryption (AEEnc)**
  1. Compute the ciphertext of the plaintext (and optional associated data \(AD\))
     \[ C \leftarrow \mathsf{Enc}_{K_E}(AD, M). \]
  2. Compute a MAC tag over the *complete* ciphertext (including any header, IV, or nonce that the encryption algorithm outputs).  The tag is computed on the raw byte string that will be transmitted.
     \[ T \leftarrow \mathsf{Tag}_{K_M}(C). \]
  3. Output the pair \( (C, T) \).

* **Decryption (AEDec)**
  1. Receive a pair \( (C', T') \).
  2. Verify the MAC first:
     \[ \text{if } \neg\mathsf{Vfy}_{K_M}(C', T') \text{ then output } \bot. \]
  3. If verification succeeds, decrypt the ciphertext:
     \[ M' \leftarrow \mathsf{Dec}_{K_E}(AD, C'). \]
  4. Output \(M'\).

### Security intuition
* The MAC authenticates **exactly the ciphertext that will be processed** by the decryption algorithm, so any modification is detected *before* decryption.  This prevents decryption‑oracles from being abused (e.g., padding‑oracle attacks).
* The composition is provably secure: if \(\Pi_E\) is IND‑CPA and \(\Pi_M\) is EUF‑CMA, then the combined scheme achieves IND‑CPA + INT‑CTXT, i.e., full AE security.
---
## 2. MAC‑then‑Encrypt (MtE)
### Construction
* **Key generation** – same as EtM: independent keys \((K_E, K_M)\).

* **Encryption (AEEnc)**
  1. Compute a MAC tag on the *plaintext* (and associated data) first:
     \[ T \leftarrow \mathsf{Tag}_{K_M}(M). \]
  2. Form a concatenated string of the plaintext and its tag, e.g. \(M\|T\).
  3. Encrypt the whole thing using the encryption algorithm:
     \[ C \leftarrow \mathsf{Enc}_{K_E}(AD, M\|T). \]
  4. Output the ciphertext \(C\) only.

* **Decryption (AEDec)**
  1. Decrypt the ciphertext:
     \[ (M', T') \leftarrow \mathsf{Dec}_{K_E}(AD, C). \]
  2. Verify the MAC on the recovered plaintext:
     \[ \text{if } \neg\mathsf{Vfy}_{K_M}(M', T') \text{ then output } \bot. \]
  3. Otherwise output \(M'\).

### Security notes
* The tag is protected by encryption, so an eavesdropper cannot see it.  However, **integrity is checked only after decryption**, which can be dangerous if the decryption algorithm leaks side‑channel information (e.g., padding errors) before the tag is verified.
* Provable security of MtE requires stronger assumptions (e.g., the encryption scheme must be *CMA‑secure* or provide indistinguishability under chosen‑ciphertext attacks).  In practice, MtE is generally discouraged.
---
## 3. Encrypt‑and‑MAC (E&M)
### Construction
* **Key generation** – again independent keys \((K_E, K_M)\).

* **Encryption (AEEnc)**
  1. Encrypt the plaintext (and associated data):
     \[ C \leftarrow \mathsf{Enc}_{K_E}(AD, M). \]
  2. Independently compute a MAC over the *plaintext* (or over the ciphertext; both variants exist, but the classical definition uses the plaintext):
     \[ T \leftarrow \mathsf{Tag}_{K_M}(M). \]
  3. Output the pair \( (C, T) \).

* **Decryption (AEDec)**
  1. Receive \( (C', T') \).
  2. Decrypt the ciphertext first:
     \[ M' \leftarrow \mathsf{Dec}_{K_E}(AD, C'). \]
  2. Verify the MAC on the recovered plaintext:
     \[ \text{if } \neg\mathsf{Vfy}_{K_M}(M', T') \text{ then output } \bot. \]
  3. If the MAC verifies, output \(M'\).

### Security remarks
* Because the MAC is computed on the plaintext **outside** the encryption envelope, the tag is transmitted in the clear.  An attacker can see the tag and may use it to mount *chosen‑message* forgery attacks if the MAC is not EUF‑CMA.
* The order of operations (decrypt then verify) suffers the same decryption‑before‑verification issue as MtE.  Therefore E&M is typically considered the weakest of the three compositions and is rarely used in modern protocols.
---
## Summary table
| Composition | What is MAC’ed? | Order of processing at receiver | Typical security posture |
|-------------|----------------|--------------------------------|--------------------------|
| **EtM** (Encrypt‑then‑MAC) | Ciphertext (including any nonce/IV) | Verify MAC → Decrypt | Provably secure when Enc is IND‑CPA and MAC is EUF‑CMA |
| **MtE** (MAC‑then‑Encrypt) | Plaintext (tag included) before encryption | Decrypt → Verify MAC | Secure only if Encryption is CCA‑secure; vulnerable to padding‑oracle attacks otherwise |
| **E&M** (Encrypt‑and‑MAC)   | Plaintext (tag in clear) | Decrypt → Verify MAC | Generally insecure; tag visible and verification after decryption |

The three constructions illustrate how the *placement* of the MAC relative to encryption dramatically influences the resulting security guarantees.  In practice, **Encrypt‑then‑MAC** is the recommended method for building an authenticated‑encryption scheme from separate encryption and MAC primitives. 
