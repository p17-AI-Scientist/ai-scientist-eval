## Sketch Proof of Generic Security for EtM Construction

**Security Assumptions:**
1. **IND-CPA Secure Encryption Scheme:** We assume that the symmetric encryption scheme used in the EtM construction is secure under the IND-CPA security notion. This means that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice, even with access to an encryption oracle.
2. **INT-CTXT Secure MAC Scheme:** We assume that the MAC scheme used in the EtM construction is secure under the INT-CTXT security notion. This means that an adversary cannot generate a valid MAC tag for a given plaintext without knowledge of the secret key, ensuring the integrity of the ciphertext.

**Proof Outline:**

1. **IND-CPA Security:**
   - Consider an adversary $\mathcal{A}$ trying to distinguish between the encryptions of two plaintexts $m_0$ and $m_1$ using the EtM construction.
   - The adversary can query an encryption oracle with plaintexts of their choice. The encryption oracle uses the symmetric encryption scheme to encrypt the plaintexts and then computes the MAC tag on the resulting ciphertexts.
   - Since the encryption scheme is IND-CPA secure, the adversary cannot distinguish between the encryptions of $m_0$ and $m_1$ based on the ciphertexts alone.
   - The MAC tag computed on the ciphertexts does not provide any additional information to the adversary, as the MAC scheme is assumed to be secure and does not leak information about the plaintexts.
   - Therefore, the adversary's advantage in distinguishing between the encryptions of $m_0$ and $m_1$ is negligible, ensuring the IND-CPA security of the EtM construction.

2. **INT-CTXT Security:**
   - Consider an adversary $\mathcal{A}$ trying to generate a valid ciphertext that decrypts to a meaningful plaintext without knowledge of the secret key using the EtM construction.
   - The adversary can query an encryption oracle to obtain ciphertexts and their corresponding MAC tags for plaintexts of their choice.
   - To forge a valid ciphertext, the adversary needs to generate a ciphertext $c'$ and a MAC tag $t'$ such that $Vfy(k_M, c', t')$ returns true.
   - Since the MAC scheme is INT-CTXT secure, the adversary cannot generate a valid MAC tag for a ciphertext without knowledge of the secret key.
   - Therefore, the adversary's probability of successfully forging a valid ciphertext is negligible, ensuring the INT-CTXT security of the EtM construction.

**Conclusion:**
The EtM construction is generically secure as an AE scheme under the assumptions that the symmetric encryption scheme is IND-CPA secure and the MAC scheme is INT-CTXT secure. The proof demonstrates that the adversary's advantage in distinguishing between encryptions and forging ciphertexts is negligible, ensuring both confidentiality and integrity.