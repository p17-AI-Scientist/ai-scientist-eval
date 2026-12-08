## Answer F

The minimal fix is to replace textbook RSA by an IND-CCA-secure RSA encryption method, such as **RSA-OAEP**. The RSA key pair, the exponent \(e=2^{16}+1\), SHA-256, and the AE-based key confirmation can all be kept.

Concretely, modify the protocol as follows.

1. **Client:** Choose the 256-bit session key \(K\) uniformly at random. Encrypt it using RSA-OAEP:
   \[
   C=\mathsf{RSA\text{-}OAEP\text{-}Enc}_{(N,e)}(K;r),
   \]
   where \(r\) is fresh randomness chosen by OAEP. Send \(C\).

2. **Server:** Decrypt using
   \[
   K=\mathsf{RSA\text{-}OAEP\text{-}Dec}_{(N,d)}(C).
   \]
   If OAEP decryption fails and returns \(\bot\), the server aborts and does **not** send a key-confirmation message under any derived key. More generally, it must not reveal whether a malformed ciphertext was “close” to valid; all invalid ciphertexts should lead to the same uniform failure behaviour.

3. **Confirmation and later traffic:** Use the recovered \(K\) exactly as before: in the AE scheme for the fixed confirmation message and for subsequent exchanges.

Equivalently, one may use RSA-KEM: choose \(R\) uniformly from \(\mathbb Z_N^*\), send \(C=R^e\bmod N\), derive \(K=\mathsf{KDF}(R)\), and abort on invalid \(R\). The old attack relied on the low-bit truncation of \(R\), so one must use a proper KDF over the full RSA plaintext and not truncate to a small window. RSA-OAEP is the more standard and minimally invasive fix.

**Why this prevents the attack.** The previous attack exploited the algebraic malleability of raw RSA: from \(C^*=R^e\), the attacker formed \(C_t=2^{et}C^*\), which decrypts to \(2^tR\bmod N\), and the server’s truncation plus key-confirmation response revealed enough low-order information to recover \(R\) bit by bit. With RSA-OAEP, the plaintext is encoded with randomised padding and an integrity check. Modified ciphertexts such as \(2^{et}C^*\) no longer decrypt to usefully related valid OAEP plaintexts; they fail the OAEP check with overwhelming probability, and the server aborts. RSA-OAEP is IND-CCA secure, so chosen-ciphertext queries do not allow the adversary to recover \(K\) or distinguish encryptions. The AE confirmation under the uniformly random 256-bit key \(K\) does not leak \(K\), provided the server does not expose a validity oracle for malformed ciphertexts.
