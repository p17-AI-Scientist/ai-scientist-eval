# Answer to Question A

## Indistinguishability under Chosen Plaintext Attacks (IND-CPA)

IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice.

**Definition:**

1. **Adversary's Advantage:**
   - The adversary $\mathcal{A}$ is a probabilistic polynomial-time algorithm that interacts with an encryption oracle.
   - The adversary submits two plaintexts $m_0$ and $m_1$ of equal length to the challenger.
   - The challenger flips a fair coin $b \in \{0, 1\}$ and returns the encryption of $m_b$ to the adversary.
   - The adversary outputs a bit $b'$ and wins if $b' = b$.

2. **Advantage Function:**
   $$\n   \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{ind-cpa}} = \left| \Pr[b' = b] - \frac{1}{2} \right|\n   $$\n   where the probability is taken over the coin tosses of the adversary and the challenger.

3. **Security Definition:**
   - An encryption scheme $\Pi$ is IND-CPA secure if for all probabilistic polynomial-time adversaries $\mathcal{A}$, the advantage $\text{Adv}\_{\mathcal{A}, \Pi}\^{\text{ind-cpa}}$ is negligible.

## Integrity of Ciphertexts (INT-CTXT)

INT-CTXT security ensures that an adversary cannot generate a valid ciphertext for a plaintext that was not previously encrypted.

**Definition:**

1. **Adversary's Advantage:**
   - The adversary $\mathcal{A}$ is a probabilistic polynomial-time algorithm that interacts with an encryption and decryption oracle.
   - The adversary submits a ciphertext $c$ to the decryption oracle.
   - The adversary wins if the decryption oracle returns a plaintext $m$ that was not previously encrypted by the encryption oracle.

2. **Advantage Function:**
   $$\n   \text{Adv}\_{\mathcal{A}, \Pi}\^{\text{int-ctxt}} = \Pr[\text{Decryption Oracle returns a valid plaintext for a forged ciphertext}]\n   $$\n   where the probability is taken over the coin tosses of the adversary and the oracles.

3. **Security Definition:**
   - An encryption scheme $\Pi$ is INT-CTXT secure if for all probabilistic polynomial-time adversaries $\mathcal{A}$, the advantage $\text{Adv}\_{\mathcal{A}, \Pi}\^{\text{int-ctxt}}$ is negligible.

## Combined Security for Authenticated Encryption (AE)

An AE scheme is secure if it simultaneously satisfies both IND-CPA and INT-CTXT security notions. This means that the adversary's advantage in distinguishing encryptions or forging ciphertexts is negligible, ensuring both confidentiality and integrity of the encrypted data.