# Problem 3F — Minimally Insecure Fix for the RSA Key-Transport Protocol

## The Problem in Brief

The protocol uses **textbook RSA** encryption, which is multiplicatively homomorphic and malleable. An attacker can multiply the ciphertext by a blinding factor, forcing the server to decrypt a related plaintext and ultimately derive a known session key.

## Minimal Fix: Replace Textbook RSA with RSA-OAEP

The **minimally invasive** fix is to replace the textbook RSA encryption in step 2 with **RSA-OAEP** (Optimal Asymmetric Encryption Padding), and replace the textbook RSA decryption in step 4 with RSA-OAEP decryption. Everything else—the random value $R$, the SHA-256 key derivation, the AE scheme, and the protocol flow—remains unchanged.

### Modified Protocol

1. The client selects $R \xleftarrow{\$} \{0, 1\}^{1024}$.
2. The client computes the RSA-OAEP ciphertext:
   $$
   C \;=\; \mathsf{RSAOAEPEnc}(pk, R),
   $$
   where $pk = (N, e)$ and the OAEP padding incorporates a random hash-based transformation to produce a padded message before modular exponentiation. The client sends $C$ to the server.
3. The server decrypts:
   $$
   R' \;=\; \mathsf{RSAOAEPPDec}(sk, C),
   $$
   and if decryption fails (indicating malformed padding), the server **rejects** the ciphertext and aborts without sending any distinguishing error information (to avoid padding oracle leaks).
4. The server truncates $R'$ to its least significant 1024 bits and sets $K = \mathsf{SHA\text{-}256}(R'_{\text{trunc}})$.
5. The server sends $\mathsf{AE}(K, \text{fixed\_msg})$ to confirm key establishment.
6. Both parties use $K$ for subsequent exchanges.

### Why This Fix Works

RSA-OAEP was designed specifically to be **provably IND-CCA secure** in the random-oracle model (Fujisaki, Okamoto, Pointcheval, and Stern, 2000). The OAEP padding scheme introduces **randomness and hashing** at the plaintext level *before* modular exponentiation, which breaks the multiplicative homomorphic structure:

- Given a ciphertext $C = \mathsf{RSAOAEPEnc}(pk, R)$, there is **no efficient way** to compute a value $C'$ such that $\mathsf{RSAOAEPPDec}(sk, C')$ yields a chosen or related plaintext. Any modification to $C$ will, with overwhelming probability, produce an **invalid OAEP padding** that the decryption algorithm rejects and outputs a failure symbol $\bot$.
- This directly defeats the multiplicative blinding attack of Part E: multiplying $C^*$ by $2^{e \cdot 1024} \bmod N$ (as the attacker did) yields a value that does **not** correspond to any valid OAEP-padded encoding of $R$. The server's decryption will fail, and no key will be derived.

### Additional Hardening (Not Strictly Required but Recommended)

- **Consistent error handling:** The server must handle decryption failures uniformly, without leaking distinguishable error messages (to prevent padding oracle attacks in the OAEP decryption step itself).
- **No protocol changes beyond the encryption primitive:** The random $R$, SHA-256 key derivation, AE scheme, and data exchange remain exactly as the developer designed them.

## Conclusion

The fix is **minimally invasive** because:
1. Only the RSA encryption/decryption step is changed (from textbook RSA to RSA-OAEP).
2. The protocol structure, key derivation, AE usage, and message flow are completely preserved.
3. RSA-OAEP is a standard, well-understood, and widely implemented primitive, requiring no changes to the client or server's overall architecture.
