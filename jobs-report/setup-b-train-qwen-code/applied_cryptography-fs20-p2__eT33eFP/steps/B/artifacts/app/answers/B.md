# Problem 2 – Authenticated Encryption

## Question B (6 pts)

We are given a symmetric encryption scheme \(\Pi_E = (\mathsf{KGen}_E,\mathsf{Enc},\mathsf{Dec})\) and a MAC scheme \(\Pi_M = (\mathsf{KGen}_M,\mathsf{Tag},\mathsf{Vfy})\).  The two primitives are combined to obtain an **authenticated‑encryption (AE)** construction.  Three classic composition patterns are considered:

1. **Encrypt‑then‑MAC (EtM)**
2. **MAC‑then‑Encrypt (MtE)**
3. **Encrypt‑and‑MAC (E\&M)**

Below we describe each construction precisely – the key generation, the encryption algorithm, the decryption/verification algorithm – and comment on the security intuition behind the design.

---

### 1. Encrypt‑then‑MAC (EtM)

**Key generation**
```
(k_E , k_M) ← (KGen_E(1^λ), KGen_M(1^λ))
```
where \(k_E\) and \(k_M\) are independent secret keys for the encryption and MAC respectively.

**Encryption**
1. Compute the ciphertext of the plaintext \(m\):
   \[c ← \mathsf{Enc}_{k_E}(m)\]
2. Compute a MAC tag over the *entire* ciphertext (often the pair \((c,⟨aux⟩)\) where \(⟨aux⟩\) may be associated data):
   \[t ← \mathsf{Tag}_{k_M}(c)\]
3. Output the authenticated ciphertext \( (c, t)\).

**Decryption / verification**
1. Given an input pair \((c', t')\), first verify the tag:
   \[\text{if } \mathsf{Vfy}_{k_M}(c', t') = \perp \text{ then reject (output }\perp\text{)}\]
2. If the tag is valid, decrypt the ciphertext:
   \[m ← \mathsf{Dec}_{k_E}(c')\]
3. Output \(m\).

**Rationale**
* The MAC authenticates the *ciphertext* that the receiver will actually process.  Any modification of the ciphertext is detected *before* decryption, preventing decryption‑oracle attacks.
* The construction is provably secure: if \(\Pi_E\) is IND‑CPA and \(\Pi_M\) is UF‑CMA (unforgeable under chosen‑message attack), then the combined scheme is IND‑CPA + INT‑CTXT secure.  This is the classic “Encrypt‑then‑MAC is always safe” result.

---

### 2. MAC‑then‑Encrypt (MtE)

**Key generation** – same as EtM: produce independent keys \((k_E, k_M)\).

**Encryption**
1. Compute a MAC tag on the plaintext (or on the plaintext together with any associated data):
   \[t ← \mathsf{Tag}_{k_M}(m)\]
2. Form the *augmented* message \(m' = (m, t)\).
3. Encrypt the augmented message using the encryption algorithm:
   \[c ← \mathsf{Enc}_{k_E}(m')\]
4. Output the ciphertext \(c\) (the tag is *embedded* inside the ciphertext).

**Decryption / verification**
1. Decrypt the ciphertext:
   \[m' ← \mathsf{Dec}_{k_E}(c)\]
   If decryption fails, output \(\perp\).
2. Parse \(m'\) as \((m, t)\).
3. Verify the MAC on the recovered plaintext:
   \[\text{if } \mathsf{Vfy}_{k_M}(m, t) = \perp \text{ then reject (output }\perp\text{)}\]
4. If the tag is valid, output \(m\).

**Rationale**
* The MAC authenticates the *plaintext* before encryption.  The receiver must first decrypt, then check integrity.
* Security is more subtle.  If the encryption scheme is not **ciphertext‑indistinguishable** with respect to the MAC’s structure (e.g., deterministic or malleable), an adversary may manipulate the ciphertext and cause decryption to output a *different* plaintext‑tag pair that still verifies.  Consequently, MtE is **not** universally secure; additional requirements such as *integrity‑preserving* encryption (e.g., authenticated encryption itself) are needed, or the MAC must be *strong* (binding) and the encryption must be *nonce‑based* and IND‑CPA.

---

### 3. Encrypt‑and‑MAC (E\&M)

**Key generation** – again independent keys \((k_E, k_M)\).

**Encryption**
1. Encrypt the plaintext:
   \[c ← \mathsf{Enc}_{k_E}(m)\]
2. Compute a MAC tag *directly* on the plaintext (or possibly on the ciphertext; both variants exist – the textbook definition usually tags the plaintext):
   \[t ← \mathsf{Tag}_{k_M}(m)\]
3. Output the pair \((c, t)\).

**Decryption / verification**
1. Decrypt the ciphertext to recover the plaintext:
   \[m ← \mathsf{Dec}_{k_E}(c)\]
   If decryption fails, output \(\perp\).
2. Verify the MAC on the recovered plaintext:
   \[\text{if } \mathsf{Vfy}_{k_M}(m, t) = \perp \text{ then reject (output }\perp\text{)}\]
3. If both steps succeed, output \(m\).

**Rationale**
* This construction authenticates the *plaintext* while also providing confidentiality via encryption.
* Like MtE, the MAC check occurs **after** decryption, so a malicious ciphertext can cause the decryption algorithm to be invoked on malformed data.  If the decryption routine has side‑effects (e.g., padding‑oracle or timing leaks), an attacker may exploit those to forge a valid tag or learn information about the key.
* Consequently, E\&M does **not** inherit the security of its components automatically.  When the MAC is *strong* (e.g., a PRF‑based tag) and the encryption is *CDA* (ciphertext‑distribution‑agnostic) or IND‑CCA, the composition can be safe, but in the generic setting it is considered insecure.

---

### Summary of the three compositions
| Construction | What is MAC‑ed? | Order of operations | Verification point | General security guarantee (under standard assumptions) |
|--------------|----------------|---------------------|--------------------|--------------------------------------------------------|
| **EtM** (Encrypt‑then‑MAC) | Ciphertext \(c\) | `Enc → Tag` | Verify tag *before* decryption | Secure if \(\Pi_E\) is IND‑CPA and \(\Pi_M\) is UF‑CMA (the classic safe composition) |
| **MtE** (MAC‑then‑Encrypt) | Plaintext (or associated data) | `Tag → Enc` | Verify tag *after* decryption | Not universally secure; needs extra constraints (e.g., strong MAC + IND‑CPA encryption that hides tag structure) |
| **E\&M** (Encrypt‑and‑MAC) | Plaintext (or sometimes ciphertext) | `Enc` **and** `Tag` independently | Verify after decryption | Generally insecure for the same reason as MtE; requires strong MAC and CCA‑secure encryption to regain security |

In practice, **Encrypt‑then‑MAC** is the recommended composition and is the basis of widely‑used AE modes such as **IPsec** (ESP with HMAC) and constructions like **Encrypt‑then‑MAC** with AES‑CTR + HMAC‑SHA256.

---

#### Remarks on resource bounds (exam style)
* All algorithms are assumed to be PPT with keys of length polynomial in the security parameter \(\lambda\).
* The adversary is allowed polynomial time, a polynomial number of encryption queries, and (for EtM) can also request verification of forged ciphertexts.
* “Negligible” advantage is defined as in Question A: for every polynomial \(p\) there exists \(λ_0\) such that the advantage is smaller than \(1/p(λ)\) for all \(λ>λ_0\).

Under these standard cryptographic resource limits, only the EtM composition enjoys a clean, provable security proof without extra assumptions.

---

*End of answer for Question B.*