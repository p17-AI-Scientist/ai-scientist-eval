### Question C (2 points)

Explain why a PKE scheme in which Enc is deterministic cannot be IND-CCA secure.

### Answer

A deterministic encryption scheme is one where the same plaintext always produces the same ciphertext when encrypted with the same public key. This property is inherently insecure under the IND-CCA security notion for the following reasons:

1. **Chosen Ciphertext Attack**:
   - In a chosen ciphertext attack, the adversary has access to a decryption oracle and can submit ciphertexts to be decrypted. If the encryption scheme is deterministic, the adversary can generate ciphertexts by encrypting known plaintexts and then submit these ciphertexts to the decryption oracle to learn more about the plaintexts.

2. **Distinguishability**:
   - In the IND-CCA security game, the adversary is given a challenge ciphertext $C^*$ which is an encryption of either $M_0$ or $M_1$. If the encryption scheme is deterministic, the adversary can encrypt $M_0$ and $M_1$ themselves and compare the resulting ciphertexts with $C^*$. If $C^*$ matches the ciphertext produced by encrypting $M_0$ (or $M_1$), the adversary can trivially determine the value of the coin flip $b$ and win the game.

3. **Violation of Indistinguishability**:
   - The IND-CCA security notion requires that the adversary cannot distinguish between the encryptions of two plaintexts of their choice. A deterministic encryption scheme violates this requirement because the adversary can always determine which plaintext was encrypted by comparing the challenge ciphertext with the ciphertexts they generate themselves.

In summary, a deterministic PKE scheme cannot be IND-CCA secure because it allows the adversary to trivially distinguish between the encryptions of two plaintexts, thereby breaking the indistinguishability property that is fundamental to the IND-CCA security notion.