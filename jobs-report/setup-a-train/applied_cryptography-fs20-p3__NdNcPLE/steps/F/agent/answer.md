# Question F

The minimally invasive fix is to stop using textbook RSA and replace it with **RSA-OAEP**, while keeping the rest of the protocol essentially unchanged.

Concretely:

- The client still chooses
  \[
  R\overset{\$}{\leftarrow}\{0,1\}^{1024}.
  \]
  Instead of computing \(C=R^e\bmod N\), it computes
  \[
  C\leftarrow \mathsf{RSA\text{-}OAEP.Enc}_{(N,e)}(R)
  \]
  using a standard hash such as SHA-256 and fresh randomness.

- The server replaces textbook RSA decryption by
  \[
  R\leftarrow \mathsf{RSA\text{-}OAEP.Dec}_{(N,d)}(C).
  \]
  If OAEP decoding fails, the server aborts and does **not** send the AE confirmation. If it succeeds, the server sets
  \[
  K=\mathrm{SHA\text{-}256}(R)
  \]
  and proceeds exactly as before with the AE scheme.

- The least-significant-bit truncation is removed. The server uses the full OAEP-recovered \(R\).

This is minimally invasive: the same RSA key, the same \(1024\)-bit random value, the same SHA-256-based key derivation, and the same AE confirmation step are retained. Only the raw RSA encryption/decryption is replaced by the standard padded scheme, and the truncation is removed.

The resulting protocol is secure because RSA-OAEP is a randomised, IND-CCA-secure public-key encryption scheme (under the RSA assumption in the random-oracle model). OAEP includes a hash-based integrity check, so a modified ciphertext such as
\[
2^{et}C^*\bmod N
\]
will decrypt, except with negligible probability, to a value with invalid OAEP padding. The server then rejects it and sends no AE confirmation. Thus the attacker can no longer use the server’s response as an oracle to learn the low bits of \(R^*\). The homomorphic relation exploited in the chosen-ciphertext attack is destroyed by the OAEP padding, and the deterministic-recognition weaknesses of textbook RSA are eliminated by the fresh randomness in OAEP encryption.

The maximum OAEP message length for a \(3072\)-bit modulus with SHA-256 is \(384-2\cdot 32-2=318\) bytes, so a \(1024\)-bit (\(128\)-byte) value \(R\) fits comfortably. An equally standard alternative is to use RSA-KEM: encrypt a random seed \(x\), derive \(K=\mathrm{KDF}(x)\), and use the AE scheme; this also removes the raw-RSA malleability and truncation problem.
