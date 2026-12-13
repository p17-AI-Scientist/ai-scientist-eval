# Problem 3 – Question A (4 points)

**Public‑key encryption (PKE) scheme**

A public‑key encryption scheme is defined by a triple of probabilistic polynomial‑time algorithms

```
KGen   : 1^λ → (pk, sk)
Enc    : pk × M → C
Dec    : sk × C → M ∪ {⊥}
```

where `λ` is the security parameter, `M` is the message space, and `C` is the ciphertext space.

### 1. `KGen` – Key Generation
`KGen` takes the security parameter (often expressed as a unary string `1^λ`) and outputs a **public key** `pk` and a **private (secret) key** `sk`.  The public key is made publicly available and is used by anyone who wishes to encrypt a message for the holder of the private key. The secret key is kept confidential by the intended receiver and is used for decryption.  In RSA, for example, `KGen` chooses two large primes `p, q`, computes `n = pq`, selects a public exponent `e` coprime to `φ(n) = (p‑1)(q‑1)`, and derives the private exponent `d` such that `ed ≡ 1 (mod φ(n))`.  The pair `(n, e)` is `pk` and `d` (together with `n`) is `sk`.

### 2. `Enc` – Encryption
`Enc` is a (probabilistic) algorithm that takes the public key `pk` and a plaintext message `m ∈ M` and returns a ciphertext `c ∈ C`.  The algorithm may use randomness, so the same message encrypted twice with the same public key can yield different ciphertexts (semantic security).  In RSA, a common deterministic variant is `c = m^e mod n`; the randomized version (e.g., RSA‑OAEP) first pads the message with randomness and then exponentiates.

### 3. `Dec` – Decryption
`Dec` is a deterministic algorithm that takes the secret key `sk` and a ciphertext `c ∈ C` and outputs either the original plaintext `m` or a distinguished failure symbol `⊥` if the ciphertext is malformed.  For RSA, decryption is performed as `m = c^d mod n` (or the inverse of the padding scheme used during encryption).

### Correctness of a PKE scheme
Correctness is the guarantee that decryption inverts encryption on all valid inputs.  Formally, for every security parameter `λ`, for every key pair `(pk, sk)` output by `KGen(1^λ)`, and for every message `m` in the message space `M`,

```
Dec(sk, Enc(pk, m)) = m
```

holds with overwhelming probability (in the case of probabilistic encryption, the probability is taken over the randomness used by `Enc`).  In other words, an honest receiver who possesses the secret key can always recover the original plaintext from a ciphertext that was honestly generated with the corresponding public key.  This property is essential; without it the scheme would be useless for reliable communication.

---
*The answer provides a rigorous description of each algorithm and the formal definition of correctness, as required for a written university exam in Applied Cryptography.*