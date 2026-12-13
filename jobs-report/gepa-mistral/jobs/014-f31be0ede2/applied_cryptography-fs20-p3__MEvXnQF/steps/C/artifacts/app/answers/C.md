# Problem 3 (25 points)

## Problem context

This question is about RSA encryption.

## Question C (2 points)

Explain why a PKE scheme in which Enc is deterministic cannot be IND-CCA secure.

### Solution

A public key encryption (PKE) scheme in which the encryption algorithm (Enc) is deterministic cannot be secure against chosen ciphertext attacks (IND-CCA). This is because a deterministic encryption scheme always produces the same ciphertext for the same plaintext and public key. This property makes it vulnerable to certain types of attacks, particularly those that exploit the ability of an adversary to obtain decryptions of chosen ciphertexts.

### Reasoning

1. **Deterministic Encryption:** In a deterministic encryption scheme, the encryption of a plaintext $m$ using a public key $pk$ always yields the same ciphertext $c = \text{Enc}(pk, m)$. This means that if the same plaintext is encrypted multiple times, the resulting ciphertexts will be identical.

2. **Chosen Ciphertext Attack (CCA):** In a chosen ciphertext attack, an adversary is allowed to query a decryption oracle with ciphertexts of their choice and receive the corresponding plaintexts. The adversary can use this information to gain insights into the encryption scheme and potentially recover the private key or the plaintext of a target ciphertext.

3. **Exploiting Determinism:** If the encryption scheme is deterministic, an adversary can use the decryption oracle to determine whether two ciphertexts encrypt to the same plaintext. Specifically, the adversary can submit a target ciphertext $c^*$ to the decryption oracle and observe the response. If the adversary has access to another ciphertext $c$ that is known to encrypt to a specific plaintext $m$, they can compare $c^*$ with $c$. If $c^* = c$, then $c^*$ must encrypt to $m$. This allows the adversary to link ciphertexts to plaintexts, violating the indistinguishability property required for IND-CCA security.

4. **IND-CCA Security:** The IND-CCA security notion requires that an adversary cannot distinguish between the encryptions of two plaintexts of their choice, even when they have access to a decryption oracle. A deterministic encryption scheme fails to meet this requirement because the adversary can use the decryption oracle to link ciphertexts to plaintexts, thereby distinguishing between the encryptions of different plaintexts.

### Conclusion

Therefore, a PKE scheme in which the encryption algorithm is deterministic cannot be IND-CCA secure. The determinism of the encryption scheme allows an adversary to exploit the decryption oracle and violate the indistinguishability property, making the scheme vulnerable to chosen ciphertext attacks.