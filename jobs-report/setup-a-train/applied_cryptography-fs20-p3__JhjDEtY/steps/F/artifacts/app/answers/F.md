## Question F

The insecure part is the use of **textbook RSA** together with truncation, which makes the server a bit-by-bit decryption oracle. The AE layer and the confirmation message are fine. Therefore the minimally invasive fix is to replace only the RSA encapsulation/decapsulation step with a standard CCA-secure RSA-based key transport, while keeping the same RSA key pair, the same 256-bit session key, and the same AE protocol.

### Recommended minimal change: RSA-OAEP

Keep the overall flow exactly as before, but replace
\[
C=R^e\bmod N,\qquad K=\mathrm{SHA\text{-}256}(\operatorname{LSB}_{1024}(R'))
\]
by RSA-OAEP encryption of a random 256-bit session key.

1. **Client.** Sample the session key uniformly:
   \[
   K\leftarrow\{0,1\}^{256}.
   \]
   Compute
   \[
   C=\mathsf{RSA\text{-}OAEP\text{-}Enc}_{\mathsf{pk}}(K)
   \]
   using a standard OAEP implementation, e.g. SHA-256 as the hash and MGF1-SHA-256, with an appropriate label. Send \(C\) to the server.

2. **Server.** Compute
   \[
   K=\mathsf{RSA\text{-}OAEP\text{-}Dec}_{\mathsf{sk}}(C).
   \]
   If OAEP decryption fails, abort. Otherwise use the recovered 256-bit key \(K\) in the AE scheme exactly as before: send the AE-encrypted fixed confirmation message and protect subsequent traffic with \(K\).

This is minimally invasive because it changes only the RSA encryption/decryption calls. It removes the random 1024-bit \(R\), the truncation, and the ad hoc hashing of a raw RSA plaintext.

### Why this fixes the attack

RSA-OAEP is designed to be IND-CCA secure under the RSA assumption in the random-oracle model. In particular, it is non-malleable: given a challenge ciphertext \(C^*\), an adversary cannot construct related ciphertexts whose decryptions are predictable functions of the underlying plaintext. The previous attack relied on the multiplicative homomorphism
\[
(2^{et}C^*)^d\equiv 2^t R^*\pmod N
\]
and on the server revealing/confirming the low bits of \(2^tR^*\). Under OAEP, a modified ciphertext decrypts either to an unrelated random-looking value or fails the OAEP integrity check; the server's AE confirmation therefore no longer leaks individual bits of the original plaintext. Recovering \(K\) would require breaking RSA-OAEP, not merely querying the server about related ciphertexts.

### Alternative: RSA-KEM

If one wants to keep the \(C=R^e\bmod N\) structure, use RSA-KEM instead of truncating:

- Client samples \(R\) uniformly from \(\mathbb Z_N^*\), computes \(C=R^e\bmod N\), and derives
  \[
  K=\mathsf{KDF}(R)
  \]
  with a domain-separated KDF (e.g. HKDF-SHA-256) producing a 256-bit key.
- Server computes \(R'=C^d\bmod N\) and derives \(K=\mathsf{KDF}(R')\). It must use the **full** \(R'\), not a truncation, and must not expose any predicate of \(R'\) other than through AE under \(K\).

RSA-KEM is IND-CCA secure under the RSA assumption in the random-oracle model. In either case, the essential change is to stop using raw textbook RSA plaintexts as a source of key material and to use a standard CCA-secure RSA key encapsulation mechanism.
