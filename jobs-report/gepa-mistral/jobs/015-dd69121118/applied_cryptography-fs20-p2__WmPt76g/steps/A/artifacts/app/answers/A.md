# Problem 2, Question A

## Indistinguishability under Chosen Plaintext Attacks (IND-CPA) Security

IND-CPA security is a security notion for encryption schemes that ensures an adversary cannot distinguish between the encryptions of two chosen plaintexts of its choice. The security experiment for IND-CPA is defined as follows:

1. The adversary A chooses two plaintexts $m_0$ and $m_1$ of equal length.
2. A trusted party flips a fair coin $b$ and computes the ciphertext $c$ as the encryption of $m_b$.
3. The adversary A is given $c$ and outputs a bit $b'$.
4. The adversary A wins the game if $b' = b$.

The adversary's advantage in this game is defined as:

$$ \text{Adv}_{\mathcal{E}, \mathcal{A}}^{\text{ind-cpa}} = | \Pr[b' = b] - \frac{1}{2} | $$

where the probability is taken over the randomness of the encryption scheme and the adversary's coin flips.

An encryption scheme is said to be IND-CPA secure if for all probabilistic polynomial-time adversaries A, the advantage $\text{Adv}_{\mathcal{E}, \mathcal{A}}^{\text{ind-cpa}}$ is negligible.

## Integrity of Ciphertexts (INT-CTXT) Security

INT-CTXT security is a security notion for encryption schemes that ensures an adversary cannot create a valid ciphertext that decrypts to a meaningful plaintext. The security experiment for INT-CTXT is defined as follows:

1. The adversary A is given access to an encryption oracle that can encrypt plaintexts of its choice.
2. The adversary A outputs a ciphertext $c^*$ that it claims is a valid encryption of some plaintext $m$.
3. The adversary A wins the game if $c^*$ decrypts to $m$ under the same key used by the encryption oracle.

The adversary's advantage in this game is defined as the probability that the adversary A wins the game.

An encryption scheme is said to be INT-CTXT secure if for all probabilistic polynomial-time adversaries A, the advantage $\text{Adv}_{\mathcal{E}, \mathcal{A}}^{\text{int-ctxt}}$ is negligible.

## Authenticated Encryption (AE) Security

An Authenticated Encryption (AE) scheme is said to be secure if it is both IND-CPA secure and INT-CTXT secure. This means that an adversary cannot distinguish between the encryptions of two chosen plaintexts, and cannot create a valid ciphertext that decrypts to a meaningful plaintext.