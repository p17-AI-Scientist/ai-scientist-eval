# Question F – Using a KDF to avoid key‑reuse problems in EtM

In the EtM example of Question E the same secret key \(k\) was used for both the CBC‑mode encryption and the CBC‑MAC.  This caused two fatal flaws:
* the MAC tag is exactly the encryption of the ciphertext block (\(t=E_k(c)\)), leaking the ciphertext and breaking confidentiality; and
* the algebraic relation enables trivial forgeries, breaking integrity.

The standard remedy is **key separation**: the two primitives must operate under independent keys.  A **Key Derivation Function (KDF)** provides a clean way to obtain such independent keys from a single master secret while preserving the overall security proof structure.

---

## 1.  What a KDF does
A KDF is a deterministic, public‑parameterised algorithm
\[\mathsf{KDF}: \{0,1\}^\lambda \times \text{info} \rightarrow \{0,1\}^{\ell}\]
that takes a high‑entropy master key \(K\) (often the output of a key‑exchange or PRNG) and a *label* (or context string) \(\text{info}\) and expands it into a pseudorandom sub‑key of the desired length \(\ell\).  Security requirements are:
* **Pseudorandomness**: for a uniformly random master key, each derived sub‑key is computationally indistinguishable from a uniform string of the same length.
* **Domain separation**: different labels produce independent sub‑keys even when the same master key is used.
Typical constructions are HKDF, HMAC‑based KDFs, or KDFs built from a PRF.

---

## 2.  Applying a KDF to the EtM construction

1. **Master key generation** – Run a secure key‑generation algorithm (e.g., a PRNG) to obtain a master secret \(K\) of length \(\lambda\).
2. **Derive encryption key** – Compute
   \[k_E = \mathsf{KDF}(K, \text{"Enc"}) .\]
   The label "Enc" ensures the output is used only for encryption.
3. **Derive MAC key** – Compute
   \[k_M = \mathsf{KDF}(K, \text{"Mac"}) .\]
   The label "Mac" guarantees independence from \(k_E\).
4. **Proceed with EtM** – Use \(k_E\) for the CBC‑mode encryption and \(k_M\) for the CBC‑MAC exactly as in the standard EtM construction.

Because the KDF is a PRF, the pair \((k_E,k_M)\) is computationally indistinguishable from two independent random keys.  Consequently the attacks that relied on the equality \(k_E = k_M\) no longer apply:
* The MAC tag becomes \(t = E_{k_M}(c)\); without knowledge of \(k_M\) the adversary cannot invert the tag to recover \(c\).
* The ciphertext and tag are now *independent* random variables conditioned on the plaintext, so the ciphertext does not leak any information about the plaintext (confidentiality is preserved).
* To forge a valid tag the adversary would need to produce \(t' = E_{k_M}(c')\) for a new \(c'\) without any queries to the MAC oracle on \(c'\); this reduces to forging a tag for a UF‑CMA MAC, which is assumed hard.

---

## 3.  Formal security argument sketch
Assume:
* the KDF is a **secure PRF**; therefore any PPT distinguisher that can tell apart \((k_E,k_M)\) derived from the same master key from independent random keys has only negligible advantage.
* the underlying encryption scheme is IND‑CPA and the MAC is strongly UF‑CMA.

Given an adversary \(\mathcal{A}\) against the EtM scheme that *reuses* a key, we can construct a distinguisher \(\mathcal{D}\) that breaks the PRF property of the KDF:
1. \(\mathcal{D}\) receives a challenge sub‑key \(k^*\) that is either the output of the KDF on a random master key (real world) or a uniform random string (ideal world).
2. \(\mathcal{D}\) sets \(k_E = k^*\) and samples an independent random \(k_M\) (or vice‑versa) and runs the EtM experiment for \(\mathcal{A}\).
3. If \(\mathcal{A}\) succeeds with non‑negligible advantage, \(\mathcal{D}\) can distinguish the two worlds, contradicting the PRF security of the KDF.
Hence any advantage \(\mathcal{A}\) can obtain in the *real* KDF‑derived scheme must be negligible, proving that the KDF‑based EtM provides generic AE security.

---

## 4.  Practical considerations
* The KDF should **include protocol identifiers** (e.g., session ID, algorithm names) in the \(\text{info}\) string to achieve *domain separation* across different uses of the same master secret.
* The derived keys should be of the appropriate length for the block cipher (e.g., 128‑ or 256‑bit keys) and for the MAC (same length as the block cipher key if CBC‑MAC is used).
* Using a standardised KDF (HKDF‑SHA256, PBKDF2, Argon2, etc.) ensures well‑studied security proofs and implementation safety.

---

## 5.  Conclusion
A **Key Derivation Function** solves the key‑reuse problem by turning a single high‑entropy master secret into two *independent* sub‑keys, one for encryption and one for MAC.  With independent keys, the EtM construction regains its generic security guarantees: confidentiality follows from the IND‑CPA security of the encryption scheme, and integrity follows from the UF‑CMA security of the MAC.  Thus a KDF is the standard cryptographic tool for achieving safe key separation in authenticated‑encryption compositions.
