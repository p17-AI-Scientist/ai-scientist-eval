# Problem 3 – Question A (4 points)

### Public‑key encryption (PKE) scheme
A public‑key encryption scheme is a triple of probabilistic polynomial‑time algorithms

```
KGen   : 1^λ → (pk, sk)
Enc    : pk × 𝔐 → 𝔠
Dec    : sk × 𝔠 → 𝔐 ∪ {⊥}
```
where:
- **λ** is the security parameter (determines key size).
- **𝔐** is the message space (typically binary strings of length ≤ ℓ(λ)).
- **𝔠** is the ciphertext space.
- **pk** is the public verification key, published and used by anyone who wishes to encrypt.
- **sk** is the secret decryption key, kept private by the owner of the key pair.

#### 1. `KGen` – Key Generation
`KGen(1^λ)` randomly samples the underlying hardness parameters (e.g., two large primes *p* and *q* for RSA), computes the public parameters from them, and outputs a pair `(pk, sk)`. The algorithm must run in time polynomial in λ and produce keys that are distributed according to the prescribed key‑generation distribution.

#### 2. `Enc` – Encryption
`Enc(pk, m)` takes a public key `pk` and a plaintext `m ∈ 𝔐` and returns a ciphertext `c ∈ 𝔠`.  In RSA the canonical construction is `c = m^e mod n`, where `e` is part of `pk` and `n = p·q`.  The algorithm may be deterministic (as in textbook RSA) or randomized (as in OAEP) – the randomness is part of the algorithm’s definition and must be efficiently sam‑plable.

#### 3. `Dec` – Decryption
`Dec(sk, c)` takes the secret key `sk` and a ciphertext `c` and outputs either the original message `m` or a special failure symbol `⊥` (indicating an invalid ciphertext).  For RSA the basic decryption is `m = c^d mod n`, where `d` is the private exponent derived from `sk`.

### Correctness of a PKE scheme
A PKE scheme is **correct** if for every security parameter λ, for every key pair `(pk, sk)` produced by `KGen(1^λ)`, and for every message `m ∈ 𝔐`, the decryption of an encryption of `m` yields `m` with overwhelming probability.  Formally:

```
Pr[ Dec(sk, Enc(pk, m)) = m ] ≥ 1 - negl(λ)   
```
where the probability is taken over the randomness of `KGen`, any randomness used by `Enc`, and any randomness used by `Dec` (if applicable).  `negl(λ)` denotes a negligible function in λ, i.e., a function that grows slower than the inverse of any polynomial.

In deterministic textbook RSA the equality holds with probability 1, whereas in a randomized padding scheme such as RSA‑OAEP the equality holds except for a negligible failure probability coming from the padding’s internal randomness.

Thus, correctness guarantees that honest participants—who follow the algorithms as specified—always recover the original plaintext after a single encrypt‑then‑decrypt operation.
