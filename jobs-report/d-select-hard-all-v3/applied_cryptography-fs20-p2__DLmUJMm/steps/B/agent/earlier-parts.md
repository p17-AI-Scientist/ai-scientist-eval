# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question A (4 points)

Security for AE schemes is defined in terms of the combination of two security notions: indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security). Give definitions of these two security notions, using diagrams to illustrate your answer if you wish. In each case, define the adversary’s advantage, and state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question A: Definitions of IND-CPA and INT-CTXT Security

### Indistinguishability under Chosen Plaintext Attacks (IND-CPA) Security

IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice. The security notion is defined using the following experiment:

1. The adversary $\mathcal{A}$ chooses two plaintexts $m_0$ and $m_1$ of equal length.
2. A random bit $b \in \{0,1\}$ is chosen, and the adversary receives the encryption of $m_b$ under the key $k$.
3. The adversary outputs a bit $b'$, and wins if $b' = b$.

The adversary's advantage is defined as:

$$\text{Adv}_{\mathcal{A}}^{\text{IND-CPA}}(\mathcal{E}) = |\text{Pr}[b' = b] - \frac{1}{2}|$

An AE scheme is considered IND-CPA secure if no efficient adversary can achieve a non-negligible advantage in this game.

### Integrity of Ciphertexts (INT-CTXT) Security

INT-CTXT security ensures that an adversary cannot generate a valid ciphertext for a plaintext of their choice. The security notion is defined using the following experiment:

1. The adversary $\mathcal{A}$ is given access to an encryption oracle under the key $k$.
2. The adversary generates a ciphertext $c^*$ and wins if it is accepted as valid and decrypts to a plaintext $m^*$ that was not queried to the encryption oracle.

The adversary's advantage is defined as the probability that the adversary wins the game:

$$\text{Adv}_{\mathcal{A}}^{\text{INT-CTXT}}(\mathcal{E}) = \text{Pr}[\text{Adversary wins}]$

An AE scheme is considered INT-CTXT secure if no efficient adversary can achieve a non-negligible advantage in this game.

## Resources Consumed by the Adversary

For an AE scheme to be secure, the resources consumed by the adversary (e.g., time, computational power) must be significant enough that the scheme remains secure in practice. This means that the adversary should not be able to break the security of the scheme with feasible resources, ensuring the practical security of the AE scheme.
