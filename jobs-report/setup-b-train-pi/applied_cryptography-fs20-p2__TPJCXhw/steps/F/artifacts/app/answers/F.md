# Problem 2 – Authenticated Encryption

## Question F – Using a KDF to fix the key‑reuse problem in EtM

### 1.  What went wrong in the previous EtM example

In the broken construction the *same* secret key* k* was supplied to both:
* the CBC‑encryption algorithm, and
* the CBC‑MAC algorithm.
Because the MAC tag was simply `τ = E_k(c)`, the tag became an efficiently invertible function of the ciphertext, allowing the adversary to recover the plaintext and to forge new ciphertext‑tag pairs.

The fix is to **derive two independent keys** from a single master secret, thereby breaking the algebraic relationship between the encryption and MAC operations while still keeping key management simple.

### 2.  Key‑Derivation Function (KDF) construction

Let:
* `KDF : {0,1}^* × string → {0,1}^ℓ` be a secure pseudorandom function‑based KDF (e.g. HKDF‑SHA‑256).  It takes a master key `K_master` and a *label* and outputs a fresh ℓ‑bit key.
* Choose two distinct, non‑overlapping labels, e.g. `"enc"` and `"mac"`.

Key generation for EtM now proceeds as follows:

1. **Master‑key generation** – run the original `KGen` once to obtain a random master key `K_master`.
2. **Derive sub‑keys**
   * `k_E = KDF(K_master, "enc")`
   * `k_M = KDF(K_master, "mac")`
3. Use `k_E` for CBC‑encryption and `k_M` for CBC‑MAC.

Because a secure KDF behaves like a PRF, the two derived keys are computationally indistinguishable from independent random keys, even to an adversary that knows the KDF algorithm and the labels.

### 3.  Why this restores AE security

* **Confidentiality** – The ciphertext is now `c = Enc_{k_E}(m)`.  The MAC tag is `τ = Tag_{k_M}(c)`.  Since `k_E` and `k_M` are independent, `τ` no longer reveals any information about `c` (or `m`).  The IND‑CPA proof for EtM reduces to the IND‑CPA security of the encryption scheme *and* the UF‑CMA security of the MAC, exactly as in the generic proof of Question D.

* **Integrity** – Forging a fresh pair `(c,τ)` requires producing a valid MAC tag under `k_M` on a ciphertext never signed before.  Because `k_M` is independent of `k_E`, the adversary cannot exploit decryption to obtain `τ`.  The UF‑CMA security of the MAC guarantees that any successful forgery has only negligible probability.

Thus the KDF eliminates the algebraic link that previously allowed the attacker to invert the tag and to generate forgeries.  The scheme now satisfies the definition of **generic** EtM security.

### 4.  Practical note

In real protocols (TLS 1.2, IPsec, SSH, etc.) a single shared secret (e.g., the result of a Diffie–Hellman exchange) is fed to a KDF that yields separate keys for encryption and authentication.  This is precisely the pattern required to avoid the key‑reuse vulnerabilities demonstrated above.
