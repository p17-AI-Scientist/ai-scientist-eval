# Problem F — Minimal Fix for the RSA Key Transport Protocol

## The Minimal Invasive Fix

Replace **textbook RSA** with **RSA-OAEP** (Optimal Asymmetric Encryption Padding) for encrypting $R$. That is, change the client's encryption step from:

$$
C = R^e \bmod N \quad\text{(textbook RSA)}
$$

to:

$$
C = \text{RSA-OAEP}_{\mathsf{pk}}(R) \quad\text{(randomized padded RSA)}
$$

The server's decryption step changes correspondingly from textbook RSA decryption to RSA-OAEP decryption:

$$
R' = \text{RSA-OAEP}_{\mathsf{sk}}(C)
$$

Everything else in the protocol remains **exactly the same**: the same $R$ is used, the same SHA-256 hash derives the key $K$, and the same AE scheme encrypts the confirmation message and protects subsequent exchanges.

---

## Why This Fix Works

The attack in Question E exploits **multiplicative malleability** of textbook RSA: given $C^* = R^e \bmod N$, the attacker can compute $C_t = 2^{et} \cdot C^* \bmod N$, which decrypts to $2^t \cdot R \bmod N$. RSA-OAEP eliminates this vulnerability entirely:

1. **Randomized padding prevents malleability:** RSA-OAEP applies a structured, randomized padding transform to the plaintext before the RSA modular exponentiation. The padding includes two hash-based masks (MGF1) that mix the input bits thoroughly. Given a valid OAEP ciphertext $C$, an adversary cannot compute a modified ciphertext $C'$ that decrypts to a useful value without knowing the secret key — this is the property of **IND-CCA2 security**.

2. **The attack from Question E no longer applies:** Since there is no efficient way to create a malleated ciphertext $C_t$ that decrypts to $2^t \cdot R$ (or any related value), the bit-by-bit oracle attack is completely thwarted. The server will process any submitted ciphertext through OAEP decryption, and any adversarially modified ciphertext will either decrypt to random garbage (which will fail the OAEP unpadding check) or trigger an explicit error — it will not reveal any structured information about the original $R$.

3. **The hash function now actually provides security:** With textbook RSA, the hash was irrelevant because the attacker never needed to invert it (they predicted the hash input via malleability). With OAEP, the attacker cannot predict or control the hash input at all, so the hash function's preimage resistance is what provides security.

---

## What Minimal Changes Are Needed

| Component | Before (Insecure) | After (Secure) | Change |
|-----------|-------------------|----------------|--------|
| Client encryption | Textbook RSA: $C = R^e \bmod N$ | RSA-OAEP: $C = \text{RSA-OAEP}_{\mathsf{pk}}(R)$ | Change encryption algorithm |
| Server decryption | Textbook RSA: $R' = C^d \bmod N$ | RSA-OAEP: $R' = \text{RSA-OAEP}_{\mathsf{sk}}(C)$ | Change decryption algorithm |
| Truncation | Truncate $R'$ to 1024 MSBs | No truncation needed; OAEP returns the full padded $R$ | Remove truncation (or keep it for compatibility) |
| Hash derivation | $K = \text{SHA-256}(R')$ | $K = \text{SHA-256}(R')$ | **Unchanged** |
| AE confirmation | $Y = \text{AE}_K(M_{\text{fixed}})$ | $Y = \text{AE}_K(M_{\text{fixed}})$ | **Unchanged** |

**Note on truncation:** After switching to RSA-OAEP, the truncation step is no longer needed for security reasons (OAEP already prevents all known attacks). The developer may keep the truncation for backwards compatibility with existing clients, but it is not required for correctness or security.

---

## Why Other Options Are Less Minimal

- **Switching to Diffie-Hellman key exchange** would require both the client and server to generate ephemeral key pairs and exchange public values. This is a more significant protocol change, not minimally invasive.

- **Adding an HMAC tag** to the plaintext before encryption would not help: textbook RSA does not provide integrity, and an HMAC cannot prevent malleability in the underlying encryption. The attacker would still create $C_t = 2^{et} \cdot C^* \bmod N$, decrypt to $2^t \cdot R \bmod N$, and the HMAC would simply fail — but that does not prevent the bit-by-bit oracle attack because the attacker can still iterate through all $t$ values and use the AE response as the oracle.

- **Increasing the modulus size** or changing $e$ does not help: the malleability attack works for any modulus size and any valid $e$, as demonstrated in Question E.

---

## Summary

The single most effective minimal change is to **replace textbook RSA with RSA-OAEP**. This is a drop-in replacement at the encryption/decryption layer: the client calls `RSA-OAEP-Encrypt(pk, R)` and the server calls `RSA-OAEP-Decrypt(sk, C)`. RSA-OAEP provably achieves IND-CCA2 security under the RSA assumption, which is strictly stronger than the IND-CCA security needed for this protocol. All other components (random $R$, SHA-256 key derivation, AE scheme) remain untouched.
