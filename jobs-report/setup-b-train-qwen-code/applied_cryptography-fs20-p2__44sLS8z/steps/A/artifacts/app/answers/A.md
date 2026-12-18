# Problem 2A: Definitions of IND-CPA and INT-CTXT Security Notions

## IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two chosen plaintexts of their choice.

### Definition:

1. **Adversary's Advantage**:
   - The adversary \mathcal{A} is a probabilistic polynomial-time algorithm that interacts with an encryption oracle.
   - The adversary submits two plaintexts m_0 and m_1 of equal length to the challenger.
   - The challenger flips a fair coin b \in \{0,1\} and returns the encryption of m_b to the adversary.
   - The adversary outputs a bit b' and wins if b' = b.

2. **Advantage**:
   \n\n  \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{ind-cpa}} = \left| \Pr[b' = b] - \frac{1}{2} \right|\n\n  \nwhere the probability is taken over the coin tosses of the adversary and the challenger.

3. **Security**:
   - An AE scheme \Pi is IND-CPA secure if for all probabilistic polynomial-time adversaries \mathcal{A}, the advantage \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{ind-cpa}} is negligible (i.e., smaller than any non-negligible function).

### Diagram:

```
Adversary \mathcal{A}\n   |\n   v\nEncryption Oracle\n   |\n   v\nChallenger\n   |\n   v\n\mathcal{A} submits m_0, m_1\n   |\n   v\nChallenger encrypts m_b and returns c_b\n   |\n   v\n\mathcal{A} outputs b'\n```

## INT-CTXT Security (Integrity of Ciphertexts)

INT-CTXT security ensures that an adversary cannot generate a valid ciphertext for a plaintext of their choice that was not produced by the legitimate encryption algorithm.

### Definition:

1. **Adversary's Advantage**:
   - The adversary \mathcal{A} is a probabilistic polynomial-time algorithm that interacts with an encryption and decryption oracle.
   - The adversary can query the encryption oracle with plaintexts of their choice and receive the corresponding ciphertexts.
   - The adversary outputs a ciphertext c^* and a plaintext m^* that was not queried before.
   - The adversary wins if the decryption of c^* returns m^*.

2. **Advantage**:
   \n\n  \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{int-ctxt}} = \Pr[\text{Dec}(c^*) = m^*]\n\n  \nwhere the probability is taken over the coin tosses of the adversary and the challenger.

3. **Security**:
   - An AE scheme \Pi is INT-CTXT secure if for all probabilistic polynomial-time adversaries \mathcal{A}, the advantage \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{int-ctxt}} is negligible (i.e., smaller than any non-negligible function).

### Diagram:

```
Adversary \mathcal{A}\n   |\n   v\nEncryption Oracle\n   |\n   v\n\mathcal{A} queries encryption oracle with m_i\n   |\n   v\n\mathcal{A} receives c_i\n   |\n   v\n\mathcal{A} outputs c^*, m^*\n   |\n   v\nDecryption Oracle\n   |\n   v\n\mathcal{A} wins if \text{Dec}(c^*) = m^*\n```

## Summary

- **IND-CPA Security**: Ensures that an adversary cannot distinguish between the encryptions of two chosen plaintexts.
- **INT-CTXT Security**: Ensures that an adversary cannot generate a valid ciphertext for a plaintext of their choice that was not produced by the legitimate encryption algorithm.
