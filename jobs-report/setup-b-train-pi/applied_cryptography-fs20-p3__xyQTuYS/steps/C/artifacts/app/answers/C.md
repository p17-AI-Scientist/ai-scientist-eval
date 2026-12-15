### Question C: Deterministic Encryption and IND-CCA Security

A public key encryption (PKE) scheme in which the encryption algorithm (Enc) is deterministic cannot be secure under the indistinguishability under chosen ciphertext attack (IND-CCA) notion. Here's why:

1. **Deterministic Encryption:**
   - In a deterministic encryption scheme, the same plaintext message always produces the same ciphertext when encrypted with the same public key. That is, for a given public key `pk` and plaintext `m`, `Enc(pk, m)` is always the same ciphertext `c`.

2. **Chosen Ciphertext Attack (CCA):**
   - In a CCA, the adversary has access to a decryption oracle and can submit ciphertexts to be decrypted. The adversary can adaptively choose these ciphertexts based on the responses to previous queries.

3. **Security Implications:**
   - Suppose there is a deterministic PKE scheme that is IND-CCA secure. An adversary can exploit the deterministic nature of the encryption scheme to break this security.
   - The adversary can submit the challenge ciphertext `c^*` to the decryption oracle in Phase 2 of the IND-CCA game. Since the encryption is deterministic, `c^*` must be the encryption of either `m_0` or `m_1`.
   - The decryption oracle will return the corresponding plaintext, revealing the value of `b` (i.e., whether `c^*` is an encryption of `m_0` or `m_1`).
   - This allows the adversary to trivially win the IND-CCA game, as they can always determine the value of `b` by submitting the challenge ciphertext to the decryption oracle.

4. **Conclusion:**
   - Therefore, a deterministic PKE scheme cannot be IND-CCA secure because the adversary can use the decryption oracle to determine the plaintext corresponding to the challenge ciphertext, thereby breaking the indistinguishability property.