```markdown
# Problem 2, Question A: Definitions of IND-CPA and INT-CTXT Security

## Indistinguishability under Chosen Plaintext Attacks (IND-CPA)

IND-CPA security is a notion of security for encryption schemes that ensures an adversary cannot distinguish between the encryptions of two chosen plaintexts. The security experiment for IND-CPA is defined as follows:

1. The adversary $\mathcal{A}$ chooses two plaintexts $m_0$ and $m_1$ of equal length.
2. A random bit $b \in \{0, 1\}$ is chosen, and the adversary is given the encryption of $m_b$.
3. The adversary outputs a bit $b'$ and wins the game if $b' = b$.

The adversary's advantage in this game is defined as:

$$
\text{Adv}_{\mathcal{A}, \Pi}^{\text{ind-cpa}} = \left| \Pr[b' = b] - \frac{1}{2} \right|
$$

An encryption scheme $\Pi$ is said to be IND-CPA secure if for all probabilistic polynomial-time adversaries $\mathcal{A}$, the advantage $\text{Adv}_{\mathcal{A}, \Pi}^{\text{ind-cpa}}$ is negligible (i.e., smaller than any non-negligible function).

## Integrity of Ciphertexts (INT-CTXT)

INT-CTXT security is a notion of security for encryption schemes that ensures an adversary cannot create a valid ciphertext for a plaintext of their choice. The security experiment for INT-CTXT is defined as follows:

1. The adversary $\mathcal{A}$ is given access to an encryption oracle $\mathcal{E}_k(\cdot)$ for a random key $k$.
2. The adversary queries the oracle with plaintexts of their choice and receives the corresponding ciphertexts.
3. The adversary outputs a ciphertext $c^*$ and wins the game if $c^*$ is a valid ciphertext for some plaintext $m^*$ that the adversary did not query to the encryption oracle.

The adversary's advantage in this game is defined as the probability that the adversary wins the game:

$$
\text{Adv}_{\mathcal{A}, \Pi}^{\text{int-ctxt}} = \Pr[\mathcal{A} \text{ wins the game}]
$$

An encryption scheme $\Pi$ is said to be INT-CTXT secure if for all probabilistic polynomial-time adversaries $\mathcal{A}$, the advantage $\text{Adv}_{\mathcal{A}, \Pi}^{\text{int-ctxt}}$ is negligible.

## Authenticated Encryption (AE)

An authenticated encryption (AE) scheme is said to be secure if it is both IND-CPA secure and INT-CTXT secure. This means that an adversary cannot distinguish between the encryptions of two chosen plaintexts, and cannot create a valid ciphertext for a plaintext of their choice.
```
