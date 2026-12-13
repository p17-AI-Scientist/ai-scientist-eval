# Problem 3A — Public Key Encryption (PKE) Schemes

## The Three Algorithms of a PKE Scheme

A **public key encryption (PKE) scheme** is defined as a triple of polynomial-time algorithms

\[
\mathsf{PKE} = (\mathsf{KGen},\ \mathsf{Enc},\ \mathsf{Dec})
\]

operating over a **message space** $\mathcal{M}$, a **ciphertext space** $\mathcal{C}$, and a **key space** $\mathcal{K}$, together with a **public parameter space** $\mathcal{PP}$ (which may be implicit).  Formally:

---

### 1. $\mathsf{KGen}$ — Key Generation

\[
\mathsf{KGen}(1^\lambda)\ \longrightarrow\ (\mathsf{pk},\ \mathsf{sk})
\]

- **Input:** A security parameter $\lambda$ (given in unary, as $1^\lambda$).
- **Procedure:** $\mathsf{KGen}$ is a probabilistic algorithm that samples a **public key** $\mathsf{pk}$ from $\mathcal{PK}$ and the corresponding **private (secret) key** $\mathsf{sk}$ from $\mathcal{SK}$.  The keys are generated as a mathematically linked pair.
- **Output:** A key pair $(\mathsf{pk},\ \mathsf{sk})$.
- **Role in the scheme:**
  - $\mathsf{pk}$ is made **public** — any sender may use it for encryption.
  - $\mathsf{sk}$ is kept **secret** by the legitimate receiver — only the owner may use it for decryption.

> In RSA, $\mathsf{KGen}$ chooses two large primes $p, q$, sets $n = pq$, computes $\phi(n)=(p-1)(q-1)$, selects $e$ coprime to $\phi(n)$, and sets $d \equiv e^{-1} \bmod{\phi(n)}$.  The public key is $(n, e)$ and the secret key is $(n, d)$.

---

### 2. $\mathsf{Enc}$ — Encryption

\[
\mathsf{Enc}_{\mathsf{pk}}(m)\ \longrightarrow\ c
\]

- **Input:** A public key $\mathsf{pk}$ and a plaintext message $m \in \mathcal{M}$.
- **Procedure:** $\mathsf{Enc}$ is a (typically probabilistic, though not always) algorithm that maps the message and the public key to a ciphertext.
- **Output:** A ciphertext $c \in \mathcal{C}$.
- **Role in the scheme:** Any holder of the public key $\mathsf{pk}$ can encrypt arbitrary messages.  Because $\mathsf{pk}$ is public, encryption is **open** to all.

> In textbook RSA, encryption is simply $c \equiv m^{\,e} \bmod{n}$.  In practice, randomized padding (e.g., OAEP) is applied before the RSA operation to achieve semantic security.

---

### 3. $\mathsf{Dec}$ — Decryption

\[
\mathsf{Dec}_{\mathsf{sk}}(c)\ \longrightarrow\ m'\in \mathcal{M}\cup\{\bot\}
\]

- **Input:** A secret key $\mathsf{sk}$ and a ciphertext $c \in \mathcal{C}$.
- **Procedure:** $\mathsf{Dec}$ is a deterministic algorithm that attempts to recover the original message from the ciphertext using the secret key.
- **Output:** A message $m' \in \mathcal{M}$, or a special **failure symbol** $\bot$ if $c$ is not a valid ciphertext (or if decryption is designed to always succeed on its own ciphertext space, then $m' \in \mathcal{M}$ without $\bot$).
- **Role in the scheme:** Only the holder of the secret key $\mathsf{sk}$ can decrypt.  This guarantees **confidentiality** against any adversary who lacks $\mathsf{sk}$.

> In textbook RSA, decryption is $m' \equiv c^{\,d} \bmod{n}$.  Correctness of the key pair guarantees $m' = m$ for any $m \in \mathbb{Z}_n^*$.

---

## Correctness of a PKE Scheme

The **correctness** (also called **soundness** or **validity**) of a public key encryption scheme is the guarantee that a message encrypted under the public key can be recovered exactly by the corresponding secret key.

### Formal Definition

A PKE scheme $\mathsf{PKE} = (\mathsf{KGen},\ \mathsf{Enc},\ \mathsf{Dec})$ has **perfect correctness** if:

\[
\Pr\Big[\ (\mathsf{pk},\ \mathsf{sk}) \xleftarrow{\ \ }\ \mathsf{KGen}(1^\lambda)\ :\ \ \mathsf{Dec}_{\mathsf{sk}}\big(\mathsf{Enc}_{\mathsf{pk}}(m)\big) = m\ \Big] = 1
\]

for all $\lambda \in \mathbb{N}$ and all messages $m \in \mathcal{M}$, where the probability is taken over the internal randomness of $\mathsf{KGen}$ (and possibly $\mathsf{Enc}$).

More generally, a scheme has **negligible (or statistical) correctness error** $\epsilon(\lambda)$ if:

\[
\Pr\Big[\ (\mathsf{pk},\ \mathsf{sk}) \xleftarrow{\ \ }\ \mathsf{KGen}(1^\lambda)\ :\ \ \exists\,m \in \mathcal{M}\ \text{s.t.}\ \mathsf{Dec}_{\mathsf{sk}}\big(\mathsf{Enc}_{\mathsf{pk}}(m)\big) \neq m\ \Big] \leq \epsilon(\lambda)
\]

where $\epsilon(\lambda)$ is a negligible function in $\lambda$.

### What Correctness Means Intuitively

1. **Round-trip integrity:** Encryption followed by decryption must recover the original message.  If Alice encrypts $m$ under Bob's public key $\mathsf{pk}$, Bob will obtain exactly $m$ when he decrypts with his secret key $\mathsf{sk}$.

2. **Key pairing:** The public and secret keys produced by $\mathsf{KGen}$ must be consistent with one another — i.e., $\mathsf{Enc}$ and $\mathsf{Dec}$ are inverses on the message space when the correct key pair is used.

3. **Independence from security:** Correctness is a *functional* requirement, entirely separate from *security* requirements such as IND-CPA or IND-CCA.  A scheme can be perfectly correct yet completely insecure (e.g., textbook RSA without padding).

4. **Implication for design:** Any PKE scheme's mathematical construction must satisfy the correctness condition by design.  For RSA this follows from Euler's theorem: if $ed \equiv 1 \pmod{\phi(n)}$, then for all $m \in \mathbb{Z}_n^*$,

\[
c^{\,d} \equiv \big(m^{\,e}\big)^{\,d} \equiv m^{\,ed} \equiv m^{\,1 + k\phi(n)} \equiv m \pmod{n}.
\]

### Correctness vs. Security

| Property | Question answered | Requirement |
|---|---|---|
| **Correctness** | Does the scheme *work*? | $\mathsf{Dec}_{\mathsf{sk}}(\mathsf{Enc}_{\mathsf{pk}}(m)) = m$ |
| **Security (e.g., IND-CPA)** | Does the scheme *protect* confidentiality? | An adversary cannot distinguish encryptions of two chosen messages |

Both properties are essential: a scheme that is secure but incorrect is useless, and a scheme that is correct but insecure offers no real protection.
