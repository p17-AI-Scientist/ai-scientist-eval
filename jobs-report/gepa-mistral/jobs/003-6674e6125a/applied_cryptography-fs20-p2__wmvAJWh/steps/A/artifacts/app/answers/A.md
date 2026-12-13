### Definitions of Security Notions for Authenticated Encryption (AE)

#### 1. Indistinguishability under Chosen Plaintext Attacks (IND-CPA)

**Definition:**
IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice. The adversary is allowed to choose plaintexts and obtain their encryptions but should not be able to tell which plaintext corresponds to which ciphertext.

**Adversary's Advantage:**
The adversary's advantage in this context is defined as the difference between the probability that the adversary correctly guesses the challenge ciphertext and the probability of guessing correctly at random. Mathematically, it can be expressed as:

```math
\text{Adv}_{\mathcal{A}}^{IND-CPA}(E) = \left| \Pr[\mathcal{A}^{E}_{IND-CPA} = 1] - \frac{1}{2} \right|\n```

**Security Implication:**
An AE scheme is considered secure under IND-CPA if the adversary's advantage is negligible, meaning it is computationally infeasible for the adversary to distinguish between the encryptions of any two plaintexts of their choice, even with access to an encryption oracle.

#### 2. Integrity of Ciphertexts (INT-CTXT)

**Definition:**
INT-CTXT security ensures that an adversary cannot modify a ciphertext in a way that results in a valid decryption to a different plaintext. This security notion protects against forgery attacks where an adversary attempts to create or alter ciphertexts to deceive the recipient.

**Adversary's Advantage:**
The adversary's advantage in this context is defined as the probability that the adversary can forge a valid ciphertext that decrypts to a meaningful plaintext. Mathematically, it can be expressed as:

```math
\text{Adv}_{\mathcal{A}}^{INT-CTXT}(E) = \Pr[\mathcal{A}^{E}_{INT-CTXT} = 1]\n```

**Security Implication:**
An AE scheme is considered secure under INT-CTXT if the adversary's advantage is negligible, meaning it is computationally infeasible for the adversary to forge a valid ciphertext that decrypts to a meaningful plaintext, even with access to an encryption and decryption oracle.

### Diagrams

While I cannot create diagrams directly, I can describe them for clarity:

1. **IND-CPA Diagram:**
   - **Adversary:** Chooses two plaintexts $m_0$ and $m_1$ and sends them to the challenger.
   - **Challenger:** Flips a coin $b$ and returns the encryption of $m_b$ to the adversary.
   - **Adversary:** Attempts to guess the value of $b$ based on the ciphertext received.
   - **Success:** The adversary wins if they guess $b$ correctly.

2. **INT-CTXT Diagram:**
   - **Adversary:** Has access to an encryption oracle and can obtain ciphertexts for plaintexts of their choice.
   - **Adversary:** Attempts to create a new ciphertext $c^*$ that decrypts to a plaintext $m^*$ not previously encrypted.
   - **Success:** The adversary wins if they can produce a valid $c^*$ that decrypts to $m^*$.