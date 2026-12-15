# Problem 2A: Authenticated Encryption Security Notions

## IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice.

### Definition:

1. **Adversary's Advantage**:
   - The adversary \mathcal{A} is a probabilistic polynomial-time algorithm that interacts with an encryption oracle.
   - The adversary submits two plaintexts m_0 and m_1 of equal length to the challenger.
   - The challenger flips a fair coin b \in \{0, 1\} and returns the encryption of m_b to the adversary.
   - The adversary outputs a bit b' and wins if b' = b.

2. **Advantage Function**:
   \n\n   \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{ind-cpa}} = \left| \Pr[b' = b] - \frac{1}{2} \right|
   \n\n   where the probability is taken over the coin tosses of the adversary and the challenger.

3. **Security Definition**:
   - An AE scheme \Pi is IND-CPA secure if for all probabilistic polynomial-time adversaries \mathcal{A}, the advantage \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{ind-cpa}} is negligible (i.e., smaller than any non-negligible function).

### Diagram:

```
Adversary \mathcal{A}
   |
   v
Encryption Oracle
   |
   v
Challenger
   |
   v
\mathcal{A} submits m_0, m_1
   |
   v
Challenger flips coin b, returns c = \text{Enc}(m_b)
   |
   v
\mathcal{A} outputs b'
```

## INT-CTXT Security (Integrity of Ciphertexts)

INT-CTXT security ensures that an adversary cannot generate a valid ciphertext that decrypts to a meaningful plaintext.

### Definition:

1. **Adversary's Advantage**:
   - The adversary \mathcal{A} is a probabilistic polynomial-time algorithm that interacts with both an encryption oracle and a decryption oracle.
   - The adversary submits a ciphertext c to the decryption oracle.
   - The adversary wins if the decryption oracle returns a plaintext m that was not previously encrypted by the encryption oracle.

2. **Advantage Function**:
   \n\n   \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{int-ctxt}} = \Pr[\text{Dec}(c) = m \text{ and } c \text{ was not previously encrypted}]
   \n\n   where the probability is taken over the coin tosses of the adversary and the challenger.

3. **Security Definition**:
   - An AE scheme \Pi is INT-CTXT secure if for all probabilistic polynomial-time adversaries \mathcal{A}, the advantage \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{int-ctxt}} is negligible (i.e., smaller than any non-negligible function).

### Diagram:

```
Adversary \mathcal{A}
   |
   v
Encryption Oracle
   |
   v
Decryption Oracle
   |
   v
\mathcal{A} submits c
   |
   v
Decryption Oracle returns m
   |
   v
\mathcal{A} wins if c was not previously encrypted
```

## Summary

- **IND-CPA Security**: Ensures that an adversary cannot distinguish between the encryptions of two different plaintexts.
- **INT-CTXT Security**: Ensures that an adversary cannot generate a valid ciphertext that decrypts to a meaningful plaintext.

Both security notions are crucial for an AE scheme to be considered secure. The adversary's advantage in each case is defined in terms of the probability of the adversary succeeding in their attack, and the scheme is secure if this advantage is negligible.