# Question F — Minimally Invasive Fix

## The Problem, Restated

The developer's scheme uses **textbook RSA** (a multiplicatively malleable encryption) and then applies truncation and hashing. The attack worked because textbook RSA preserves multiplicative structure, which the attacker exploited to control the hashed input. The hashing and truncation were intended to "break algebraic relationships," but they could not protect against malleability because the **same algebraic structure** was preserved *after* truncation.

## The Fix: Replace Textbook RSA with RSAES-OAEP

The minimally invasive fix is to **replace the textbook RSA encryption and decryption with RSAES-OAEP** (Optimal Asymmetric Encryption Padding), which is the standard RSA encryption scheme that achieves IND-CCA2 security in the random-oracle model.

### Changes Required

| Component | Before (insecure) | After (secure) |
|-----------|-------------------|----------------|
| Client encryption | $C = R^e \bmod N$ (textbook RSA) | $C \leftarrow \text{RSAES-OAEP.Enc}(pk, R)$ |
| Server decryption | $R' = C^d \bmod N$ (textbook RSA) | $R' \leftarrow \text{RSAES-OAEP.Dec}(sk, C)$ |
| Truncation | $R' \bmod 2^{1024}$ | None — not needed |
| Key derivation | $K = \text{SHA-256}(R' \bmod 2^{1024})$ | $K = \text{SHA-256}(R')$ (or HKDF for clarity) |
| Everything else | Unchanged | Unchanged |

### How RSAES-OAEP Works

RSAES-OAEP (as defined in PKCS#1 v2.2 / RFC 8017) encrypts a message $m$ as follows:

1. Encode the message using **OAEP padding**:
   $$\text{OAEP.Encode}(m, \lambda) = m \,\|\, 0^k + \dots$$
   where the padding uses two hash-based mask generation functions (MGF1) with a label (typically empty) to produce pseudorandom masking of the message. This encoding is randomized: different encryptions of the same message produce different padded messages with overwhelming probability.

2. Apply the RSA trapdoor permutation:
   $$C = (\text{OAEP.Encode}(m))^{\,e} \bmod N$$

Decryption reverses these steps:
1. Compute $m' = C^{\,d} \bmod N$.
2. Apply **OAEP.Decode** and verify the encoding. If the padding check fails, output $\bot$ (decryption failure).

### Why This Fix Is Minimal

- **Only two lines of code change** in the protocol: the encryption function and the decryption function. The client's random coin generation, the network transmission, the truncation-and-hash key derivation (now simplified — no truncation needed since OAEP output is the full padded message and then hashed), the AE mode, and all subsequent exchanges remain identical.
- **No change to the modulus size or exponent**: the 3072-bit modulus and $e = 65537$ are already appropriate and remain in use.
- **No change to the overall architecture**: the same key transport pattern (encrypt random value → derive session key → use AE) is preserved.

### Why RSAES-OAEP Prevents the Attack

The attack relied on RSAES textbook having the **multiplicative homomorphism property**:

$$\text{Enc}(R) = R^e \bmod N \quad \Rightarrow \quad (2^{et} \cdot \text{Enc}(R)) \bmod N = (2^t \cdot R)^e \bmod N$$

RSAES-OAEP **eliminates this property** entirely. Specifically:

1. **OAEP padding is randomized and non-linear**: before the RSA exponentiation, the message $R$ is padded with random bytes and mixed using hash functions and mask generation functions. The padded message $P = \text{OAEP.Encode}(R, \lambda)$ has no algebraic relationship to $R$ that an attacker can exploit. There is no simple expression for $P^{\,e} \bmod N$ that an attacker can modify by multiplying with a known value.

2. **The padding verification rejects malformed ciphertexts**: even if an attacker somehow crafts a ciphertext $C'$ that decrypts to a padded message, the OAEP.Decode step will verify the structure of the padding. If the padding is invalid (which it will be for any ciphertext not produced by a valid encoding), decryption outputs $\bot$ and the server rejects the ciphertext — it does not proceed to extract any key material.

3. **IND-CCA2 security**: RSAES-OAEP has been proven IND-CCA2 secure in the random-oracle model (Fujisaki-Okamoto transform applied to RSA). This means that no efficient adversary, even with access to a decryption oracle, can distinguish encryptions of two messages with non-negligible advantage.

### Why Truncation Is No Longer Needed

Under RSAES-OAEP, the full decrypted value $R'$ is a properly random-looking value that cannot be manipulated by the adversary. Hashing $R'$ directly (without truncation) to derive $K = \text{SHA-256}(R')$ is sufficient because:

- The OAEP padding ensures $R'$ is unpredictable to the attacker.
- SHA-256 is a one-way hash function: even if the attacker knows part of $R'$, they cannot determine the full $R'$ or the hash output.
- The session key $K$ derived from a truly random 1024-bit value $R$ (the OAEP-encoded plaintext) provides 256 bits of entropy from the SHA-256 output, which is the full capacity of the hash.

### Security Guarantees

With RSAES-OAEP in place, the modified protocol achieves:

- **IND-CCA2 security for the RSA encryption layer** (in the random-oracle model): an adversary cannot distinguish encryptions or extract the session key.
- **Confidentiality and integrity of the AE-protected session**: since $K$ is a uniformly random 256-bit string (derived from a high-entropy random value), the AE scheme provides both confidentiality and authenticity.
- **Resistance to all known classes of attacks** on RSA: chosen-ciphertext attacks, padding oracle attacks, low-exponent attacks, and malleability-based manipulation attacks.
