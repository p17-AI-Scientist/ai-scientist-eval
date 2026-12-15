# Problem 3 – Question A

**Public‑key encryption (PKE) scheme**

A public‑key encryption scheme is a triple of probabilistic polynomial‑time algorithms

```
KGen : 1^λ → (pk, sk)
Enc  : pk × M → C
Dec  : sk × C → M ∪ {⊥}
```

where
- `λ` is the security parameter (e.g., the bit‑length of the RSA modulus);
- `M` denotes the message space (for RSA we usually take `M = ℤ_N` or a subset of it);
- `C` denotes the ciphertext space.

### 1. `KGen` – Key Generation
`KGen` takes the security parameter and outputs a *public key* `pk` and a *secret (private) key* `sk`.  In RSA the algorithm proceeds as follows:
1. Choose two distinct large primes `p` and `q` of length ≈ λ/2 bits.
2. Compute the modulus `N = p·q` and φ(`N`) = `(p‑1)(q‑1)`.
3. Choose an integer `e` such that `1 < e < φ(N)` and `gcd(e, φ(N)) = 1`.
4. Compute the multiplicative inverse `d = e^{‑1} mod φ(N)`.
5. Output `pk = (N, e)` and `sk = (N, d)` (the modulus is part of both keys).
The algorithm is required to be efficiently computable and to produce a pair of keys that are *correctly* related – i.e., they satisfy the RSA relation `e·d ≡ 1 (mod φ(N))`.

### 2. `Enc` – Encryption
`Enc` takes the public key `pk` and a plaintext `m ∈ M` and produces a ciphertext `c ∈ C`.  For RSA the deterministic textbook version is

```
c = m^e mod N.
```
In practice a randomized padding scheme (e.g., OAEP) is first applied to `m` to obtain a padded value `m'` and then `c = (m')^e mod N`.  The randomness of the padding guarantees semantic security; the core mathematical operation is modular exponentiation using the public exponent `e`.

### 3. `Dec` – Decryption
`Dec` receives the secret key `sk` and a ciphertext `c` and returns either the original plaintext or a failure symbol `⊥` (used when the ciphertext is malformed).  For RSA the decryption step is

```
m' = c^d mod N,
```
followed by the inverse of the padding algorithm to recover `m`.  The exponent `d` is the modular inverse of `e` modulo φ(`N`), guaranteeing that the exponentiation undoes the encryption:

```
(m^e)^d ≡ m^{ed} ≡ m^{1+k·φ(N)} ≡ m (mod N)
```
by Euler’s theorem (or the Chinese Remainder Theorem for the two prime factors).

### Correctness of a PKE scheme
A PKE scheme is **correct** if, for every security parameter `λ` and for every message `m` in the message space, the decryption of an encryption of `m` yields `m` with overwhelming probability.  Formally,

```
∀ m ∈ M :   Pr[ Dec(sk, Enc(pk, m)) = m ]  ≥ 1 - negl(λ)
```
where the probability is taken over the randomness of `KGen` and `Enc` (and any padding), and `negl(λ)` denotes a negligible function in the security parameter.  In the RSA setting, correctness follows directly from the mathematical identity `e·d ≡ 1 (mod φ(N))` and the properties of modular exponentiation; the only source of failure could be a malformed ciphertext or a padding error, which the scheme treats as `⊥`.

Thus the three algorithms together provide a mechanism whereby anyone can encrypt under `pk`, but only the holder of `sk` can efficiently recover the original message, and the scheme guarantees that honest encryption/decryption cycles are (essentially) error‑free.
