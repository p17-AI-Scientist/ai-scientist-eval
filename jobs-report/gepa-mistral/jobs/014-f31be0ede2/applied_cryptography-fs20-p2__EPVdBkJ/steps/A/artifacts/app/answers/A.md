## Definitions

### Indistinguishability under Chosen Plaintext Attacks (IND-CPA)

**Definition:**
IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice. The adversary is allowed to query an encryption oracle with plaintexts of their choice, but they should not be able to tell which plaintext corresponds to a given ciphertext.

**Adversary's Advantage:**
The adversary's advantage in distinguishing between two plaintexts $m_0$ and $m_1$ is defined as:
$$ \text{Adv}_{\mathcal{A}}^{IND-CPA}(E) = |Pr[E_{0,1} = 1] - \frac{1}{2}| $$
where $E_{0,1}$ is the event that the adversary guesses correctly which plaintext was encrypted.

**Security:**
An AE scheme is considered IND-CPA secure if the adversary's advantage is negligible, meaning it is computationally infeasible for the adversary to distinguish between the encryptions of any two plaintexts, even with access to an encryption oracle.

### Integrity of Ciphertexts (INT-CTXT)

**Definition:**
INT-CTXT security ensures that an adversary cannot generate a valid ciphertext that decrypts to a meaningful plaintext without knowledge of the secret key. This protects against forgery attacks where an adversary tries to create fake ciphertexts that the recipient will accept as authentic.

**Adversary's Advantage:**
The adversary's advantage in forging a valid ciphertext is defined as:
$$ \text{Adv}_{\mathcal{A}}^{INT-CTXT}(E) = Pr[\text{Forge}] $$
where $\text{Forge}$ is the event that the adversary successfully generates a valid ciphertext that decrypts to a meaningful plaintext.

**Security:**
An AE scheme is considered INT-CTXT secure if the adversary's probability of successfully forging a valid ciphertext is negligible, meaning it is computationally infeasible for the adversary to create such a ciphertext without the secret key.

## Diagrams

### IND-CPA Security Diagram

```
Adversary (A)                  Encryption Oracle (E)
   |                             |
   |----- m0 -------------------->|
   |                             |
   |----- m1 -------------------->|
   |                             |
   |<---- c (encryption of m0 or m1)----
   |                             |
   |----- guess (0 or 1) -------->|
```

### INT-CTXT Security Diagram

```
Adversary (A)                  Encryption Oracle (E)
   |                             |
   |----- m0 -------------------->|
   |                             |
   |<---- c (encryption of m0)----
   |                             |
   |----- m1 -------------------->|
   |                             |
   |<---- c' (encryption of m1)----
   |                             |
   |----- forged ciphertext c* ---|
   |                             |
   |<---- decryption result (valid or invalid)----
```