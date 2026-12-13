# Problem 2 – Question F

**Using a Key Derivation Function (KDF) to avoid the key‑reuse flaw in the EtM example**

---

### Background of the flaw
In the EtM construction of Question E the *same* secret key \(k\) was used for:
1. CBC‑mode encryption (with a fixed IV) and
2. CBC‑MAC on the ciphertext.
Because the MAC input is the ciphertext and the same key is used, the tag becomes a deterministic, invertible function of the plaintext.  This coupling enables the confidentiality and integrity attacks described in that example.

### Goal of a KDF
A **Key Derivation Function** \(\mathsf{KDF}\) takes a *master secret* \(K_{\text{master}}\) (which may be a shared secret, a password, or a high‑entropy random value) and expands it into several *independent* sub‑keys:
\[
K_{E},\;K_{M} \;:=\; \mathsf{KDF}(K_{\text{master}},\;\text{"enc"},\;\text{"mac"}) .
\]
The KDF is designed to be a **pseudorandom function** (PRF) or a **cryptographic hash‑based extractor**, so that the outputs are computationally indistinguishable from uniform random strings even when the same master key is reused for many derivations.

### How the KDF solves the problem
1. **Domain separation** – By feeding a different *label* (e.g., the strings "enc" and "mac") into the KDF, we ensure that the two derived keys are *cryptographically independent* even though they originate from the same master secret.  Formally, if \(\mathsf{KDF}\) is a PRF, then for any PPT distinguisher \(\mathcal{D}\):
   \[\big|\Pr[\mathcal{D}(K_{E},K_{M})=1] - \Pr[\mathcal{D}(U_{\ell_E},U_{\ell_M})=1]\big| \le \text{negl}(\lambda),\]
   where \(U_{\ell}\) denotes a uniform \(\ell\)-bit string.
2. **Elimination of key reuse** – The encryption algorithm now receives \(K_{E}\) and the MAC receives \(K_{M}\).  The MAC is computed on the ciphertext *using a key that is independent* of the encryption key, breaking the algebraic relationship that allowed the tag to be expressed solely as a function of the plaintext.
3. **Preservation of security proofs** – The generic EtM security proof assumes *independent* keys.  By deriving independent keys with a secure KDF, the assumptions of the proof are satisfied, and the composed scheme regains its IND‑CPA confidentiality and INT‑CTXT integrity guarantees.

### Concrete construction (example)
Assume we have a PRF‑based KDF such as HKDF (RFC 5869) built from HMAC‑SHA‑256.
```
master = random 256‑bit value
K_E = HKDF(master, info="AE‑enc",   length=256)
K_M = HKDF(master, info="AE‑mac",   length=256)
```
* The `info` parameter plays the role of the label that achieves domain separation.
* Each derived key is used in the standard EtM construction (CBC‑encrypt with random IV, CBC‑MAC on the ciphertext).
* Because HKDF outputs pseudorandom keys under the hardness of the underlying hash, an adversary that sees many ciphertext‑tag pairs cannot relate \(K_E\) and \(K_M\) nor recover the master secret.

### Security argument (sketch)
* Let \(\mathcal{A}\) be an adversary against the EtM scheme that uses the derived keys.
* We construct a reduction \(\mathcal{R}\) that, given access to a PRF challenge \(F\), simulates the KDF by answering:
  * \(K_E = F(\text{"enc"} \,||\, \text{nonce})\)
  * \(K_M = F(\text{"mac"} \,||\, \text{nonce})\)
* If \(F\) is a true random function, the derived keys are independent and the EtM scheme is secure by the generic proof.
* If \(F\) is the underlying PRF, any distinguisher that breaks AE security would also distinguish \(F\) from random, contradicting the PRF security assumption.
* Hence, under the PRF (or HKDF) security of the KDF, the EtM construction with derived keys is secure.

---

## 6. Summary
* The key‑reuse flaw in the EtM example stems from using a single secret for both encryption and MAC.
* A **cryptographically secure KDF** expands a master secret into two *independent* sub‑keys, one for encryption \(K_E\) and one for MAC \(K_M\), typically using domain‑separating labels.
* This restores the independence required by the generic EtM security proof, eliminating the attacks that exploited the deterministic relationship between ciphertext and tag.
* Consequently, the EtM construction becomes a provably secure Authenticated Encryption scheme when the KDF is modeled as a PRF/secure extractor.

---

*End of answer.*