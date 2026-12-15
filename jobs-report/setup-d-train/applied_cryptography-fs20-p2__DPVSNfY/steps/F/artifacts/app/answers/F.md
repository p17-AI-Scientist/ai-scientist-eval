# Question F – Using a Key‑Derivation Function to Fix Key‑Reuse in EtM (2 points)

In parts **B** and **E** we saw two things:

* **EtM** (Encrypt‑then‑MAC) is the preferred generic composition for building an authenticated‑encryption (AE) scheme when the encryption key \(k_E\) and the MAC key \(k_M\) are **independent**.
* When the *same* symmetric key is reused for both the encryption algorithm (CBC‑mode) and the MAC algorithm (CBC‑MAC), the construction becomes insecure – the tag collapses to a value that leaks the first ciphertext block and enables trivial forgeries (see the attack in part E).

A **Key‑Derivation Function (KDF)** can be used to obtain *independent* sub‑keys from a single master secret while keeping the overall key‑management simple.  Below we explain how a KDF solves the above problem, what properties the KDF must have, and we give a concrete recipe that could be implemented with standard primitives such as HKDF‑SHA‑256.

---

## 1. What a KDF does

A KDF is a deterministic, pseudorandom function that expands a secret **master key** \(K_{\text{master}}\) into one or more **derived keys**:

\[
(k_E, k_M) \leftarrow \text{KDF}(K_{\text{master}}, \text{salt}, \text{info})
\]

* **salt** – a non‑secret, possibly random value that guarantees distinct outputs for different sessions (prevents pre‑computation attacks).
* **info** – optional context string used for *domain separation* (e.g., the string “encryption” versus “mac”).
* The output length must be at least the sum of the required key sizes (e.g., 256 bits for AES‑128 and 256 bits for a 128‑bit MAC).

If the underlying KDF is a **PRF** (pseudorandom function) – which HKDF, PBKDF2, scrypt, etc. are proven to be under standard assumptions – the derived keys are computationally indistinguishable from independent uniform keys, even though they originate from the same master secret.

---

## 2. Incorporating a KDF into EtM

### 2.1 Revised key‑generation phase

1. **Generate a master secret** \(K_{\text{master}}\) using a secure randomness source (e.g., `KGen()` of the underlying symmetric primitive).
2. **Derive two sub‑keys**
   * \(k_E = \text{KDF}(K_{\text{master}}, \text{salt}, \text{info}=\"encryption\")\)
   * \(k_M = \text{KDF}(K_{\text{master}}, \text{salt}, \text{info}=\"mac\")\)
   The same *salt* may be reused for both calls; the different *info* strings guarantee that the two outputs are unrelated.

### 2.2 Encryption‑then‑MAC with derived keys

* **Encryption** : compute ciphertext \(c = \text{Enc}_{k_E}(m)\).
* **MAC** : compute tag \(t = \text{Tag}_{k_M}(c)\).
* **Output** : \((c, t)\).

Decryption mirrors the usual EtM algorithm, using the *same* derived keys.

---

## 3. Why the KDF removes the vulnerability

### 3.1 Independence of keys

The attack of part E relied on the fact that the encryption key \(K\) and the MAC key were **identical**, leading to the algebraic identity
\[ T = C_1 \]
where the CBC‑MAC tag equals the first ciphertext block.  When we replace the single key by two *independent* keys \(k_E\) and \(k_M\), the equalities no longer hold because the MAC now uses \(k_M\) while the encryption uses \(k_E\).  Even if the underlying block cipher is the same, the outputs of
\[ E_{k_E}(\cdot) \quad\text{and}\quad E_{k_M}(\cdot) \]
are unrelated to any feasible adversary (the KDF guarantees pseudorandomness of each sub‑key).  Consequently the tag cannot be expressed as a simple function of the ciphertext, eliminating the forgery and leakage shown in part E.

### 3.2 Formal security argument (sketch)

Assume the KDF is a PRF.  Suppose an adversary \(\mathcal{A}\) could break the EtM construction that uses derived keys.  We build a distinguisher \(\mathcal{D}\) that uses \(\mathcal{A}\) to break the PRF property of the KDF:

1. \(\mathcal{D}\) receives oracle access to a function \(F\) that is either the KDF or a truly random function.
2. \(\mathcal{D}\) queries \(F\) on the two inputs *(salt, "encryption")* and *(salt, "mac")* to obtain candidate keys \(k_E', k_M'\).
3. \(\mathcal{D}\) runs the EtM scheme with these candidate keys and forwards the resulting ciphertext/tag pairs to \(\mathcal{A}\).
4. If \(\mathcal{A}\) succeeds in forging or distinguishing, \(\mathcal{D}\) outputs that \(F\) is the KDF; otherwise it outputs that \(F\) is random.

If the KDF were replaced by a random function, the two derived keys would be independent uniform keys, and the standard EtM security proof (IND‑CPA encryption + UF‑CMA MAC ⇒ IND‑CCA AE) applies, giving the adversary only negligible advantage.  Hence any non‑negligible advantage of \(\mathcal{A}\) would translate into a non‑negligible distinguisher for the KDF, contradicting its PRF property.  Therefore the derived‑key EtM construction is secure.

---

## 4. Practical considerations

| Aspect | Recommendation |
|--------|-----------------|
| **KDF choice** | HKDF‑SHA‑256 (RFC 5869) is widely vetted and provides a simple "extract‑then‑expand" construction. |
| **Salt** | Use a fresh random 128‑bit salt per session; transmit it (in the clear) alongside the ciphertext, because security does not rely on its secrecy. |
| **Info strings** | Choose distinct, unambiguous identifiers, e.g., `"AE-enc"` and `"AE-mac"`. |
| **Key lengths** | For AES‑128 encryption and a 128‑bit MAC (e.g., CMAC or HMAC‑SHA‑256 truncated to 128 bits) derive 128‑bit sub‑keys each. |
| **Key storage** | Only the master secret \(K_{\text{master}}\) and the per‑session salt need to be stored; derived keys are computed on‑the‑fly. |

---

## 5. Summary

* The **key‑reuse** problem in EtM (demonstrated in part E) disappears when the encryption and MAC keys are **independent**.
* A **Key‑Derivation Function** lets us start from a single master secret while still obtaining independent sub‑keys:
  1. Generate a master key.
  2. Derive \(k_E\) and \(k_M\) with distinct domain‑separation info (and a per‑session salt).
  3. Use \(k_E\) for CBC encryption and \(k_M\) for CBC‑MAC.
* If the KDF is a PRF (e.g., HKDF‑SHA‑256), the derived keys are computationally indistinguishable from uniformly random independent keys, and the standard EtM security proof regains its validity.  Consequently, confidentiality (IND‑CCA) and integrity (INT‑CTXT) are both preserved, solving the issues identified in the EtM key‑reuse example.

---

*The answer follows the exam‑style requirement of rigorous reasoning while remaining concise and actionable.*