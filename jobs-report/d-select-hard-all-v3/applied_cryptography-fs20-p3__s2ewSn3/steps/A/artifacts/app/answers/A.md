# Problem 3, Question A — Public-Key Encryption (PKE) Scheme

## 1. Description of the Three Algorithms

A **public-key encryption (PKE) scheme** is a triple of polynomial-time algorithms $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ defined over a message space $\mathcal{M}$, a ciphertext space $\mathcal{C}$, and a key space $\mathcal{K} = \mathcal{K}_{\text{pk}} \times \mathcal{K}_{\text{sk}}$, as follows:

---

### 1.1 Key Generation — $\text{KGen}(1^\lambda)$

**Function:** The key generation algorithm takes a security parameter $\lambda$ (given in unary, i.e., the string $1^\lambda$) as input, and outputs a **public key** $pk$ and a corresponding **secret (private) key** $sk$.

$$\text{KGen}(1^\lambda) \rightarrow (pk, sk)$$

- The **public key** $pk \in \mathcal{K}_{\text{pk}}$ is intended to be publicly available to anyone wishing to encrypt a message.
- The **secret key** $sk \in \mathcal{K}_{\text{sk}}$ must be kept private by the intended recipient.
- The algorithm is probabilistic in general (it may use internal randomness), though for some schemes it is deterministic.

---

### 1.2 Encryption — $\text{Enc}_{pk}(m)$

**Function:** The encryption algorithm takes a **public key** $pk$ and a **plaintext message** $m \in \mathcal{M}$ as inputs, and outputs a **ciphertext** $c \in \mathcal{C}$.

$$\text{Enc}_{pk}(m) \rightarrow c$$

- The algorithm is typically **probabilistic** (i.e., randomized): encrypting the same message $m$ twice with the same public key $pk$ may yield different ciphertexts. This property is essential for achieving security notions such as IND-CPA (indistinguishability under chosen-plaintext attack).
- Any party who knows $pk$ can compute the encryption, which is why public-key encryption is useful in open, untrusted environments.

---

### 1.3 Decryption — $\text{Dec}_{sk}(c)$

**Function:** The decryption algorithm takes a **secret key** $sk$ and a **ciphertext** $c \in \mathcal{C}$ as inputs, and outputs either the original plaintext $m \in \mathcal{M}$ or a special symbol $\bot$ (denoting rejection/decryption failure).

$$\text{Dec}_{sk}(c) \rightarrow m \text{ or } \bot$$

- Only a party possessing the secret key $sk$ can perform decryption.
- The use of $\bot$ allows the scheme to detect malformed or tampered ciphertexts, which can be important for achieving stronger security notions such as IND-CCA2 (indistinguishability under adaptive chosen-ciphertext attack).

---

## 2. Correctness of a PKE Scheme

**Correctness** (also called **validity** or **soundness**) is a fundamental requirement that ensures the PKE scheme actually works as intended. It guarantees that an honest encryption followed by an honest decryption always recovers the original message.

### Formal Definition

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is **correct** if for every security parameter $\lambda$, and for every pair of messages $m \in \mathcal{M}$, the following holds with probability at least $1 - \text{negl}(\lambda)$ (i.e., with overwhelming probability):

1. **Perfect correctness:**
   $$\Pr\Big[(pk, sk) \xleftarrow{\$} \text{KGen}(1^\lambda);\; c \xleftarrow{\$} \text{Enc}_{pk}(m):\; \text{Dec}_{sk}(c) = m\Big] = 1$$

2. **Statistical correctness:**
   $$\Pr\Big[(pk, sk) \xleftarrow{\$} \text{KGen}(1^\lambda);\; c \xleftarrow{\$} \text{Enc}_{pk}(m):\; \text{Dec}_{sk}(c) = m\Big] \geq 1 - \text{negl}(\lambda)$$

where $\text{negl}(\lambda)$ is a negligible function in $\lambda$, and the probability is taken over the randomness of $\text{KGen}$ and $\text{Enc}$.

### Intuition

In words, correctness means: *if Alice encrypts a message $m$ using Bob's public key $pk$, and Bob then decrypts the resulting ciphertext $c$ using his secret key $sk$, then Bob is guaranteed (or almost guaranteed) to recover $m$.*

Correctness is a **prerequisite** for any useful encryption scheme. A scheme that is perfectly secure but decrypts to the wrong message is useless. In practice, well-known PKE schemes like RSA, ElGamal, and Diffie–Helllman-based constructions satisfy (at least) statistical correctness, and many (e.g., textbook RSA) satisfy perfect correctness.

---

*Note: In the context of RSA specifically, correctness follows from the algebraic properties of modular exponentiation — namely, that if $ed \equiv 1 \pmod{\lambda(n)}$ (or equivalently $\pmod{\phi(n)}$), then $(m^e)^d \equiv m \pmod{n}$ for all $m \in \mathbb{Z}_n$ (for proper padding and when $n$ is square-free, as is the case for RSA).*
