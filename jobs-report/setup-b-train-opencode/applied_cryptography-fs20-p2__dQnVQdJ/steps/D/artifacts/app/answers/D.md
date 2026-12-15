# Answer to Question D

## Security Assumptions

1. **Symmetric Encryption Scheme:**
   - The symmetric encryption scheme is IND-CPA secure. This means that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice.

2. **MAC Scheme:**
   - The MAC scheme is existentially unforgeable under chosen message attacks (EU-CMA). This means that an adversary cannot generate a valid MAC tag for a new message that was not previously authenticated.

## Sketch Proof of Generic Security for EtM

**Setup:**

- Let $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ be a symmetric encryption scheme that is IND-CPA secure.
- Let $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ be a MAC scheme that is EU-CMA secure.
- The EtM construction uses $\Pi_E$ to encrypt the plaintext and $\Pi_M$ to authenticate the ciphertext.

**Key Generation:**

- Generate a key $K_E$ for the encryption scheme using $\text{KGen}_E$.
- Generate a key $K_M$ for the MAC scheme using $\text{KGen}_M$.

**Encryption:**

- To encrypt a plaintext $m$, first encrypt it using the encryption scheme to get the ciphertext $c = \text{Enc}(K_E, m)$.
- Then, generate a MAC tag $\tau$ for the ciphertext $c$ using the MAC scheme: $\tau = \text{Tag}(K_M, c)$.
- The final ciphertext is $(c, \tau)$.

**Decryption and Verification:**

- To decrypt the ciphertext $(c, \tau)$, first verify the MAC tag $\tau$ for the ciphertext $c$ using the MAC scheme: $\text{Vfy}(K_M, c, \tau)$.
- If the verification fails, output $\bot$ (indicating an invalid ciphertext).
- If the verification succeeds, decrypt the ciphertext $c$ using the encryption scheme to get the plaintext $m = \text{Dec}(K_E, c)$.

**Security Proof:**

1. **IND-CPA Security:**
   - The IND-CPA security of the encryption scheme $\Pi_E$ ensures that an adversary cannot distinguish between the encryptions of two different plaintexts.
   - In the EtM construction, the plaintext is encrypted using $\Pi_E$, and the ciphertext is then authenticated using the MAC scheme.
   - Since the MAC scheme is EU-CMA secure, an adversary cannot generate a valid MAC tag for a new ciphertext that was not previously authenticated.
   - Therefore, the EtM construction inherits the IND-CPA security from the encryption scheme $\Pi_E$.

2. **INT-CTXT Security:**
   - The INT-CTXT security of the EtM construction follows from the EU-CMA security of the MAC scheme $\Pi_M$.
   - An adversary cannot generate a valid MAC tag for a new ciphertext that was not previously authenticated.
   - Even if the adversary can generate a valid ciphertext for a plaintext that was not previously encrypted, the MAC tag for the ciphertext will not be valid.
   - Therefore, the EtM construction ensures the integrity of the ciphertexts.

**Conclusion:**

The EtM construction is generically secure as an AE scheme, assuming that the underlying symmetric encryption scheme is IND-CPA secure and the MAC scheme is EU-CMA secure. The security of the EtM construction relies on the composition of the secure components, ensuring both confidentiality and integrity of the encrypted data.