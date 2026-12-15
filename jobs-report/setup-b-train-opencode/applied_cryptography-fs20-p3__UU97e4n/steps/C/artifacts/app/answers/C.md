## Answer to Question C

### Deterministic Encryption and IND-CCA Security

A public key encryption (PKE) scheme in which the encryption algorithm (Enc) is deterministic cannot be secure under the indistinguishability under chosen ciphertext attack (IND-CCA) notion. Here's why:

1. **Deterministic Encryption**:
   - In a deterministic encryption scheme, the same plaintext message always produces the same ciphertext when encrypted with the same public key. Mathematically, for a deterministic encryption scheme, Enc(pk, M) = C for all encryptions of message M with public key pk.

2. **IND-CCA Security Game**:
   - Recall that in the IND-CCA security game, the adversary is allowed to make decryption queries on ciphertexts of its choice, with the restriction that it cannot submit the challenge ciphertext for decryption.
   - The adversary's goal is to distinguish between encryptions of two messages M0 and M1 of its choice.

3. **Attack on Deterministic Encryption**:
   - Suppose we have a deterministic encryption scheme. The adversary can submit M0 as a decryption query in Phase 1 of the IND-CCA game. Since the encryption scheme is deterministic, the challenger will return C* = Enc(pk, M0) as the decryption of Enc(pk, M0).
   - Now, in the challenge phase, the adversary submits M0 and M1 as its two messages of choice. The challenger selects a random bit b and returns C* = Enc(pk, Mb).
   - If b = 0, then C* = Enc(pk, M0), which is the same ciphertext the adversary already saw in Phase 1. If b = 1, then C* = Enc(pk, M1), which is a new ciphertext.
   - The adversary can now distinguish between the two cases:
     - If C* is the same as the ciphertext it received in Phase 1, it knows that b = 0 (i.e., C* = Enc(pk, M0)).
     - If C* is different, it knows that b = 1 (i.e., C* = Enc(pk, M1)).
   - Therefore, the adversary can always guess b correctly with advantage 1, violating the IND-CCA security notion.

4. **Conclusion**:
   - The above attack shows that any deterministic encryption scheme cannot be IND-CCA secure. The ability of the adversary to obtain decryptions of ciphertexts of its choice, combined with the deterministic nature of the encryption scheme, allows the adversary to trivially distinguish between encryptions of two messages of its choice.
   - This is why IND-CCA secure encryption schemes must be probabilistic, ensuring that the same plaintext message produces different ciphertexts upon each encryption.