# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question D: Sketch Proof of EtM Construction's Generic Security

### Security Assumptions

We make the following security assumptions about the component schemes:

1. **Symmetric Encryption Scheme (Enc, Dec)**: We assume that the symmetric encryption scheme is secure under indistinguishability under chosen plaintext attacks (IND-CPA). This means that an adversary cannot distinguish between the encryptions of two different plaintexts of its choice.

2. **MAC Scheme (Tag, Vfy)**: We assume that the MAC scheme is secure under integrity of ciphertext attacks (INT-CTXT). This means that an adversary cannot generate a valid MAC tag for a ciphertext it hasn't seen before.

### Sketch Proof of EtM Construction's Generic Security

The EtM (Encrypt-then-MAC) construction involves the following steps:

1. **Encryption**: Given a plaintext \[ m \], compute the ciphertext \[ c = \text{Enc}_{k_E}(m) \].
2. **MAC Generation**: Compute the MAC tag \[ t = \text{Tag}_{k_M}(c) \].
3. **Authenticated Ciphertext**: The authenticated ciphertext is \[ (c, t) \].

We need to show that the EtM construction is generically secure as an AE scheme, meaning it provides both IND-CPA and INT-CTXT security under the given assumptions.

#### IND-CPA Security

To prove that the EtM construction is IND-CPA secure, consider an adversary \[ \mathcal{A} \] that attempts to distinguish between the encryptions of two plaintexts \[ m_0 \] and \[ m_1 \]. The adversary's advantage in this game is defined as:

\[
\text{Adv}_{\mathcal{A}}^{\text{IND-CPA}}\left(\text{EtM}\right) = \left|\text{Pr}\left[b' = b\right] - \frac{1}{2}\right|\n\]

where \[ b \] is the random bit chosen to encrypt \[ m_b \], and \[ b' \] is the adversary's guess.

**Proof Sketch**\n\n1. **Indistinguishability of Ciphertexts**: Since the encryption scheme is IND-CPA secure, the ciphertext \[ c \] reveals no information about the plaintext \[ m \]. Therefore, the adversary cannot distinguish between the ciphertexts of \[ m_0 \] and \[ m_1 \] based on \[ c \].

2. **MAC Independence**: The MAC is applied after encryption, so it does not affect the indistinguishability property. The MAC tag \[ t \] is computed on the ciphertext \[ c \], and since \[ c \] is indistinguishable, \[ t \] also does not reveal any information about the plaintext.

3. **Combined Security**: The combination of the IND-CPA secure encryption scheme and the MAC scheme ensures that the authenticated ciphertext \[ (c, t) \] is also indistinguishable. Therefore, the adversary cannot achieve a non-negligible advantage in the IND-CPA game.

Thus, the EtM construction is IND-CPA secure under the assumption that the underlying encryption scheme is IND-CPA secure.

#### INT-CTXT Security

To prove that the EtM construction is INT-CTXT secure, consider an adversary \[ \mathcal{A} \] that attempts to generate a valid authenticated ciphertext \[ (c^\*, t^\*) \] for a plaintext \[ m^\* \] it hasn't seen before. The adversary's advantage in this game is defined as the probability that it wins the game:

\[
\text{Adv}_{\mathcal{A}}^{\text{INT-CTXT}}\left(\text{EtM}\right) = \text{Pr}\left[\text{Adversary wins}\right]\n\]

**Proof Sketch**\n\n1. **Integrity of Ciphertexts**: Since the MAC scheme is INT-CTXT secure, the adversary cannot generate a valid MAC tag \[ t^\* \] for a ciphertext \[ c^\* \] it hasn't seen before. This means that any attempt to forge an authenticated ciphertext will result in an invalid MAC tag.

2. **Encryption Independence**: The encryption scheme ensures that the ciphertext \[ c \] is a secure encryption of the plaintext \[ m \]. Even if the adversary modifies the ciphertext, the MAC verification will fail during decryption because the MAC tag \[ t \] is computed on the original ciphertext \[ c \].

3. **Combined Security**: The combination of the INT-CTXT secure MAC scheme and the encryption scheme ensures that the authenticated ciphertext \[ (c, t) \] is also secure against integrity attacks. Therefore, the adversary cannot achieve a non-negligible advantage in the INT-CTXT game.

Thus, the EtM construction is INT-CTXT secure under the assumption that the underlying MAC scheme is INT-CTXT secure.

### Conclusion

The EtM construction is generically secure as an AE scheme under the security assumptions that the underlying symmetric encryption scheme is IND-CPA secure and the MAC scheme is INT-CTXT secure. This means that the EtM construction provides both confidentiality and integrity guarantees, making it a secure choice for authenticated encryption.