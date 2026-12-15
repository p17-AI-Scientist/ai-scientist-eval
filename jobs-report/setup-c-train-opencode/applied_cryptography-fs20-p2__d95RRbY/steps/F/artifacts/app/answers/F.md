# Problem 2 – Question F (2 points)

## Using a KDF to fix the key‑reuse flaw in EtM
The EtM example in Question E fails because the **same secret key** is used for both CBC‑encryption and CBC‑MAC.  The tag is merely another encryption of the ciphertext, so an adversary can recover the plaintext and forge ciphertexts.

A **Key‑Derivation Function (KDF)** removes this coupling by expanding a single master secret into *independent* sub‑keys for the two primitives.

### Construction
1. **Master secret** – Let a fresh master key \(K_{\text{master}}\) be generated (e.g., by \(\mathsf{KGen}\) of the overall protocol).
2. **Derive sub‑keys** using a pseudorandom KDF (e.g., HKDF‑SHA256) with domain‑separation strings:
   \[ (K_E, K_M) \leftarrow \text{KDF}(K_{\text{master}}, \text{"enc"}, \text{"mac"}) .\]
   The two outputs are computationally independent even though they stem from the same master secret.
3. **EtM encryption** with the derived keys:
   * Choose a fresh random IV for CBC encryption.
   * Compute ciphertext \(C \gets \mathsf{Enc}_{K_E}^{\text{CBC}}(IV, M)\).
   * Compute the MAC tag over the *ciphertext (including IV)*: \(T \gets \mathsf{Tag}_{K_M}^{\text{CBC‑MAC}}(IV \| C)\).
   * Output \((IV, C, T)\).
4. **Decryption** verifies the tag with \(K_M\) before decrypting with \(K_E\).

### Why this solves the problem
* **Confidentiality** – The tag is now computed with a key \(K_M\) that is *independent* of the encryption key \(K_E\).  The tag no longer reveals any reversible function of the ciphertext, so the IND‑CPA reduction to the underlying CBC encryption holds.
* **Integrity** – Any successful forgery would require a fresh valid tag on a new ciphertext, which is exactly a forgery against the MAC keyed with \(K_M\).  By the EUF‑CMA security of the MAC, the adversary’s advantage is negligible.

Thus, a KDF enforces the **key‑independence assumption** required for the generic security proof of EtM, preventing the attacks demonstrated in Question E.