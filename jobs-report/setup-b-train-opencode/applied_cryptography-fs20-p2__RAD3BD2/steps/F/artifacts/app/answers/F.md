# Problem 2 – Authenticated Encryption

## Question F – Using a KDF to repair the EtM key‑reuse problem (2 points)

When the same secret key \(k\) is used for both the CBC‑encryption and the CBC‑MAC, the EtM construction collapses: the MAC becomes a deterministic function of the ciphertext and the attacker can mount the attacks described in Question E.  The remedy is to **derive two independent sub‑keys** from a single master key using a **Key‑Derivation Function (KDF)**.

### KDF‑based EtM construction
1. **Key generation**
   - Sample a master key \(K\) from a secure source (e.g. 256‑bit random string).
   - Compute two separate keys with a cryptographic KDF (e.g. HKDF‑SHA256):
     \[k_E = \mathrm{KDF}(K,\text{"enc"}),\qquad k_M = \mathrm{KDF}(K,\text{"mac"}).\]
     The domain‑separation strings ("enc", "mac") guarantee that the outputs are indistinguishable from random and **independent** even though they originate from the same master secret.
2. **Encryption**
   - Compute the ciphertext \(c \gets \mathsf{Enc}_{k_E}(m)\) (CBC with a fresh random IV).
   - Compute the MAC tag \(t \gets \mathsf{Tag}_{k_M}(c)\).
   - Output \((c,t)\).
3. **Decryption**
   - Verify \(\mathsf{Vfy}_{k_M}(c,t)\); if it fails, return \(\bot\).
   - Otherwise return \(\mathsf{Dec}_{k_E}(c)\).

### Why this fixes the problems
- **Preventing deterministic encryption:** The encryption key \(k_E\) is unrelated to the MAC key \(k_M\); using a fresh random IV for CBC ensures IND‑CPA confidentiality, removing the deterministic‑encryption attack.
- **Binding tag to ciphertext:** Because the MAC is computed with a *different* key, the tag no longer equals a simple encryption of the ciphertext.  An adversary that manipulates the ciphertext cannot produce a valid tag without breaking the SUF‑CMA security of the MAC (which is assumed hard).
- **Key separation:** The KDF guarantees *computational indistinguishability* of \(k_E\) and \(k_M\) from random independent keys, even to an adversary that knows the KDF algorithm.  Hence the reductions in the generic EtM security proof (Question D) apply unchanged.

Thus a KDF provides a clean, provably secure way to obtain two independent keys from one master secret, eliminating the key‑reuse vulnerabilities demonstrated in the CBC‑encryption/CBC‑MAC example.
