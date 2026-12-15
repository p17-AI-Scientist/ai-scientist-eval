# Problem 2D: Sketch Proof of EtM Generic Security

The EtM construction combines a symmetric encryption scheme and a MAC scheme to achieve authenticated encryption. The construction is as follows:

1. **Key Generation**:
   - Generate an encryption key $k_E$ using $KGen_E$.
   - Generate a MAC key $k_M$ using $KGen_M$.

2. **Encryption**:
   - Encrypt the plaintext $m$ using the encryption key $k_E$ to get the ciphertext $c = \text{Enc}(k_E, m)$.
   - Compute the MAC tag $t = \text{Tag}(k_M, c)$ on the ciphertext $c$.
   - The final ciphertext is $(c, t)$.

3. **Decryption**:
   - Verify the MAC tag $t$ on the ciphertext $c$ using the MAC key $k_M$.
   - If the verification fails, output $\bot$.
   - If the verification succeeds, decrypt the ciphertext $c$ using the encryption key $k_E$ to get the plaintext $m = \text{Dec}(k_E, c)$.

## Security Assumptions

1. **Symmetric Encryption Scheme**:
   - The encryption scheme is IND-CPA secure. This means that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice.

2. **MAC Scheme**:
   - The MAC scheme is INT-CTXT secure. This means that an adversary cannot generate a valid MAC tag for a new message without knowing the MAC key.

## Sketch Proof

To prove that the EtM construction is generically secure, we need to show that an adversary attacking the EtM scheme can be used to construct adversaries that attack either the underlying encryption scheme or the MAC scheme. If the EtM scheme can be broken, then either the encryption scheme or the MAC scheme can be broken, implying that the EtM construction is generically secure.

1. **IND-CPA Security**:
   - Suppose there exists an adversary $\mathcal{A}$ that can distinguish between the encryptions of two different plaintexts $m_0$ and $m_1$ using the EtM scheme.
   - We can construct an adversary $\mathcal{B}$ that uses $\mathcal{A}$ to attack the underlying encryption scheme.
   - $\mathcal{B}$ submits $m_0$ and $m_1$ to its own challenger and receives the encryption of $m_b$ for a random bit $b$.
   - $\mathcal{B}$ then simulates the EtM scheme for $\mathcal{A}$ by generating a random MAC key $k_M$, computing the MAC tag $t = \text{Tag}(k_M, c)$, and returning $(c, t)$ to $\mathcal{A}$.
   - If $\mathcal{A}$ can distinguish between the encryptions, $\mathcal{B}$ can use $\mathcal{A}$'s advantage to distinguish between the encryptions of $m_0$ and $m_1$, breaking the IND-CPA security of the encryption scheme.

2. **INT-CTXT Security**:
   - Suppose there exists an adversary $\mathcal{A}$ that can generate a valid MAC tag for a new message using the EtM scheme.
   - We can construct an adversary $\mathcal{B}$ that uses $\mathcal{A}$ to attack the underlying MAC scheme.
   - $\mathcal{B}$ simulates the EtM scheme for $\mathcal{A}$ by generating a random encryption key $k_E$, encrypting the plaintext $m$ to get the ciphertext $c = \text{Enc}(k_E, m)$, and returning $(c, t)$ to $\mathcal{A}$.
   - If $\mathcal{A}$ can generate a valid MAC tag for a new message, $\mathcal{B}$ can use $\mathcal{A}$'s advantage to generate a valid MAC tag for a new message, breaking the INT-CTXT security of the MAC scheme.

## Conclusion

The EtM construction is generically secure as an AE scheme under the assumptions that the underlying symmetric encryption scheme is IND-CPA secure and the MAC scheme is INT-CTXT secure. The sketch proof shows that breaking the EtM scheme implies breaking one of the underlying components, demonstrating the generic security of the construction.