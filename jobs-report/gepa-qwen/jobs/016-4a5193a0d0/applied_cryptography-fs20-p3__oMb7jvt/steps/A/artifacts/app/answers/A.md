# Problem 3 — Question A: Public Key Encryption (PKE) Schemes

## Algorithms of a PKE Scheme

A **public key encryption (PKE) scheme** is a triple of algorithms $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$, where each algorithm is defined as follows.

---

### 1. $\mathsf{KGen}$ — Key Generation

**Function:** $\mathsf{KGen}$ is the **key generation algorithm**. It takes a **security parameter** $\lambda$ (usually encoded as a unary string $1^\lambda$) as input and outputs a **public/secret-key pair** $(\mathsf{pk}, \mathsf{sk})$.

$$\mathsf{pk}, \mathsf{sk} \leftarrow \mathsf{KGen}(1^\lambda)$$

- $\mathsf{pk}$ is the **public key** and may be shared openly with anyone who wishes to send encrypted messages to the key owner.
- $\mathsf{sk}$ is the **secret (private) key** and must be kept secret by the key owner.
- $\mathsf{KGen}$ is a **probabilistic** algorithm; its output can vary across executions due to internal randomness (e.g., the random choice of large primes in RSA).
- The security of the scheme rests on the fact that, given $\mathsf{pk}$, it is computationally infeasible to derive $\mathsf{sk}$.

---

### 2. $\mathsf{Enc}$ — Encryption

**Function:** $\mathsf{Enc}$ is the **encryption algorithm**. It takes a **public key** $\mathsf{pk}$ and a **plaintext message** $m$ (from the scheme's message space $\mathcal{M}$) as input, and produces a **ciphertext** $c$ (in the ciphertext space $\mathcal{C}$).

$$c \leftarrow \mathsf{Enc}(\mathsf{pk}, m)$$

- The algorithm may be **deterministic** or **randomized**. In modern cryptographic practice, $\mathsf{Enc}$ is almost always **randomized** (i.e., it uses fresh random coins on each invocation) to ensure **semantic security** (IND-CPA security). With randomized encryption, the same message encrypted twice yields different ciphertexts.
- Any party who possesses $\mathsf{pk}$ can encrypt a message without knowing $\mathsf{sk}$.

---

### 3. $\mathsf{Dec}$ — Decryption

**Function:** $\mathsf{Dec}$ is the **decryption algorithm**. It takes a **secret key** $\mathsf{sk}$ and a **ciphertext** $c \in \mathcal{C}$ as input and outputs a plaintext message $m \in \mathcal{M}$ (or a special "reject" symbol, commonly denoted $\bot$, if $c$ is not a valid ciphertext).

$$m = \mathsf{Dec}(\mathsf{sk}, c)$$

- Only the holder of $\mathsf{sk}$ can decrypt messages.
- $\mathsf{Dec}$ is typically **deterministic**.

---

## Correctness of a PKE Scheme

The **correctness** (or **soundness**) of a PKE scheme means that the decryption algorithm reliably recovers the original plaintext after encryption. Formally:

For every security parameter $\lambda$, for every key pair $(\mathsf{pk}, \mathsf{sk})$ output by $\mathsf{KGen}(1^\lambda)$, and for every message $m \in \mathcal{M}$, the following holds:

$$\Pr\big[\,\mathsf{Dec}(\mathsf{sk},\, \mathsf{Enc}(\mathsf{pk}, m)) = m\,\big] = 1,$$

where the probability is taken over the internal randomness of both $\mathsf{KGen}$ and $\mathsf{Enc}$.

### Explanation

- **Key-generation correctness:** The pair $(\mathsf{pk}, \mathsf{sk})$ produced by $\mathsf{KGen}$ must be a matching pair — $\mathsf{Dec}$ using $\mathsf{sk}$ must be able to invert whatever $\mathsf{Enc}$ does using $\mathsf{pk}$.
- **Encryption/decryption correctness:** Encrypting any valid message $m$ and then decrypting the resulting ciphertext must recover $m$ **with probability 1** (i.e., perfectly correct). Some definitions relax this to "with probability $1 - \mathsf{negl}(\lambda)$," allowing for a negligible failure probability, but the standard definition requires perfect correctness.
- If $\mathsf{Enc}$ is randomized, correctness must hold **for all possible random coin tosses** — i.e., no matter which random coins $\mathsf{Enc}$ draws, decryption must still return $m$.

In short: correctness guarantees that an honest sender encrypting with the public key and an honest receiver decrypting with the corresponding private key will always obtain the original message.
