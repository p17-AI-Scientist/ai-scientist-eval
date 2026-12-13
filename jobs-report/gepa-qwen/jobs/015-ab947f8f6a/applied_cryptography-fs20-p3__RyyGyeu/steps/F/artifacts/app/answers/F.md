# Problem 3F — Minimally Invasive Fix for the Key Transport Protocol

## The Problem to Fix

The root vulnerability is that the client sends an RSA-encrypted random value $R$ using **textbook RSA** (i.e., $C = R^e \bmod N$), which is multiplicatively malleable. An attacker can multiply the ciphertext by $2^{et} \bmod N$ to force the server's decrypted value to have predictable (or zero) low-order bits.

The **minimal change** needed is to replace **textbook RSA encryption** with **RSA-OAEP** (Optimal Asymmetric Encryption Padding). This preserves the exact same high-level protocol structure while closing the vulnerability.

---

## The Fix: Replace Textbook RSA with RSA-OAEP

### Change Made

**Before (vulnerable):**
\[
C \;=\; R^{\,e} \bmod N
\]

**After (secure):**
\[
C \;=\; \text{RSA-OAEP.Enc}_{(N,\,e)}(R)
\]

That is, the client applies the OAEP padding scheme to the random value $R$ before the RSA modular exponentiation, and the server applies OAEP unpadding after textbook decryption.

### How RSA-OAEP Works

RSA-OAEP is a two-stage transformation:

1. **Padding (on the client):**
   - Concatenate a random bit string (or use $R$ as the message) with a seed.
   - Apply a Feistel-like structure using two hash functions $G$ and $H$ (derived from SHA-256 or similar).
   - The result is an integer $R_{\text{OAEP}} \in \{0, 1\}^{\lfloor \log_2 N \rfloor}$ that occupies the full bit-length of the modulus.
   - Then encrypt: $C = (R_{\text{OAEP}})^{\,e} \bmod N$.

2. **Unpadding (on the server):**
   - Decrypt: $R_{\text{OAEP}}' = C^{\,d} \bmod N$.
   - Apply the OAEP unpadding procedure using the same hash functions.
   - If the unpadding checks fail (the structure does not validate), the server **rejects** the ciphertext and aborts the session.

### Minimal Protocol Modifications

| Component | Old | New |
|---|---|---|
| Client encryption | $C = R^e \bmod N$ | $C = \text{OAEP-Pad}(R)$ then $C = \text{OAEP-Pad}(R)^{\,e} \bmod N$ |
| Server decryption | $R' = C^d \bmod N$ | $R_{\text{OAEP}}' = C^d \bmod N$, then recover $R'$ from OAEP unpadding |
| Server key derivation | $K = \text{SHA-256}(R')$ | $K = \text{SHA-256}(R')$ (unchanged) |
| Everything else | Same | Same |

The only code change is swapping `RSA.Enc` for `RSA-OAEP.Enc` and `RSA.Dec` for `RSA-OAEP.Dec`. The key derivation, AE encryption, and all subsequent protocol logic remain untouched.

---

## Why This Fix Works

### RSA-OAEP Provides IND-CCA2 Security

RSA-OAEP is proven IND-CCA2 secure in the **random oracle model** (Fujisaki–Okamoto–Palacio–Smart, 2000). Specifically, OAEP prevents the multiplicative malleability attack because:

1. **Non-linear padding:** OAEP transforms the input $R$ into $R_{\text{OAEP}}$ using hash-based Feistel rounds. Multiplying a ciphertext $C = R_{\text{OAEP}}^{\,e} \bmod N$ by $2^{et}$ does not correspond to multiplying $R_{\text{OAEP}}$ by $2^t$ in the padded domain. The decrypted value will produce a padding structure that fails validation with overwhelming probability.

2. **Padding oracle is closed:** When the server receives $C' = 2^{et} \cdot C^* \bmod N$, the RSA decryption yields a value whose OAEP unpadding will fail with probability $1 - 2^{-\text{seed length}} \geq 1 - 2^{-512}$ (for standard parameter choices). The server rejects the ciphertext rather than revealing any information about the plaintext. This **closes the padding oracle** that made the attack possible in the original protocol.

3. **Full modulus utilization:** OAEP pads the message to fill nearly all $\lfloor \log_2 N \rfloor$ bits of the modulus. Even if an attacker multiplies by $2^{et} \bmod N$, the result is uniformly distributed over the space of invalid ciphertexts, not a structured plaintext that produces predictable low-order bits.

### The Attack Fails Under OAEP

For the modified protocol:

1. Attacker intercepts $C^* = \text{RSA-OAEP.Enc}(R^*)$ and crafts $C' = 2^{et} \cdot C^* \bmod N$.
2. Server decrypts: $x = (C')^{\,d} \bmod N$.
3. Server attempts OAEP unpadding on $x$. Because $x$ was produced from a malleated ciphertext, it is not a valid OAEP encoding of any message. The unpadding **fails**, and the server aborts.
4. The server never computes a session key from this ciphertext and never sends an AE-encrypted confirmation. The attacker gains nothing.

---

## Why This Is Minimally Invasive

The fix requires only a **single-line substitution** in the encryption/decryption routines:

- Replace textbook RSA with OAEP-padded RSA.
- No changes to: the key derivation (SHA-256 of the recovered random value), the AE scheme, the key exchange protocol flow, message sizes (OAEP fits within the modulus), or the network protocol.

Alternative fixes that would also work but are more invasive include:

- **Encrypt-then-MAC:** Add a MAC over the ciphertext before transmission. More invasive because both sides must maintain shared key material.
- **KEM/DEM separation:** Replace the entire key transport with a proper key encapsulation mechanism. More invasive because it requires architectural changes.
- **Switch to a fully authenticated asymmetric protocol** (e.g., Noise Protocol, TLS): Significantly more invasive, requiring a complete protocol redesign.

RSA-OAEP is the **minimal** change: it plugs the single vulnerability (textbook RSA malleability) without modifying any other part of the protocol.

---

## Summary

| Aspect | Detail |
|---|---|
| **What to change** | Replace textbook RSA ($C = R^e \bmod N$) with RSA-OAEP |
| **Why it works** | OAEP's non-linear padding prevents malleability; invalid padding is rejected |
| **Security guarantee** | IND-CCA2 in the random oracle model |
| **Protocol changes** | Only the encryption/unpadding routines; key derivation and AE remain unchanged |
| **Remaining attack** | The multiplicative malleability attack fails because OAEP unpadding rejects all malleated ciphertexts |
