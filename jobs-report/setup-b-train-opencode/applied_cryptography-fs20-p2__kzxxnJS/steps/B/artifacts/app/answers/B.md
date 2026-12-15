# Problem 2 – Question B (Authenticated‑Encryption Composition)

We are given a symmetric encryption scheme \(\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})\) and a message‑authentication‑code (MAC) scheme \(\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})\).  For a security parameter \(\lambda\) the two generators output keys \(k_E \gets \mathsf{KGen}_E(\lambda)\) and \(k_M \gets \mathsf{KGen}_M(\lambda)\).  The three standard ways to combine them into an **authenticated‑encryption (AE)** construction are:

---

## 1. Encrypt‑then‑MAC (EtM)

### Construction
*Key generation*:  run both generators and keep the pair \((k_E,k_M)\).

*Encryption* on a plaintext \(m\):
1. Compute the ciphertext of the encryption scheme
   \[c \gets \mathsf{Enc}_{k_E}(m).\]
2. Compute a MAC on the *ciphertext* (and optionally on associated data \(ad\))
   \[t \gets \mathsf{Tag}_{k_M}(c).\]
3. Output the authenticated ciphertext \(\langle c, t \rangle\).

*Decryption* on an authenticated ciphertext \((c,t)\):
1. Verify the MAC first:
   \[\text{if } \mathsf{Vfy}_{k_M}(c,t) = \bot \text{ then output } \bot.\]
2. If verification succeeds, decrypt the ciphertext:
   \[m \gets \mathsf{Dec}_{k_E}(c).\]
3. Output \(m\).

### Reasoning
The MAC protects the *ciphertext*; any alteration of \(c\) is detected before the decryption algorithm is ever invoked.  This order prevents decryption‑oracle attacks (e.g., padding‑oracle attacks) because a malformed ciphertext is rejected without decryption.  Formal proofs show that if \(\Pi_E\) is IND‑CPA secure and \(\Pi_M\) is a strongly‑unforgeable MAC, then the EtM construction is AE‑secure.

---

## 2. MAC‑then‑Encrypt (MtE)

### Construction
*Key generation*: same as EtM.

*Encryption* on a plaintext \(m\):
1. Compute a MAC on the plaintext (or on \((m,ad)\))
   \[t \gets \mathsf{Tag}_{k_M}(m).\]
2. Form the *authenticated* message \(m' \gets \langle m, t \rangle\).
3. Encrypt the whole authenticated message:
   \[c \gets \mathsf{Enc}_{k_E}(m').\]
4. Output the ciphertext \(c\) (the MAC tag is hidden inside the encryption).

*Decryption* on a ciphertext \(c\):
1. Decrypt first:
   \[\langle m, t \rangle \gets \mathsf{Dec}_{k_E}(c).\]
   If decryption fails (outputs \(\bot\)) abort.
2. Verify the MAC on the recovered plaintext:
   \[\text{if } \mathsf{Vfy}_{k_M}(m,t) = \bot \text{ then output } \bot.\]
3. Output \(m\).

### Reasoning
The MAC tag is *encrypted* together with the message, so an adversary cannot see or modify the tag without also modifying the ciphertext.  However, a security reduction requires stronger assumptions: the encryption must be **cipher‑text integrity** capable (e.g., IND‑CCA) in addition to IND‑CPA, because an attacker could otherwise manipulate the ciphertext and cause decryption to output a bogus plaintext that may still cause the MAC verification to succeed on a suitably crafted input.  Consequently, MtE does **not** automatically yield AE security from IND‑CPA + a standard MAC; a stronger encryption guarantee is needed.

---

## 3. Encrypt‑and‑MAC (E&M) – parallel composition

### Construction
*Key generation*: as above.

*Encryption* on a plaintext \(m\):
1. Compute the ciphertext of the encryption scheme
   \[c \gets \mathsf{Enc}_{k_E}(m).\]
2. Compute a MAC on the *plaintext* (or on associated data) independently:
   \[t \gets \mathsf{Tag}_{k_M}(m).\]
3. Output the pair \((c,t)\).

*Decryption* on \((c,t)\):
1. Decrypt the ciphertext:
   \[m \gets \mathsf{Dec}_{k_E}(c).\]
   If decryption fails output \(\bot\).
2. Verify the MAC on the recovered plaintext:
   \[\text{if } \mathsf{Vfy}_{k_M}(m,t) = \bot \text{ then output } \bot.\]
3. Output \(m\).

### Reasoning
Both encryption and authentication are performed independently on the *same* plaintext.  This construction suffers from the same weakness as MtE: a ciphertext‑only attacker can first modify \(c\) (which may be undetectable until decryption) and then rely on the separately computed MAC to detect the change *after* decryption.  To achieve AE security we again require the encryption to provide ciphertext‑integrity (IND‑CCA) or we must hash the ciphertext before MACing it, which essentially reduces the construction back to EtM.

---

## Summary of the three compositions
| Construction | What is MAC‑ed? | Verification order | Security guarantee under minimal assumptions |
|--------------|----------------|--------------------|--------------------------------------------|
| **EtM** (Encrypt‑then‑MAC) | Ciphertext \(c\) (or \(c\Vert ad\)) | Verify MAC **before** decryption | IND‑CPA of \(\Pi_E\) + strongly‑unforgeable MAC of \(\Pi_M\) ⇒ AE‑secure |
| **MtE** (MAC‑then‑Encrypt) | Plaintext \(m\) (or \(m\Vert ad\)) | Decrypt **first**, then verify MAC | Requires IND‑CCA (or ciphertext‑integrity) of \(\Pi_E\) + MAC; IND‑CPA alone is insufficient |
| **E&M** (Encrypt‑and‑MAC) | Plaintext \(m\) (MAC) and ciphertext \(c\) (encryption) computed independently | Decrypt first, then verify MAC | Same requirement as MtE; without ciphertext‑integrity the construction is not AE‑secure |

Thus, **Encrypt‑then‑MAC** is the preferred generic composition because it yields authenticated encryption from the weakest natural assumptions on the underlying primitives.
