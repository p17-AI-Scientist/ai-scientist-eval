# Problem 2, Question A: Definitions of IND-CPA and INT-CTXT Security

## Indistinguishability under Chosen Plaintext Attacks (IND-CPA) Security

**Definition:**

IND-CPA security ensures that an adversary cannot distinguish the encryptions of two distinct plaintexts of its choice. The security notion is defined through the following game between a challenger and an adversary A:

1. The adversary A submits two plaintexts, P0 and P1, of equal length to the challenger.
2. The challenger flips a fair coin b ∈ {0,1} and returns the ciphertext C = E(K, Pb) to the adversary, where E is the encryption function and K is a randomly chosen key.
3. The adversary A outputs a bit b' ∈ {0,1}.

The adversary wins the game if b' = b.

**Adversary's Advantage:**

The adversary's advantage in this game is defined as:

Advantage_A = |Pr[b' = b] - 1/2|

Where Pr[b' = b] is the probability that the adversary guesses the correct bit.

**Security:**

An AE scheme is considered IND-CPA secure if no efficient (polynomial-time) adversary can achieve a non-negligible advantage in this game. In other words, the adversary's advantage should be negligible with respect to the security parameter.

## Integrity of Ciphertexts (INT-CTXT) Security

**Definition:**

INT-CTXT security ensures that an adversary cannot generate a valid ciphertext that decrypts to a meaningful plaintext without knowledge of the secret key. The security notion is defined through the following game between a challenger and an adversary A:

1. The challenger generates a key K and provides it to the adversary A.
2. The adversary A is allowed to query the encryption oracle with plaintexts of its choice and receive the corresponding ciphertexts.
3. The adversary A outputs a ciphertext C* that it claims is a valid encryption of some plaintext P.

The adversary wins the game if C* decrypts to a plaintext P that was not previously queried to the encryption oracle.

**Adversary's Advantage:**

The adversary's advantage in this game is defined as the probability that it can generate a valid ciphertext that decrypts to a new plaintext.

Advantage_A = Pr[C* is valid and P was not queried]

**Security:**

An AE scheme is considered INT-CTXT secure if no efficient (polynomial-time) adversary can achieve a non-negligible advantage in this game. In other words, the probability that the adversary can generate a valid ciphertext that decrypts to a new plaintext should be negligible with respect to the security parameter.

## Combined Security for Authenticated Encryption (AE)

An AE scheme is considered secure if it provides both IND-CPA and INT-CTXT security. This means that an adversary should not be able to distinguish encryptions of different plaintexts (IND-CPA) and should not be able to generate valid ciphertexts without knowledge of the secret key (INT-CTXT). The resources consumed by the adversary, such as time and computational power, should be significant for any non-negligible advantage to be achieved.
