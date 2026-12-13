# Problem 2 – Question F (2 points)

## Using a Key‑Derivation Function (KDF) to fix the key‑reuse problem in EtM

In the EtM example of part E the *same* secret value `K` was used both for CBC‑mode encryption and for CBC‑MAC.  Because the MAC is computed on the **ciphertext**, the tag became a deterministic function of `K` and the IV.  This algebraic relation made it possible to (i) distinguish messages (breaking IND‑CPA) and (ii) forge a fresh ciphertext‑tag pair (breaking INT‑CTXT).

A **Key‑Derivation Function** `KDF : {0,1}^* × {0,1}^ℓ → {0,1}^b` takes a master secret (or password) and a *label* (or context string) and expands it into independent, pseudorandom sub‑keys of length `b`.

### Construction with a KDF
1. **Master secret generation**
   ```
   K_master ← KGen_master(1^λ)   // a uniformly random λ‑bit value
   ```
2. **Derive two independent keys**
   ```
   K_E ← KDF(K_master, "enc")   // key for CBC encryption
   K_M ← KDF(K_master, "mac")   // key for CBC‑MAC
   ```
   The labels `"enc"` and `"mac"` must be distinct and public.  By the PRF property of a secure KDF, the two derived keys are computationally indistinguishable from independent random keys, even though they originate from the same master secret.
3. **Run EtM with the derived keys**
   * Encryption uses `K_E` as the block‑cipher key.
   * The MAC uses `K_M` as its block‑cipher key.
   The rest of the EtM protocol stays unchanged.

### Why this solves the attacks from part E
* **No algebraic link** – The tag is now `t = Tag_{K_M}(c)`.  Because `K_M` is (computationally) independent of `K_E`, the tag reveals essentially no information about the ciphertext `c` besides what a MAC normally leaks (which is negligible under SUF‑CMA).  Consequently the adversary cannot compute a distinguishing function of the IV that depends on both keys.
* **Integrity restored** – To forge a fresh pair `(c',t')` the adversary would need to produce a valid tag under `K_M` on a ciphertext it never saw.  Since `K_M` is a strongly‑unforgeable MAC key, this reduces directly to the SUF‑CMA security of the MAC; the reduction in part D now works because the MAC key is not revealed through the encryption algorithm.
* **Confidentiality restored** – The ciphertext is now generated with `K_E` alone.  The MAC tag, being independent, does not help the adversary learn anything about the plaintext.  The IND‑CPA reduction of part D therefore applies unchanged, giving only negligible advantage.

### Formal security assumption for the KDF
We require the KDF to be a **pseudorandom function** (PRF) when its first argument is secret:


\[
\forall \text{PPT }\mathcal{D}:\quad\big|\Pr[\mathcal{D}^{KDF(K_{\text{master}},\cdot)}=1] - \Pr[\mathcal{D}^{\text{Rand}}=1]\big| \le \text{negl}(\lambda).
\]
Under this assumption the derived keys are indistinguishable from uniform random keys, and the generic security proof for EtM (parts C–D) goes through.

### Summary
*Generate a master secret once, feed it into a PRF‑style KDF with two distinct labels, and use the resulting sub‑keys for encryption and MAC respectively.*  This eliminates the dangerous key‑reuse that broke confidentiality and integrity in the CBC‑CBC‑MAC example, thereby restoring the generic AE security of the EtM construction.