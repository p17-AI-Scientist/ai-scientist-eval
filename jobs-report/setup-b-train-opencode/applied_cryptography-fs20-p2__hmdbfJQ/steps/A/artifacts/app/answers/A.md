# Problem 2A: Definitions of IND-CPA and INT-CTXT Security

## IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice.

### Definition:

1. **Adversary's Advantage**:
   - The adversary A is a probabilistic polynomial-time algorithm that interacts with an encryption oracle.
   - The adversary submits two plaintext messages M0 and M1 of equal length to the challenger.
   - The challenger flips a fair coin b ∈ {0, 1} and returns the encryption of Mb, denoted as C = E(K, Mb), where K is a random key.
   - The adversary A outputs a bit b' and wins if b' = b.

2. **Advantage Function**:
   - The advantage of the adversary A in this game is defined as:
     ```
     Adv_{A}^{IND-CPA}(E) = |Pr[b' = b] - \frac{1}{2}|
     ```
   - This represents the probability that the adversary correctly guesses the challenge bit minus the probability of guessing it randomly.

3. **Security**:
   - An encryption scheme E is said to be IND-CPA secure if no probabilistic polynomial-time adversary A can achieve a non-negligible advantage in the above game.
   - Formally, for all probabilistic polynomial-time adversaries A, $Adv_{A}^{IND-CPA}(E)$ is negligible.

### Diagram:

```
Adversary A
   |
   v
Submit (M0, M1)
   |
   v
Challenger
   |
   v
Flip coin b ∈ {0, 1}
   |
   v
Return C = E(K, Mb)
   |
   v
Adversary A
   |
   v
Output b'
```

## INT-CTXT Security (Integrity of Ciphertexts)

INT-CTXT security ensures that an adversary cannot modify a ciphertext in a way that results in a valid decryption of a different plaintext.

### Definition:

1. **Adversary's Advantage**:
   - The adversary A is a probabilistic polynomial-time algorithm that interacts with an encryption and decryption oracle.
   - The adversary can query the encryption oracle with plaintexts of their choice and receive the corresponding ciphertexts.
   - The adversary then outputs a ciphertext C* that it claims is a valid encryption of a plaintext M* that it has not queried before.
   - The adversary wins if the decryption of C* under the same key K results in M*.

2. **Advantage Function**:
   - The advantage of the adversary A in this game is defined as:
     ```
     Adv_{A}^{INT-CTXT}(E) = Pr[D(K, C*) = M*]
     ```
   - This represents the probability that the adversary successfully forges a valid ciphertext.

3. **Security**:
   - An encryption scheme E is said to be INT-CTXT secure if no probabilistic polynomial-time adversary A can achieve a non-negligible advantage in the above game.
   - Formally, for all probabilistic polynomial-time adversaries A, $Adv_{A}^{INT-CTXT}(E)$ is negligible.

### Diagram:

```
Adversary A
   |
   v
Query Encryption Oracle with M1, M2, ..., Mn
   |
   v
Receive C1, C2, ..., Cn
   |
   v
Output (C*, M*)
   |
   v
Challenger
   |
   v
Check if D(K, C*) = M* and (C*, M*) not queried before
   |
   v
Adversary A wins if check passes
```

## Summary

- **IND-CPA Security**: Ensures that an adversary cannot distinguish between the encryptions of two different plaintexts.
- **INT-CTXT Security**: Ensures that an adversary cannot modify a ciphertext to result in a valid decryption of a different plaintext.

An AE scheme is secure if it provides both IND-CPA and INT-CTXT security, meaning that no probabilistic polynomial-time adversary can achieve a non-negligible advantage in either of the above games.