# Question A: Public Key Encryption (PKE) Algorithms and Correctness

## Overview

A public key encryption (PKE) scheme is a tuple of three polynomial-time algorithms $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ that provides secure communication over an insecure channel by using a pair of mathematically linked keys: a public key and a private key.

---

## 1. KGen — Key Generation Algorithm

**Function:** $\text{KGen}$ is the key generation algorithm. On input a security parameter $1^\lambda$ (given in unary), it outputs a **key pair** consisting of a **public key** $pk$ and a **private key** (also called a secret key or decryption key) $sk$:

$$
(pk, sk) \xleftarrow{\$} \text{KGen}(1^\lambda)
$$

The symbol $\xleftarrow{\$}$ denotes that the output is sampled probabilistically (i.e., the algorithm may use internal randomness).

**Key properties:**
- The public key $pk$ can be freely distributed to anyone who wishes to send an encrypted message.
- The private key $sk$ must be kept secret by its owner and is used for decryption.
- The algorithm is designed so that it is computationally infeasible for an adversary to derive $sk$ from $pk$.

**Example in RSA:**
- Choose two large primes $p$ and $q$.
- Compute $n = pq$ and $\phi(n) = (p-1)(q-1)$.
- Choose $e$ such that $1 < e < \phi(n)$ and $\gcd(e, \phi(n)) = 1$.
- Compute $d \equiv e^{-1} \pmod{\phi(n)}$.
- Output $pk = (n, e)$ and $sk = d$.

---

## 2. Enc — Encryption Algorithm

**Function:** $\text{Enc}$ is the encryption algorithm. On input a public key $pk$ and a plaintext message $m$ from the message space $\mathcal{M}$, it outputs a ciphertext $c$ from the ciphertext space $\mathcal{C}$:

$$
c \xleftarrow{\$} \text{Enc}_{pk}(m)
$$

The algorithm may be probabilistic (using randomness), meaning that encrypting the same message $m$ under the same public key $pk$ can yield different ciphertexts. This property is essential for semantic security.

**Key properties:**
- Anyone possessing the public key $pk$ can encrypt a message.
- The encryption process should be computationally infeasible to reverse without the corresponding private key $sk$.
- The message $m$ belongs to the message space $\mathcal{M}$, and the ciphertext $c$ belongs to the ciphertext space $\mathcal{C}$.

**Example in RSA:**
- Message $m \in \mathbb{Z}_n$.
- Ciphertext: $c \equiv m^e \pmod{n}$.

---

## 3. Dec — Decryption Algorithm

**Function:** $\text{Dec}$ is the decryption algorithm. On input a private key $sk$ and a ciphertext $c \in \mathcal{C}$, it outputs a plaintext message $m \in \mathcal{M}$:

$$
m = \text{Dec}_{sk}(c)
$$

The decryption algorithm is typically deterministic (though variants may exist). Its role is to recover the original message from the ciphertext using the secret key.

**Key properties:**
- Only the holder of the private key $sk$ can decrypt ciphertexts.
- Given a ciphertext $c$ produced by $\text{Enc}_{pk}(m)$, decryption with the corresponding $sk$ should yield the original message $m$.

**Example in RSA:**
- Ciphertext $c \in \mathbb{Z}_n$.
- Plaintext: $m \equiv c^d \pmod{n}$.

---

## 4. Correctness of a PKE Scheme

A PKE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ is said to be **correct** if for every security parameter $\lambda$, and for every key pair and message pair generated or chosen as follows:

1. $(pk, sk) \xleftarrow{\$} \text{KGen}(1^\lambda)$
2. $m \in \mathcal{M}$ (an arbitrary message from the message space),
3. $c \xleftarrow{\$} \text{Enc}_{pk}(m)$

the following decryption correctness condition holds with overwhelming probability (i.e., with probability $1 - \text{negl}(\lambda)$, where $\text{negl}(\lambda)$ is a negligible function in the security parameter $\lambda$):

$$
\Pr\left[\text{Dec}_{sk}\big(\text{Enc}_{pk}(m)\big) = m\right] = 1 - \text{negl}(\lambda)
$$

In the **perfect correctness** (or exact correctness) case, the probability is exactly $1$:

$$
\Pr\left[\text{Dec}_{sk}\big(\text{Enc}_{pk}(m)\big) = m\right] = 1
$$

**Explanation:** Correctness means that the decryption algorithm reliably recovers the original plaintext from the ciphertext produced by the encryption algorithm, when the appropriate key pair is used. If a scheme were not correct, legitimate users would frequently fail to decrypt valid ciphertexts, rendering the scheme unusable.

**Note:** Correctness is a fundamental requirement that is separate from **security** (e.g., IND-CPA or IND-CCA security). A scheme can be correct but insecure (e.g., RSA without proper padding is correct but vulnerable to chosen-plaintext attacks), and theoretically a scheme could be secure but not correct (though such a scheme would be practically useless).

**Example — Correctness in RSA:**
For RSA to be correct, we require that for all $m \in \mathbb{Z}_n$:

$$
\text{Dec}_d(c) = c^d \bmod n = (m^e \bmod n)^d \bmod n = m^{ed} \bmod n = m
$$

This holds because $ed \equiv 1 \pmod{\phi(n)}$, and by Euler's theorem, $m^{ed} \equiv m \pmod{n}$ for all $m \in \mathbb{Z}_n$ (assuming standard RSA with proper handling, or using the Chinese Remainder Theorem for the general case).
