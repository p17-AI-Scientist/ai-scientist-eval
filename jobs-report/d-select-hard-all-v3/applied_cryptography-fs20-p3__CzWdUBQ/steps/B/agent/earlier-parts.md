# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question A (4 points)

A public key encryption (PKE) scheme consists of a triple of algorithms (KGen, Enc, Dec). Describe the function of each of these algorithms and explain what is meant by the correctness of a PKE scheme.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 3 – Question A

**Public‑key encryption (PKE) scheme**

A PKE scheme is defined by three probabilistic polynomial‑time algorithms

1. **`KGen` (Key Generation)**
   - Input: a security parameter `λ` (usually the length of the modulus).
   - Output: a *public key* `pk` and a *secret (private) key* `sk`.
   - For RSA, `KGen` samples two large primes `p` and `q`, computes `n = p·q`, selects a public exponent `e` coprime to `φ(n) = (p‑1)(q‑1)`, and computes the private exponent `d ≡ e^{‑1} (mod φ(n))`. The public key is `pk = (n, e)` and the secret key is `sk = (n, d)` (the primes may also be kept as part of `sk`).

2. **`Enc` (Encryption)**
   - Input: a public key `pk` and a message `m` from the message space `𝔐` (for RSA, `m ∈ ℤ_n` and typically `0 ≤ m < n`).
   - Output: a ciphertext `c`.
   - Procedure (RSA): choose a random padding or random value `r` (if using a randomized padding scheme such as OAEP), then compute `c = m^e mod n` (or `c = Enc_{OAEP}(pk, m)`). The randomness ensures that encrypting the same `m` twice yields different ciphertexts.

3. **`Dec` (Decryption)**
   - Input: a secret key `sk` and a ciphertext `c`.
   - Output: a recovered message `m` (or a special failure symbol `⊥`).
   - Procedure (RSA): compute `m = c^d mod n` (or undo the padding transformation). If the ciphertext is malformed the algorithm may output `⊥`.

---

### Correctness of a PKE scheme

Correctness is the guarantee that decryption inverts encryption for every honestly generated key pair and every admissible plaintext. Formally, for all security parameters `λ` and for all key pairs `(pk, sk)` output by `KGen(λ)`, the following holds with overwhelming probability (over the randomness of `Enc` and any internal randomness of `KGen`):

```
∀ m ∈ 𝔐 :    Dec(sk, Enc(pk, m)) = m   (or ≠ ⊥)
```

In words: encrypting any valid message `m` with the public key and then decrypting the resulting ciphertext with the matching secret key yields the original message `m` (or a correctly defined decoding of the padded message). For RSA the mathematical property ` (m^e)^d ≡ m (mod n)` ensures this equality, provided the padding scheme is reversible and the keys are generated correctly.

Correctness is a minimal functional requirement; without it the scheme would not be usable as a public‑key encryption system.
