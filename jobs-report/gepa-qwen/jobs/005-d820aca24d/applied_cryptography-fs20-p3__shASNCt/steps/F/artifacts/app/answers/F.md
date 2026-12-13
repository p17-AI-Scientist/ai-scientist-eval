# Problem 3, Question F — Minimally Invasive Fix to the RSA-Based Key Transport Scheme

---

## The Fix: Replace Textbook RSA with RSA-OAEP

The root cause of the vulnerability is that **textbook RSA is multiplicatively malleable**. The minimally invasive fix is to replace the textbook RSA encryption/decryption with **RSA-OAEP** (Optimal Asymmetric Encryption Padding), which is a standard, well-studied padding scheme that provides provable IND-CCA security.

The modified protocol proceeds as follows:

### Server Setup (unchanged)
- The server generates an RSA key pair $(N, e)$, $d$ with a 3072-bit modulus $N = pq$ and public exponent $e = 2^{16} + 1$.
- The server sends $(N, e)$ to the client (this part is unchanged).

### Client-Side Modification
1. The client selects a 256-bit session key $K \xleftarrow{\$} \{0, 1\}^{256}$.
2. The client **encodes** $K$ using the OAEP encoding algorithm with appropriate hash functions (e.g., SHA-256 for both the $G$ and $H$ functions in the OAFP padding scheme). This produces a padded encoding $\text{OAEP-Enc}(N, e, K)$ that outputs an integer in $\{0, \dots, N-1\}$.
3. The client computes the ciphertext $C \leftarrow \text{RSADP}_{(N,e)}(\text{OAEP-Enc}(N, e, K))$ — i.e., it raises the OAEP-encoded value to the power $e$ modulo $N$.
4. The client sends $C$ to the server.

### Server-Side Modification
1. The server computes $R' \leftarrow \text{RSAVP1}_{(N,d)}(C) = C^d \bmod N$.
2. The server applies the OAEP **decoding** algorithm $\text{OAEP-Decode}(N, d, R')$. This verifies the OAEP padding and, if valid, recovers the 256-bit session key $K$.
3. If the padding check fails (which happens with overwhelming probability if an attacker submits a forged ciphertext), the server **rejects** the ciphertext and does not respond with any meaningful AE-encrypted data (to avoid leaking information via padding-oracle style side channels).
4. If the padding check succeeds, the server uses $K$ for authenticated encryption of the confirmation message and subsequent data exchange.

---

## Why This Fix Is Secure and Minimally Invasive

### Security

RSA-OAEP eliminates the malleability of textbook RSA. Specifically:

- **OAEP padding is randomized:** Each encryption uses fresh random coins. The same key $K$ produces different ciphertexts $C$ on each use, defeating the attacker's ability to perform homomorphic related-ciphertext queries (the attack from Question E relied on being able to predict how $C$ changes when multiplied by $2^{et}$).
- **OAEP is provably IND-CCA-secure** in the random-oracle model (Fujisaki, Okamoto, Pointcheval, Stern, 2000). No efficient adversary can distinguish encryptions of two chosen messages, even with full decryption-oracle access.
- The padding verification step is designed to be constant-time (or at least non-leaky) so that the server's response does not leak information about whether a ciphertext had valid padding.

### Minimally Invasive

The modification is minimally invasive in several respects:

1. **Only the encrypt/decrypt algorithms change.** The rest of the protocol — key transport, AE-based confirmation message, subsequent AE data exchange — remains exactly the same.
2. **The session key is the same 256-bit value.** No change to key size, no change to the AE scheme, no change to the key usage pattern.
3. **No change to public-key parameters.** The modulus size ($N$ = 3072 bits) and public exponent ($e = 2^{16} + 1$) stay as-is.
4. **No additional round-trips.** The client still sends a single ciphertext $C$ per session.
5. **OAEP is standard and efficient.** The padding/unpadding operations add only $O(\log N)$ hash computations, which are negligible compared to the RSA modular exponentiation.

---

## Summary

| Component | Before (Broken) | After (Fixed) |
|-----------|-----------------|---------------|
| RSA encryption | Textbook RSA: $C = M^e \bmod N$ | RSA-OAEP: randomized, padded, IND-CCA-secure |
| RSA decryption | Textbook RSA: $M = C^d \bmod N$ | RSA-OAEP decode: verifies padding, rejects invalid ciphertexts |
| Key derivation | $R$ (1024 bits) $\to$ SHA-256($R$) | $K$ (256 bits) encoded and encrypted directly via OAEP |
| Public parameters | $N = 3072$ bit, $e = 2^{16} + 1$ | Unchanged |
