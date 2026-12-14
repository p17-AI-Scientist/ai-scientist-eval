```markdown
# Problem 3, Question C

## Deterministic Encryption and IND-CCA Security

A public key encryption (PKE) scheme in which the encryption algorithm \( \text{Enc} \) is deterministic cannot be secure under the indistinguishability under chosen ciphertext attack (IND-CCA) notion. Here's why:

1. **Deterministic Encryption**: In a deterministic encryption scheme, the same plaintext message \( m \) always encrypts to the same ciphertext \( c \) under the same public key \( PK \). That is, \( \text{Enc}_{PK}(m) = c \) for all encryptions of \( m \).

2. **IND-CCA Security Game**: In the IND-CCA security game, the adversary can make decryption queries on chosen ciphertexts. If the encryption scheme is deterministic, the adversary can exploit this property to break the security of the scheme.

3. **Attack Scenario**:
   - The adversary submits two equal-length plaintext messages \( m_0 \) and \( m_1 \) to the challenger.
   - The challenger encrypts one of these messages, say \( m_b \), and returns the ciphertext \( c^* = \text{Enc}_{PK}(m_b) \).
   - The adversary can then submit \( c^* \) as a decryption query. Since the encryption is deterministic, the challenger will return \( m_b \) as the decryption of \( c^* \).
   - This allows the adversary to trivially determine the value of \( b \) by comparing the decrypted message with \( m_0 \) and \( m_1 \).

4. **Conclusion**: Because the adversary can always decrypt the challenge ciphertext \( c^* \) by submitting it as a decryption query, the adversary can perfectly distinguish between the encryptions of \( m_0 \) and \( m_1 \). This means that any deterministic PKE scheme can be broken in the IND-CCA security game, and thus cannot be IND-CCA secure.

Therefore, a PKE scheme with a deterministic encryption algorithm cannot achieve IND-CCA security.
```
