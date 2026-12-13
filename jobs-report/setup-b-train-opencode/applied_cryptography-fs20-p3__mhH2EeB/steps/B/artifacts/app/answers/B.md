# Problem 3B — IND-CCA Security for Public-Key Encryption

## 1. The IND-CCA Security Game

Indistinguishability under chosen ciphertext attack (IND-CCA) is defined via a game played between a **challenger** and a **probabilistic polynomial-time adversary** $\mathcal{A}$. The game proceeds in several phases:

### Phase 1: Setup and Pre-Challenge Queries

1. The challenger runs $(pk, sk) \leftarrow \mathsf{KGen}(1^\lambda)$ and gives the **public key** $pk$ to $\mathcal{A}$. The secret key $sk$ is retained by the challenger.

2. $\mathcal{A}$ may issue **decryption queries** (adaptive chosen-ciphertext queries). For each query ciphertext $c_i \neq c^*$ (see below), the challenger computes $m_i \leftarrow \mathsf{Dec}(sk, c_i)$ and returns $m_i$ to $\mathcal{A}$. These queries are *adaptive*, meaning each query may depend on all previous responses.

   We denote the set of challenge-ciphertext queries by $q_d$, the maximum number of decryption queries $\mathcal{A}$ is allowed to issue.

### Phase 2: Challenge

1. $\mathcal{A}$ outputs two equal-length messages $m_0, m_1 \in \mathcal{M}$ and sends them to the challenger.

2. The challenger chooses a **bit** $b \xleftarrow{\$} \{0, 1\}$ uniformly at random, computes the **challenge ciphertext** $c^* \leftarrow \mathsf{Enc}(pk, m_b)$, and sends $c^*$ to $\mathcal{A}$.

### Phase 3: Post-Challenge Queries (Restricted Decryption Oracle)

1. $\mathcal{A}$ may continue to issue decryption queries, but with a critical restriction: **$\mathcal{A}$ is not allowed to query $c^*$ itself** (the challenge ciphertext) to the decryption oracle. All other ciphertexts are still allowed.

   The set of previously queried ciphertexts from Phase 1 may be reused. This restriction prevents the trivial win where $\mathcal{A}$ simply decrypts $c^*$.

   Some definitions also forbid re-querying any ciphertext that would directly reveal the challenge message, but the standard IND-CCA definition only excludes $c^*$ itself.

### Phase 4: Guess

1. $\mathcal{A}$ outputs a **guess bit** $b' \in \{0, 1\}$.

2. $\mathcal{A}$ **wins** if $b' = b$.

## 2. Advantage and $(q_d, t, \epsilon)$-Security

The **advantage** of adversary $\mathcal{A}$ in the IND-CCA game is defined as:

$$
\mathbf{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi, \mathcal{A}}(\lambda) \;=\; \Bigl| \Pr[\,b' = b\,] \;-\; \tfrac{1}{2} \Bigr| \;=\; \tfrac{1}{2} \Bigl| \Pr[\,b' = 1 \mid b = 1\,] - \Pr[\,b' = 1 \mid b = 0\,] \Bigr|.
$$

Equivalently, the advantage can be written as:

$$
\mathbf{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi, \mathcal{A}}(\lambda) \;=\; \frac{1}{2} \Pr[\,b' = b\,] \;+\; \frac{1}{2} \Pr[\,b' \neq b\,] \;-\; \frac{1}{2}
$$

which simplifies to the distance from the random-guess baseline of $\frac{1}{2}$. An adversary with no distinguishing power has advantage exactly $0$ (i.e., $\Pr[b' = b] = \frac{1}{2}$), while an adversary with perfect distinguishing power has advantage $1$ (i.e., $\Pr[b' = b] = 1$).

**Definition ($(q_d, t, \epsilon)$-IND-CCA-secure).** A PKE scheme $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ is **$(q_d, t, \epsilon)$-IND-CCA-secure** if for **all** probabilistic polynomial-time adversaries $\mathcal{A}$ that make at most $q_d$ decryption queries and run in time at most $t$, the following holds:

$$
\mathbf{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi, \mathcal{A}}(\lambda) \;\leq\; \epsilon(\lambda),
$$

where $\epsilon(\lambda)$ is a **negligible** function in the security parameter $\lambda$.

The three parameters denote:

| Parameter | Meaning |
|-----------|---------|
| $q_d$ | Maximum number of decryption (ciphertext) queries the adversary may make to the decryption oracle (across both phases of the game). |
| $t$ | Maximum running time (computation time) of the adversary $\mathcal{A}$, including all oracle query processing. |
| $\epsilon$ | The upper bound on the adversary's distinguishing advantage; it must be negligible in $\lambda$. |

When we simply say that a scheme is "IND-CCA-secure" (without explicit parameters), we mean that for every PPT adversary $\mathcal{A}$, there exists a negligible function $\epsilon$ such that $\mathbf{Adv}^{\mathrm{ind\text{-}cca}}_{\Pi, \mathcal{A}}(\lambda) \leq \epsilon(\lambda)$.

## 3. Why IND-CCA Security Is Important in Practice

### 3.1 Textbook RSA is Not IND-CCA-Secure

Textbook RSA (raw modular exponentiation) fails IND-CCA trivially. Consider the following attack:

1. The challenger provides $pk = (N, e)$ and challenge ciphertext $c^* = m_b^e \bmod N$.
2. The adversary computes $c' = c^2 \cdot c^* \bmod N$ (i.e., multiplies the challenge by a known plaintext square).
3. The adversary queries $c'$ to the decryption oracle and receives $m' = \mathsf{Dec}(sk, c') = (m_b \cdot 2)^e{}^d \bmod N = m_b \cdot 2 \bmod N$.
4. The adversary computes $m_b = m' \cdot 2^{-1} \bmod N$ and wins with probability 1.

Thus, the **multiplicative homomorphism** of textbook RSA enables a trivial chosen-ciphertext attack, completely breaking indistinguishability.

### 3.2 Real-World Consequences of CCA Insecurity

Without IND-CCA security, an adversary who can interact with a decryption oracle (even indirectly) can recover plaintexts or distinguish encryptions. Several real-world attacks exploit this:

- **Padding Oracle Attacks** (e.g., POODLE, Bleichenbacher's attack on RSA): In protocols like TLS, the server's error messages upon failed decryption (e.g., distinguishable error codes for bad padding vs. bad MAC) effectively act as a decryption oracle. An adversary can craft ciphertexts, send them to the server, and infer information from the server's error responses. This has led to practical breaks of RSA-encrypted keys in SSL/TLS (Bleichenbacher, 1998) and CBC-mode ciphers (POODLE, 2014).

- **Malleability**: A CCA-insecure scheme allows an adversary to modify ciphertexts such that the modified ciphertext decrypts to a related (or entirely controlled) plaintext. This undermines **integrity of ciphertexts**, allowing an adversary to tamper with encrypted data in transit.

- **Key Recovery and Passive Compromise**: Even without an active decryption oracle, if a protocol reuses nonces or has predictable key derivation, CCA insecurity can compound with other vulnerabilities to enable full key recovery.

### 3.3 IND-CCA as the Gold Standard

IND-CCA security ensures that:

1. **Ciphertexts are non-malleable**: An adversary cannot produce a related ciphertext that decrypts to a related message.
2. **No useful information leaks** from decryption failures, since the scheme must remain secure even with full decryption oracle access (except on $c^*$ itself).
3. **Protocol composition is safe**: In modern cryptographic protocol design (e.g., using the Canetti–Krawitz framework or universal composability), building blocks that achieve IND-CCA security compose securely. Schemes that are only IND-CPA (secure against passive eavesdroppers) may lead to insecure protocols when composed in non-trivial ways.

For these reasons, IND-CCA is considered the **minimum acceptable security notion** for any public-key encryption scheme deployed in practice. Modern RSA implementations (using OAEP padding) and most other widely used PKE schemes are designed specifically to achieve IND-CCA security.
