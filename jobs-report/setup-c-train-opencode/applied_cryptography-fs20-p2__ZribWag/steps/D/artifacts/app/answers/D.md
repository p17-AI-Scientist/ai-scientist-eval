# Problem 2, Question D: Sketch Proof of EtM Construction's Generic Security

## Security Assumptions

Before providing a sketch proof that the Encrypt-then-Mac (EtM) construction is generically secure as an Authenticated Encryption (AE) scheme, we state the security assumptions about the component schemes:

1. **Symmetric Encryption Scheme (E):**
   - The encryption scheme E is assumed to be secure against chosen plaintext attacks (IND-CPA secure). This means that an adversary cannot distinguish the encryptions of two distinct plaintexts of its choice.
   - The encryption scheme E is also assumed to be deterministic, meaning that the same plaintext encrypted with the same key will always produce the same ciphertext.

2. **Message Authentication Code (MAC) Scheme (M):**
   - The MAC scheme M is assumed to be secure against existential forgery under chosen message attacks (SUF-CMA secure). This means that an adversary cannot generate a valid MAC tag for a new message that it has not previously queried to the MAC oracle.
   - The MAC scheme M is also assumed to be deterministic, meaning that the same message authenticated with the same key will always produce the same MAC tag.

## Sketch Proof of EtM Construction's Generic Security

The EtM construction involves first encrypting the plaintext using the symmetric encryption scheme E and then generating a MAC tag for the ciphertext using the MAC scheme M. The algorithms for EtM are as follows:

1. Key Generation:
   - Generate a key for encryption, KE ← KGen_E(1^n)
   - Generate a key for MAC, KM ← KGen_M(1^n)
   - The combined key is K = (KE, KM)

2. Encryption:
   - Encrypt the plaintext P using the encryption key KE: C ← Enc(KE, P)
   - Generate a MAC tag for the ciphertext C using the MAC key KM: T ← Tag(KM, C)
   - The ciphertext is the pair (C, T)

3. Decryption:
   - Verify the MAC tag T using the MAC key KM: Vfy(KM, C, T)
   - If the verification fails, output ⊥ (indicating an invalid ciphertext)
   - Otherwise, decrypt the ciphertext C using the encryption key KE: P ← Dec(KE, C)
   - Output the plaintext P

We now provide a sketch proof that the EtM construction is generically secure as an AE scheme, assuming the security of the component schemes E and M.

### Indistinguishability under Chosen Plaintext Attacks (IND-CPA) Security

To prove that the EtM construction is IND-CPA secure, we assume that an adversary A can distinguish the encryptions of two distinct plaintexts of its choice with non-negligible advantage. We construct an adversary B that uses A to break the IND-CPA security of the encryption scheme E.

1. Adversary B is given two ciphertexts, C0 and C1, which are the encryptions of two distinct plaintexts P0 and P1 of its choice under the key KE.
2. Adversary B flips a fair coin b ∈ {0,1} and generates a MAC tag for the ciphertext Cb using the MAC key KM: T ← Tag(KM, Cb).
3. Adversary B submits the pair (Cb, T) to adversary A as the challenge ciphertext.
4. Adversary A outputs a bit b' ∈ {0,1}.
5. If b' = b, adversary B outputs 0, indicating that it cannot distinguish the ciphertexts. Otherwise, adversary B outputs 1, indicating that it can distinguish the ciphertexts.

If adversary A can distinguish the encryptions of two distinct plaintexts with non-negligible advantage, then adversary B can also break the IND-CPA security of the encryption scheme E with non-negligible advantage. This contradicts the assumption that the encryption scheme E is IND-CPA secure. Therefore, the EtM construction is IND-CPA secure.

### Integrity of Ciphertexts (INT-CTXT) Security

To prove that the EtM construction is INT-CTXT secure, we assume that an adversary A can generate a valid ciphertext that decrypts to a meaningful plaintext with non-negligible probability. We construct an adversary B that uses A to break the SUF-CMA security of the MAC scheme M.

1. Adversary B is given a MAC key KM and access to a MAC oracle Tag(KM, ·).
2. Adversary B runs adversary A, providing it with the MAC key KM and access to the MAC oracle Tag(KM, ·).
3. Adversary A outputs a ciphertext C* that it claims is a valid encryption of some plaintext P.
4. Adversary B verifies the MAC tag T* of the ciphertext C* using the MAC key KM: Vfy(KM, C*, T*).
   - If the verification fails, adversary B outputs ⊥, indicating that the ciphertext is invalid.
   - Otherwise, adversary B outputs the plaintext P.

If adversary A can generate a valid ciphertext that decrypts to a meaningful plaintext with non-negligible probability, then adversary B can also break the SUF-CMA security of the MAC scheme M with non-negligible probability. This contradicts the assumption that the MAC scheme M is SUF-CMA secure. Therefore, the EtM construction is INT-CTXT secure.

## Conclusion

We have provided a sketch proof that the EtM construction is generically secure as an AE scheme, assuming the security of the component schemes E and M. The EtM construction is IND-CPA secure and INT-CTXT secure, providing both confidentiality and integrity protections. This modular approach to building secure AE schemes allows us to reason about the security of the overall scheme based on the security of its components.