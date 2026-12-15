# Problem 2 – Question F (Using a KDF to Fix Key‑Reuse in EtM)

In the EtM construction of Question E the same secret key \(k\) was used for both CBC‑encryption and CBC‑MAC.  This caused a deterministic relationship \(t = \operatorname{Enc}_k(c)\) that enabled the attacks.

## Remedy: derive *independent* sub‑keys from a master secret
1. **Master key generation**
   - Run the original key‑generation algorithm once to obtain a master secret \(K \in \{0,1\}^\ell\).
2. **Key‑derivation function (KDF)**
   - Choose a cryptographically strong KDF, e.g. HKDF‑SHA‑256 or a PRF‑based KDF.
   - Derive two separate keys
     \[k_E = \text{KDF}(K,\text{"enc"}),\qquad k_M = \text{KDF}(K,\text{"mac"}).\]
   - The domain‑separation strings ("enc", "mac") guarantee that even if the KDF is a PRF, the outputs are *independent* pseudorandom values.
3. **Use in EtM**
   - The encryption component receives \(k_E\) and the MAC component receives \(k_M\).
   - The rest of the EtM algorithm is unchanged.

## Why this prevents the attacks
* **No deterministic link between ciphertext and tag** – The tag is computed as \(t = \mathsf{Tag}_{k_M}(c)\).  Since \(k_M\) is independent of \(k_E\), the tag is no longer the encryption of the ciphertext under the same key.  An adversary who sees \((c,t)\) cannot recover \(c\) from \(t\) nor predict the tag for a new ciphertext without breaking the MAC.
* **Confidentiality** – The IND‑CPA proof of EtM only needs IND‑CPA security of the encryption scheme, which still holds for \(k_E\).  The KDF does not weaken the encryption key; it merely replaces a random key with a pseudorandom one, which is indistinguishable to any PPT adversary assuming the KDF is a PRF.
* **Integrity** – The INT‑CTXT proof of EtM only needs strong EUF‑CMA security of the MAC.  Because \(k_M\) is a fresh pseudorandom key, the MAC remains EUF‑CMA secure.  The forgery reduction no longer collapses, as the adversary cannot obtain a MAC tag on a *ciphertext* without knowing \(k_M\).
* **Domain separation** – By feeding distinct labels to the KDF we avoid accidental collisions of derived keys even if the KDF output length exceeds the key length required by the underlying primitives.

## Practical considerations
* The KDF should be **collision‑resistant** and **pseudorandom** (e.g., HKDF with a cryptographic hash).  Security proofs of HKDF show that the derived keys are computationally indistinguishable from uniform random strings, provided the underlying hash behaves like a PRF.
* The master key \(K\) must be kept secret; the KDF itself is public.
* The derivation can be performed once during a session setup, after which the two sub‑keys are used exactly as in the standard EtM construction.

In summary, a KDF cleanly separates the encryption and MAC keys, eliminating the algebraic link that made the key‑reuse EtM scheme vulnerable.  With independent keys the generic security proof for EtM (IND‑CPA + strong MAC) applies, restoring both confidentiality and integrity.
