# Problem 2D: Sketch Proof of EtM Construction's Generic Security

## Security Assumptions

Before providing the sketch proof, we need to state the security assumptions about the component schemes:

1. **Symmetric Encryption Scheme**:
   - The encryption scheme $ E = (KGen_E, Enc, Dec)$ is IND-CPA secure. This means that an adversary cannot distinguish between the encryptions of two different plaintexts of its choice.
   - The encryption scheme is deterministic or semantically secure, ensuring that the same plaintext encrypts to the same ciphertext under the same key.

2. **MAC Scheme**:
   - The MAC scheme $ M = (KGen_M, Tag, Vfy)$ is existentially unforgeable under chosen message attacks (EUFMAC). This means that an adversary cannot produce a valid MAC tag for a new message that it has not queried before, even after seeing the MAC tags of other messages.

## Sketch Proof

We need to show that the EtM construction provides both IND-CPA security and INT-CTXT security, assuming the underlying encryption and MAC schemes meet the security assumptions stated above.

### IND-CPA Security

1. **Adversary's Goal**: The adversary's goal is to distinguish between the encryptions of two plaintexts $ M_0$ and $ M_1$ of its choice.

2. **Challenge Phase**:
   - The adversary submits two plaintexts $ M_0$ and $ M_1$ of equal length to the challenger.
   - The challenger flips a fair coin $ b \in \{0, 1\}$ and computes the ciphertext $ C = Enc(K_E, M_b)$.
   - The challenger then computes the MAC tag $ T = Tag(K_M, C)$ and returns the pair $ (C, T)$ to the adversary.

3. **Adversary's Advantage**:
   - To distinguish between the encryptions, the adversary needs to relate the MAC tag $ T$ to the plaintext $ M_b$.
   - However, since the MAC scheme is EUFMAC secure, the adversary cannot derive any information about the plaintext from the MAC tag alone.
   - The encryption scheme is IND-CPA secure, so the ciphertext $ C$ does not leak any information about the plaintext $ M_b$.

4. **Conclusion**: The adversary's advantage in distinguishing between the encryptions of $ M_0$ and $ M_1$ is negligible, assuming the underlying encryption and MAC schemes are secure. Therefore, the EtM construction is IND-CPA secure.

### INT-CTXT Security

1. **Adversary's Goal**: The adversary's goal is to produce a valid ciphertext $ C^*$ with a corresponding tag $ T^*$ that the decryption algorithm accepts as valid, but $ C^*$ was not produced by the encryption algorithm.

2. **Query Phase**:
   - The adversary can query the encryption oracle with plaintexts of its choice and receive the corresponding ciphertexts and MAC tags.
   - The adversary can also query the decryption oracle with ciphertexts and MAC tags of its choice and receive the corresponding plaintexts or an error message.

3. **Forgery Attempt**:
   - To forge a valid ciphertext $ C^*$ with a corresponding tag $ T^*$, the adversary needs to produce a pair $ (C^*, T^*)$ that the decryption algorithm accepts as valid.
   - Since the MAC scheme is EUFMAC secure, the adversary cannot produce a valid MAC tag $ T^*$ for a ciphertext $ C^*$ that it has not queried before.
   - The encryption scheme is secure, so the adversary cannot derive any information about the plaintext from the ciphertext alone.

4. **Conclusion**: The adversary's advantage in forging a valid ciphertext is negligible, assuming the underlying encryption and MAC schemes are secure. Therefore, the EtM construction is INT-CTXT secure.

### Summary

- **IND-CPA Security**: The EtM construction is IND-CPA secure because the MAC tag does not leak any information about the plaintext, and the encryption scheme is IND-CPA secure.
- **INT-CTXT Security**: The EtM construction is INT-CTXT secure because the MAC scheme is EUFMAC secure, and the encryption scheme is secure.

By combining these two security notions, we can conclude that the EtM construction is generically secure as an authenticated encryption scheme, assuming the underlying encryption and MAC schemes meet the stated security assumptions.