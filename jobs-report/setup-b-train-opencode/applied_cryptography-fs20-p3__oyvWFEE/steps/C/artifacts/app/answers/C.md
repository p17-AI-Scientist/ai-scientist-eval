### Question C: Deterministic PKE Schemes and IND-CCA Security

A public key encryption (PKE) scheme in which the encryption algorithm (Enc) is deterministic cannot be IND-CCA secure. Here's why:

1. **Definition of Deterministic Encryption**:
   A deterministic encryption scheme is one where the encryption of a given plaintext with a given key always produces the same ciphertext. That is, for all keys pk and plaintexts m, Enc(pk, m) = c for some fixed ciphertext c.

2. **IND-CCA Security Game**:
   In the IND-CCA security game, the adversary is allowed to make decryption queries on ciphertexts of its choice, with the restriction that it cannot submit the challenge ciphertext for decryption.

3. **Attack on Deterministic PKE**:
   Consider the following attack by an adversary A:
   - **Phase 1**: The adversary makes arbitrary decryption queries.
   - **Challenge**: The adversary submits two equal-length messages m0 and m1 to the challenger. The challenger selects a random bit b ∈ {0,1} and computes the challenge ciphertext c* = Enc(pk, mb).
   - **Phase 2**: The adversary submits c* for decryption (even though it's not allowed to do so in the IND-CCA game, we'll see why this is problematic).
   - **Guess**: The adversary outputs b' = b.

4. **Why the Attack Works**:
   - Since the encryption scheme is deterministic, Enc(pk, m0) and Enc(pk, m1) are fixed values.
   - If the adversary submits c* for decryption, the challenger would decrypt it to get mb.
   - However, in a real attack scenario, the adversary wouldn't actually submit c* for decryption (as that's against the rules of the IND-CCA game), but it could recognize c* as an encryption of either m0 or m1 because deterministic encryption always produces the same ciphertext for the same plaintext.
   - The adversary could have precomputed Enc(pk, m0) and Enc(pk, m1) during Phase 1 by making encryption queries (if allowed) or by other means.
   - Upon receiving c*, the adversary can compare it to the precomputed values and determine which message was encrypted.

5. **Conclusion**:
   The existence of this attack shows that any deterministic PKE scheme cannot be IND-CCA secure. The adversary can always distinguish the encryptions of two messages by recognizing the deterministic ciphertexts, violating the indistinguishability property required for IND-CCA security.