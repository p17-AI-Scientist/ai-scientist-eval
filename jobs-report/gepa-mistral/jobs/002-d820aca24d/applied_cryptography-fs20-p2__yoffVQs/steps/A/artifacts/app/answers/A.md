# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question A (4 points)

### Definitions

#### Indistinguishability under Chosen Plaintext Attacks (IND-CPA) Security

IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice. The security notion is defined using the following experiment:

1. The adversary $\mathcal{A}$ chooses two plaintexts $m_0$ and $m_1$ of equal length.
2. A bit $b \xleftarrow{\$}\\\{0,1\\\}$ is chosen uniformly at random.
3. The adversary receives the encryption of $m_b$ under the key $k$ and outputs a bit $b'$. 
4. The adversary wins if $b' = b$.

The adversary's advantage is defined as:

$$\text{Adv}_{\mathcal{A}}^{\text{IND-CPA}}(\Pi) = |\text{Pr}[b' = b] - \frac{1}{2}|$

An AE scheme is considered secure if the adversary's advantage is negligible, even when the adversary is given access to an encryption oracle.

#### Integrity of Ciphertexts (INT-CTXT) Security

INT-CTXT security ensures that an adversary cannot generate a valid ciphertext for a plaintext of their choice that was not produced by the legitimate encryption algorithm. The security notion is defined using the following experiment:

1. The adversary $\mathcal{A}$ is given access to an encryption oracle.
2. The adversary outputs a ciphertext $c^*$ and a plaintext $m^*$.
3. The adversary wins if $c^*$ is a valid decryption of $m^*$ and $c^*$ was not produced by the encryption oracle.

The adversary's advantage is defined as:

$$\text{Adv}_{\mathcal{A}}^{\text{INT-CTXT}}(\Pi) = \text{Pr}[\text{Valid}(c^*, m^*)]$

An AE scheme is considered secure if the adversary's advantage is negligible, even when the adversary is given access to an encryption oracle.

## Resources Consumed by the Adversary

For an AE scheme to be secure, the resources consumed by the adversary must be significant. This includes the number of queries the adversary makes to the encryption oracle, the running time of the adversary, and the probability of the adversary winning the security experiment. In practice, an AE scheme is considered secure if the adversary's advantage is negligible and the resources consumed by the adversary are beyond the reach of any practical attacker.