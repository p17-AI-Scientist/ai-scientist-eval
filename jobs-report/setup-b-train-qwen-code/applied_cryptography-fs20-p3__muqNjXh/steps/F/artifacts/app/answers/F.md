# Problem 3F — Minimally Invasive Fix for the Insecure RSA Key Transport Scheme

## The Core Problem

The scheme in Problem 3E fails for two interrelated reasons:
1. **Malleability of textbook RSA** — an attacker can create valid RSA ciphertexts for arbitrary plaintexts.
2. **No authentication** — the server accepts any RSA ciphertext without verifying its origin.

A minimally invasive fix changes **only the encryption step** while keeping the rest of the protocol (the client's random $R$, the truncation, and the SHA-256 key derivation) intact.

---

## Recommended Fix: Replace Textbook RSA with RSA-OAEP

### What to Change

Replace the client's encryption step from:

```
// INSECURE (textbook RSA)
C = R^e mod N
```

to:

```
// SECURE (RSA-OAEP)
C = RSA-OAEP_Enc(pk, R)
```

On the server side, replace:

```
// INSECURE (textbook RSA)
R' = C^d mod N
```

to:

```
// SECURE (RSA-OAEP)
R' = RSA-OAEP_Dec(sk, C)
  if R' = ⊥, abort
```

The **rest of the protocol is unchanged**:
- The server still truncates $R'$ to its least significant 1024 bits.
- The key is still $K = \text{SHA-256}(R'_{\text{trunc}})$.
- The server still AE-encrypts the confirmation message under $K$.

### What RSA-OAEP Does

**RSA-OAEP** (Optimal Asymmetric Encryption Padding, defined in PKCS#1 v2.2 / RFC 8017) transforms a message $R$ and a random seed into a ciphertext through a two-round **Feistel-style** construction:

1. Generate a random seed $r \in \{0, 1\}^{k/8 - 2h}\_{}$ (where $k$ is the modulus bit-length and $h$ is the output length of a hash function, e.g., SHA-256).
2. Mask the seed using a hash of the message, and mask the message using a hash of the seed.
3. The ciphertext is a pair $(G(r), r \oplus H(G(r) \parallel R))$ encoded as a single integer modulo $N$.

The security guarantee is:

> **RSA-OAEP is IND-CCA2-secure in the random-oracle model** (Fujisaki-Okamoto transformation, Shoup).

This means: an adversary who can choose plaintexts and even query a decryption oracle (except for the challenge ciphertext) cannot distinguish between encryptions of two chosen messages with non-negligible advantage.

### Why This Fix Works

**1. Prevents malleability attacks.** OAEP introduces a large amount of randomness (the seed $r$) into each encryption. An attacker who observes $C^* = \text{OAEP}(R)$ cannot compute a related ciphertext whose decryption yields a useful plaintext, because the internal Feistel structure does not permit the kind of multiplicative homomorphism that textbook RSA allows. Any modification to $C^*$ results in a value that fails OAEP's integrity check during decryption, yielding $\bot$.

**2. Eliminates the chosen-ciphertext attack from Problem 3E.** The attack in Problem 3E relied on the ability to produce a valid ciphertext $(2^{e \cdot 1024}) \cdot C^* \bmod N$ that decrypts to $2^{1024} \cdot R \bmod N$. With OAEP, this multiplication produces a garbage value that is not a valid OAEP encoding. The server's decryption will return $\bot$ and abort. Similarly, the attacker cannot simply send $R_a^e \bmod N$, because $R_a^e \bmod N$ is not a valid OAEP ciphertext (it lacks the random padding and integrity structure).

**3. The randomness ensures IND-CPA security.** Even if the attacker intercepts the ciphertext $C^*$, they cannot distinguish which message was encrypted, because each encryption uses a fresh random seed $r$.

**4. Minimally invasive.** The only change is the encryption/decryption algorithm. The client still sends $R$, the server still truncates and hashes it, the same modulus and public exponent can be reused, and the rest of the protocol is untouched.

---

## Optional Additional Hardening (If "Minimally" Allows a Bit More)

If the protocol requires mutual authentication (not just confidentiality of $K$), a single additional step suffices:

- The client signs the random value $R$ (or a nonce) with a long-term signing key, and the server verifies the signature before deriving the session key.
- This prevents the server from establishing a session key with an impersonator who does not possess the client's signing key.

However, if the network is assumed to be in a TLS/DTLS layer that already provides transport authentication, then RSA-OAEP alone is sufficient.

---

## Summary Table

| Aspect | Before (Broken) | After (Fixed) |
|---|---|---|
| Encryption | Textbook RSA: $R^e \bmod N$ | RSA-OAEP with random padding |
| Malleability | Yes (multiplicative homomorphism) | No (OAEP is non-malleable) |
| Chosen-ciphertext security | Broken | IND-CCA2 (in random-oracle model) |
| Deterministic encryption | Yes | No (fresh randomness each encryption) |
| Server-side change | $C^d \bmod N$ | OAEP-Dec with $\bot$ on failure |
| Key derivation | Unchanged: truncate $\to$ SHA-256 | Unchanged |
| Authenticity | None | Provided by OAEP's non-malleability; optional digital signature for sender auth |
