# Problem 3, Question A — Public Key Encryption (PKE) Scheme

A **public key encryption (PKE) scheme** is a triple of algorithms $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$, each defined as follows.

---

## 1. Key Generation — $\text{KGen}$

**Function:** The key generation algorithm $\text{KGen}$ takes as input a security parameter $1^\lambda$ (or equivalently $n$, where $n$ denotes the intended key size) and produces a **public–secret key pair** $(pk, sk)$:

$$
(pk, sk) \leftarrow \text{KGen}(1^\lambda)
$$

The algorithm is probabilistic (randomized). The **public key** $pk$ is intended to be openly distributed, while the **secret key** $sk$ must be kept private by its owner. The security of the scheme relies on the computational infeasibility of deriving $sk$ from $pk$.

---

## 2. Encryption — $\text{Enc}$

**Function:** The encryption algorithm $\text{Enc}$ takes as input the public key $pk$ and a **plaintext** message $m$ from the message space $\mathcal{M}$, and produces a **ciphertext** $c$ in the ciphertext space $\mathcal{C}$:

$$
c \leftarrow \text{Enc}_{pk}(m)
\quad\text{or equivalently}\quad
c \leftarrow \text{Enc}(pk, m)
$$

The algorithm is probabilistic — it uses fresh randomness for each encryption. This semantic security ensures that encrypting the same message twice yields different ciphertexts, preventing an adversary from detecting repetitions.

---

## 3. Decryption — $\text{Dec}$

**Function:** The decryption algorithm $\text{Dec}$ takes as input the secret key $sk$ and a **ciphertext** $c \in \mathcal{C}$, and outputs either a **plaintext** message $m \in \mathcal{M}$ or a special symbol $\bot$ (reject / invalid):

$$
m \leftarrow \text{Dec}_{sk}(c)
\quad\text{or equivalently}\quad
m \leftarrow \text{Dec}(sk, c)
$$

The output $\bot$ indicates that the input is not a valid ciphertext for the given secret key (e.g., tampered or malformed).

---

## 4. Correctness of a PKE Scheme

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is said to be **correct** if the decryption of an honestly encrypted plaintext always recovers the original message. Formally, for every security parameter $\lambda$ and for every message $m \in \mathcal{M}_\lambda$,

$$
\Pr\Big[\, \text{Dec}_{sk}\big(\text{Enc}_{pk}(m)\big) = m \;\big|\; (pk, sk) \leftarrow \text{KGen}(1^\lambda) \,\Big] = 1
$$

The probability is taken over the random coins used by $\text{KGen}$ and $\text{Enc}$. In words:

1. A key pair $(pk, sk)$ is generated honestly via $\text{KGen}(1^\lambda)$.
2. The plaintext $m$ is encrypted honestly via $\text{Enc}_{pk}(m)$.
3. The ciphertext is decrypted honestly via $\text{Dec}_{sk}(\cdot)$.
4. The result equals the original message $m$ with **probability 1**.

Some definitions relax correctness to a **negligible** error probability:

$$
\Pr\Big[\, \text{Dec}_{sk}\big(\text{Enc}_{pk}(m)\big) \neq m \,\Big] \le \text{negl}(\lambda)
$$

This relaxation is called **perfect correctness** (error = 0) versus **soundness / statistical correctness** (negligible error). For RSA, the correctness follows from the mathematical properties of modular exponentiation and Euler's theorem — specifically, that $c^d \equiv m \pmod N$ whenever $c \equiv m^e \pmod N$ and $d \cdot e \equiv 1 \pmod{\varphi(N)}$.

---

## Summary

| Algorithm | Input | Output | Role |
|-----------|-------|--------|------|
| $\text{KGen}(1^\lambda)$ | Security parameter | Key pair $(pk, sk)$ | Generates public and secret keys |
| $\text{Enc}_{pk}(m)$ | Public key $pk$, message $m \in \mathcal{M}$ | Ciphertext $c \in \mathcal{C}$ | Encrypts plaintext using the public key |
| $\text{Dec}_{sk}(c)$ | Secret key $sk$, ciphertext $c \in \mathcal{C}$ | Message $m \in \mathcal{M}$ or $\bot$ | Recovers plaintext using the secret key |

**Correctness** guarantees that $\text{Dec}_{sk}(\text{Enc}_{pk}(m)) = m$ for all $m$, i.e., the scheme never erroneously rejects a legitimately encrypted message.
