# Problem 3, Question C: Deterministic PKE and IND-CCA Security

## Deterministic Encryption and IND-CCA Security

A deterministic encryption scheme is one where the same plaintext always produces the same ciphertext when encrypted with the same public key. In other words, the encryption algorithm (Enc) is deterministic.

## Why Deterministic Encryption Cannot Be IND-CCA Secure

The IND-CCA security notion requires that an adversary cannot distinguish between the encryptions of two plaintext messages of its choice, even with access to a decryption oracle. Here's why a deterministic PKE scheme cannot satisfy this security notion:

1. **Distinguishability**: In a deterministic encryption scheme, the same plaintext always encrypts to the same ciphertext. This means that if an adversary submits the same plaintext twice for encryption, it will receive the same ciphertext both times. This property makes it trivial for the adversary to distinguish between the encryptions of two plaintext messages.

2. **Chosen Ciphertext Attack**: In the IND-CCA security game, the adversary is allowed to make decryption queries. If the encryption scheme is deterministic, the adversary can submit a ciphertext to the decryption oracle and observe the resulting plaintext. By submitting the same ciphertext multiple times, the adversary can confirm that the decryption oracle always returns the same plaintext, which reveals information about the encryption scheme.

3. **Security Game**: During the security game, the adversary can submit two plaintext messages \`M_0\` and \`M_1\` to the challenger. The challenger then encrypts one of these plaintexts and returns the ciphertext to the adversary. If the encryption scheme is deterministic, the adversary can simply encrypt \`M_0\` and \`M_1\` itself using the public key and compare the resulting ciphertexts with the challenge ciphertext. If the challenge ciphertext matches the encryption of \`M_0\` or \`M_1\`, the adversary can guess the correct plaintext with certainty.

## Conclusion

Due to the properties of deterministic encryption, an adversary can always distinguish between the encryptions of two plaintext messages, even with access to a decryption oracle. This violates the IND-CCA security notion, which requires that the adversary cannot distinguish between the encryptions of two plaintext messages. Therefore, a PKE scheme in which Enc is deterministic cannot be IND-CCA secure.
