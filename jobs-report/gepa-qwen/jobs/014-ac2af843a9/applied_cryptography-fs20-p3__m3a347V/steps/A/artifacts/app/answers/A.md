# Problem 3A — Public-Key Encryption: Algorithms and Correctness

## The Three Algorithms of a PKE Scheme

A public-key encryption (PKE) scheme is defined as a triple of algorithms **Π = (KGen, Enc, Dec)**, typically operating over a message space $\mathcal{M}$ and a ciphertext space $\mathcal{C}$. Each algorithm is specified below.

---

### 1. KGen — Key Generation Algorithm

- **Input:** A security parameter $\lambda$ (given in unary as $1^\lambda$, or equivalently an integer $n$ representing the key size).
- **Output:** A public key $\mathsf{pk}$ and a corresponding private (secret) key $\mathsf{sk}$.
- **Formally:**
  $$
  (\mathsf{pk}, \mathsf{sk}) \xleftarrow{\ } \text{KGen}(1^\lambda)
  $$
- **Function:** The key generation algorithm is a probabilistic (or deterministic) algorithm that produces a *key pair* consisting of a public key and a private key. The public key $\mathsf{pk}$ may be distributed openly to any party wishing to send an encrypted message to the key owner, while the private key $\mathsf{sk}$ must be kept secret by its owner. The security of the scheme relies on the computational infeasibility of deriving $\mathsf{sk}$ from $\mathsf{pk}$.

---

### 2. Enc — Encryption Algorithm

- **Input:** A public key $\mathsf{pk}$ and a plaintext message $m \in \mathcal{M}$ (where $\mathcal{M}$ is the message space).
- **Output:** A ciphertext $c \in \mathcal{C}$ (where $\mathcal{C}$ is the ciphertext space).
- **Formally:**
  $$
  c \xleftarrow{\ } \text{Enc}_{\mathsf{pk}}(m)
  $$
- **Function:** The encryption algorithm takes the sender's knowledge of the receiver's public key and the plaintext message to be transmitted, and produces a ciphertext that hides the content of the original message from anyone who does not possess the corresponding private key. The algorithm may be probabilistic (as in RSA-OAEP or ElGamal), meaning that encrypting the same message $m$ with the same public key $\mathsf{pk}$ can yield different ciphertexts on different executions. Deterministic encryption is also possible (e.g., textbook RSA) but is generally discouraged for security reasons.

---

### 3. Dec — Decryption Algorithm

- **Input:** A private key $\mathsf{sk}$ and a ciphertext $c \in \mathcal{C}$.
- **Output:** A plaintext message $m \in \mathcal{M}$, or a special failure symbol $\perp$ indicating that $c$ is not a valid ciphertext for the key $\mathsf{sk}$.
- **Formally:**
  $$
  m = \text{Dec}_{\mathsf{sk}}(c)
  $$
- **Function:** The decryption algorithm allows the holder of the private key to recover the original plaintext from a ciphertext. A well-designed PKE scheme guarantees that any ciphertext produced by the corresponding encryption algorithm will decrypt successfully, while invalid or adversarially constructed ciphertexts will either decrypt to $\perp$ or to a meaningless value.

---

## Correctness of a PKE Scheme

The **correctness** (or **soundness**) of a PKE scheme means that the decryption algorithm, given the correct private key, always recovers the original plaintext from an encryption produced by the corresponding public key.

### Formal Definition

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is **correct** if for every security parameter $\lambda \in \mathbb{N}$:

$$
\Pr\Big[\,(\mathsf{pk}, \mathsf{sk}) \xleftarrow{\ } \text{KGen}(1^\lambda);\; m \xleftarrow{\ } \mathcal{M};\; c \xleftarrow{\ } \text{Enc}_{\mathsf{pk}}(m);\; \text{Dec}_{\mathsf{sk}}(c) \neq m\,\Big] \leq \text{negl}(\lambda)
$$

where the probability is taken over the internal randomness of KGen, Enc, and the sampling of $m$ from $\mathcal{M}$, and $\text{negl}(\lambda)$ denotes a negligible function in $\lambda$.

### Two Variants

1. **Perfect (or exact) correctness:** The error probability is exactly zero for all $\lambda$:
   $$
   \forall \lambda,\; \forall (\mathsf{pk}, \mathsf{sk}) \leftarrow \text{KGen}(1^\lambda),\; \forall m \in \mathcal{M}:\; \text{Dec}_{\mathsf{sk}}(\text{Enc}_{\mathsf{pk}}(m)) = m
   $$

2. **Statistical (or negligible-error) correctness:** The decryption fails with at most a negligible probability:
   $$
   \Pr[\text{Dec}_{\mathsf{sk}}(\text{Enc}_{\mathsf{pk}}(m)) \neq m] \leq \text{negl}(\lambda)
   $$

### Intuitive Explanation

Correctness ensures that the encryption and decryption operations are **consistent inverses** of each other (under the corresponding keys). In other words, encrypting a message and then decrypting it with the right key must yield the original message back. Without correctness, the scheme would be unusable — legitimate users would be unable to reliably recover their own encrypted messages. Correctness is a *basic functional requirement*; security properties (such as indistinguishability under chosen-plaintext attack, IND-CPA) are *additional* requirements that ensure confidentiality against adversaries.

---

*In the context of RSA specifically (the broader problem context): RSA satisfies perfect correctness, since for any validly generated RSA key pair $(n, e, d)$ and any message $m \in \mathbb{Z}_n$, the mathematical identity $(m^e \bmod n)^d \bmod n = m$ holds.*
