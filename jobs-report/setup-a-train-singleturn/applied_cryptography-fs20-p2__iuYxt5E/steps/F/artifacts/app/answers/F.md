# Question F – Using a Key‑Derivation Function to Fix the EtM Issue  

In the EtM example of part E the same secret key was used both by the CBC‑encryption algorithm and by the CBC‑MAC algorithm.  Because the two primitives share the same key, an adversary can exploit the algebraic relation between encryption and authentication (e.g. by cutting and pasting ciphertext blocks) and break either confidentiality, integrity, or both.  

A standard remedy is to **derive separate, independent keys** for the encryption and for the MAC from a single master secret.  A *Key‑Derivation Function* (KDF) provides exactly this service.

---

## 1. Construction  

Let  

* `K_master ← KGen(1^λ)` be the master secret output by a secure key‑generation algorithm (λ = security parameter).  
* `KDF : {0,1}^* × {0,1}^* → {0,1}^ℓ` be a cryptographic KDF (e.g. HKDF, HMAC‑KDF) that takes a *salt* (or label) and an input key material and outputs an ℓ‑bit key that is computationally indistinguishable from random for any polynomial‑time distinguisher.  

Derive the two operational keys as  

```
K_E  = KDF(K_master, "encryption")
K_M  = KDF(K_master, "mac")
```

The two labels are public, fixed, and distinct; they serve as *domain‑separating* information.  

The EtM scheme then uses  

* `Enc_K_E` (CBC‑encryption with key `K_E`) and  
* `Tag_K_M` (CBC‑MAC with key `K_M`)  

exactly as in the original EtM construction, but the keys are now *independent* random strings from the viewpoint of any adversary.

---

## 2. Why this solves the problem  

### 2.1 Independence of keys  

A secure KDF guarantees that, even given `K_master` and one derived key, the other derived key looks random. Formally, for any PPT distinguisher **D**,

\[
\Big| \Pr[D(K_E,K_M)=1] - \Pr[D(U_\ell ,U_\ell)=1]\Big| \leq \mathrm{negl}(\lambda),
\]

where `U_ℓ` denotes a uniform ℓ‑bit string.  
Consequently the encryption key `K_E` and the MAC key `K_M` are *computationally independent*; knowledge (or manipulation) of one gives no advantage in predicting or influencing the other.

### 2.2 Prevention of cross‑protocol attacks  

All attacks exhibited in part E relied on the adversary being able to treat ciphertext blocks as MAC blocks (or vice‑versa) because they were produced with the same secret.  With independent keys:

* The MAC tag is computed with `K_M`.  Any modification of the ciphertext requires a forgery of the MAC under `K_M`, which is impossible for a UF‑CMA MAC up to negligible probability.
* The ciphertext is decrypted with `K_E`.  Even if the adversary could forge a valid MAC tag, the corresponding plaintext would be encrypted under a *different* key than the one that generated the tag, so the decryption algorithm would reject the ciphertext (the MAC check fails first).

Thus **confidentiality** (IND‑CPA) and **integrity** (INT‑CTXT) are restored to the level guaranteed by the generic EtM proof (see part D).

---

## 3. Security assumptions on the KDF  

To rely on the above reasoning we need two standard assumptions:

1. **Pseudorandomness** – `KDF(K_master, label)` is a pseudorandom function of the label when `K_master` is uniform.  
2. **Domain separation** – distinct, non‑overlapping labels (e.g. `"encryption"` vs `"mac"`) ensure that the outputs are independent even if the same master key is reused.

Both properties hold for widely‑used constructions such as HKDF (based on HMAC) assuming the underlying hash is a PRF.

---

## 4. Summary  

A KDF converts a single master secret into two independent, domain‑separated keys `K_E` and `K_M`.  By feeding these derived keys into the encryption and MAC components of the EtM construction, the adversarial correlations that caused the failure in part E disappear.  The resulting scheme inherits the generic security of EtM: IND‑CPA security follows from the IND‑CPA security of the CBC‑encryption scheme, and INT‑CTXT security follows from the UF‑CMA security of the CBC‑MAC, with the only additional requirement that the KDF be pseudorandom.  Hence a KDF cleanly resolves the key‑reuse issue.
