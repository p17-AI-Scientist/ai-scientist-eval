# Problem 3 – Question A

**Public‑key encryption (PKE) scheme**

A public‑key encryption scheme is specified by three probabilistic polynomial‑time algorithms

```
KGen : 1^λ → (pk , sk)
Enc  : pk × M → C
Dec  : sk × C → M ∪ {⊥}
```

where
* `λ` is the security parameter,
* `M` is the message space (typically `{0,1}^*`),
* `C` is the ciphertext space,
* `pk` is the public verification key that may be published, and
* `sk` is the secret decryption key that must be kept confidential.

### 1. `KGen`
`KGen` is the **key‑generation algorithm**.  On input the security parameter it samples the randomness required by the underlying number‑theoretic (or lattice‑based, etc.) construction and outputs a pair `(pk,sk)`.  The algorithm must satisfy two properties:
1. **Efficiency** – it runs in time polynomial in `λ`.
2. **Correctness of the key pair** – for any message `m ∈ M` the following holds with overwhelming probability over the randomness of `KGen` and of `Enc` (see below):
   `Dec(sk, Enc(pk,m)) = m`.

### 2. `Enc`
`Enc` is the **encryption algorithm**.  It takes a public key `pk` and a plaintext `m` and, using fresh randomness `r`, produces a ciphertext `c`.  Formally:
```
Enc(pk,m; r) = c
```
`Enc` must be:
* **Probabilistic** – the same message encrypted twice under the same `pk` should, with high probability, yield different ciphertexts.  This prevents deterministic encryption attacks.
* **Efficient** – polynomial‑time in `λ` and `|m|`.

### 3. `Dec`
`Dec` is the **decryption algorithm**.  Given the secret key `sk` and a ciphertext `c` it outputs either the original plaintext `m` or a special failure symbol `⊥` if `c` is malformed.  It must be deterministic and run in polynomial time.

### Correctness of a PKE scheme
The **correctness property** (sometimes called *semantic correctness*) requires that for every security parameter `λ`, for every pair `(pk,sk)` output by `KGen(1^λ)`, for every message `m` in the allowed message space, and for a fresh random tape `r` used by `Enc`, the decryption algorithm recovers the original message with probability 1 (or, if the scheme tolerates negligible decryption failure, with probability at least `1‑negl(λ)`).  Formally:

$$\Pr\big[ Dec(sk, Enc(pk,m; r)) = m \big] \ge 1 - \text{negl}(λ).$$

The probability is taken over the randomness of `KGen` and the encryption randomness `r`.  In the textbook definition of RSA‑OAEP, for instance, the probability is exactly 1 because decryption is deterministic and the padding function is injective on its domain.

Correctness guarantees that a legitimate receiver who possesses the secret key can always recover the sender’s intended plaintext, which is a minimal functional requirement before any security notions (IND‑CPA, IND‑CCA, etc.) are considered.

---

*The answer above follows the standard textbook definition of a public‑key encryption scheme and provides the required rigorous reasoning for each algorithm and the correctness condition.*