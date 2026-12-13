# Problem 3 – Question A

**Public‑key encryption (PKE) scheme**

A public‑key encryption scheme is defined by a triple of probabilistic polynomial‑time algorithms

```
KGen   : 1^λ → (pk, sk)
Enc    : pk × M → C
Dec    : sk × C → M ∪ {⊥}
```

where `λ` is the security parameter, `M` is the message space, and `C` is the ciphertext space.

### 1. Key‑generation algorithm  `KGen`
*Input*: a security parameter `λ` (usually given as a unary string `1^λ`).
*Output*: a **public key** `pk` and a corresponding **secret (private) key** `sk`.

`KGen` samples the necessary mathematical objects (e.g., two large primes `p` and `q` for RSA, computes `n = p·q`, a public exponent `e`, and a private exponent `d`) and finally returns the pair `(pk, sk)`.  The public key is distributed openly, while the secret key must be kept confidential by the key owner.

### 2. Encryption algorithm  `Enc`
*Input*: a public key `pk` and a plaintext message `m ∈ M`.
*Output*: a ciphertext `c ∈ C`.

`Enc` uses the public key to transform the plaintext into ciphertext.  For RSA the operation is

```
c = m^e mod n
```

where `e` and `n` are components of `pk`.  The algorithm may be randomized (e.g., OAEP padding) to achieve semantic security, but the essential property is that anyone possessing `pk` can compute a valid ciphertext from any message.

### 3. Decryption algorithm  `Dec`
*Input*: a secret key `sk` and a ciphertext `c ∈ C`.
*Output*: the original plaintext `m` (or a failure symbol `⊥` if `c` is malformed).

`Dec` uses the secret information to invert the encryption transformation.  For RSA the decryption is

```
m = c^d mod n
```

where `d` is the private exponent held in `sk`.  If the ciphertext does not correspond to a correctly padded value, a well‑designed scheme returns `⊥` rather than leaking information.

### Correctness of a PKE scheme
Correctness is the guarantee that encryption followed by decryption recovers the original message with (overwhelming) probability.  Formally, for every security parameter `λ`, for every pair `(pk, sk)` output by `KGen(1^λ)`, and for every message `m ∈ M`:

```
Pr[ Dec(sk, Enc(pk, m)) = m ] ≥ 1 - negl(λ)
```

where the probability is taken over the randomness of `KGen` and `Enc`, and `negl(λ)` denotes a negligible function in `λ`.  In words, an honest user who encrypts a message using the public key and then decrypts the resulting ciphertext with the matching secret key will obtain the original message, except with a probability that is insignificant for any feasible attacker.

---

*The answer above follows the typical textbook definition of RSA‑style public‑key encryption and explicitly states the role of each algorithm together with the formal correctness condition.*