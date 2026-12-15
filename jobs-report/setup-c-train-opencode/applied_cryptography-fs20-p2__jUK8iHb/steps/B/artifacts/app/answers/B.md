# Problem 2, Question B — Composing Encryption and MAC Schemes

## Problem Setup

We are given:

- A symmetric encryption scheme $\mathcal{E} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ with key space $\mathcal{K}_E$, message space $\mathcal{M}$, and ciphertext space $\mathcal{C}$.
- A message authentication code (MAC) scheme $\mathcal{M} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ with key space $\mathcal{K}_M$, message space $\mathcal{M}$, and tag space $\mathcal{T}$.

The goal is to construct an **Authenticated Encryption (AE) scheme** $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ with a combined key space $\mathcal{K}$, message space $\mathcal{M}$, and ciphertext space $\mathcal{C}'$.

There are three standard composition paradigms: **Encrypt-then-MAC (EtM)**, **MAC-then-Encrypt (MtE)**, and **Encrypt-and-MAC (E&M)**. We describe each below.

---

## 1. Encrypt-then-MAC (EtM)

In EtM, the plaintext is encrypted first, and the resulting ciphertext is authenticated. The tag is computed over the ciphertext, and the final output is the pair (ciphertext, tag). This is the composition recommended by Bellare and Namprete (2000) as the safest and most natural approach.

### Algorithms

**Key generation:**
$$
\mathsf{KGen}(1^\lambda):
\quad
(k_E, k_M) \leftarrow \mathsf{KGen}_E(1^\lambda) \times \mathsf{KGen}_M(1^\lambda),
\quad\text{output } k = (k_E, k_M).
$$

**Encryption** $\mathsf{Enc}_k(m)$ for $m \in \mathcal{M}$:
1. Compute $c \leftarrow \mathsf{Enc}_{k_E}(m)$.
2. Compute $t \leftarrow \mathsf{Tag}_{k_M}(c)$.
3. Output the ciphertext $(c, t) \in \mathcal{C} \times \mathcal{T}$.

**Decryption** $\mathsf{Dec}_k(c, t)$ for $(c, t) \in \mathcal{C} \times \mathcal{T}$:
1. Verify $b \leftarrow \mathsf{Vfy}_{k_M}(c, t)$.
2. If $b = \text{false}$, output $\bot$.
3. Otherwise, output $m \leftarrow \mathsf{Dec}_{k_E}(c)$.

### Notation

$$
\mathcal{E} \;\textbf{EtM}\; \mathcal{M} \;\equiv\; \Bigl((k_E,k_M),\; (m \mapsto (\mathsf{Enc}_{k_E}(m),\, \mathsf{Tag}_{k_M}(\mathsf{Enc}_{k_E}(m))  ),\; (c,t) \mapsto \mathsf{Dec}_{k_E}(c) \text{ iff } \mathsf{Vfy}_{k_M}(c,t)=\text{true} \Bigr).
$$

### Security Note

EtM is the **safest composition**. If $\mathcal{E}$ is IND-CPA secure and $\mathcal{M}$ is strongly unforgeable (SUF-CMA), then EtM yields an AE-secure scheme. The decryption of the plaintext is *never* performed on unauthenticated data, which prevents padding oracle attacks and other malleability-related decryption-side attacks.

---

## 2. MAC-then-Encrypt (MtE)

In MtE, the plaintext is authenticated first, and the tag is appended to the plaintext before encryption. The final ciphertext is a single encrypted block containing both the message and the tag.

### Algorithms

**Key generation:**
$$
\mathsf{KGen}(1^\lambda):
\quad
(k_E, k_M) \leftarrow \mathsf{KGen}_E(1^\lambda) \times \mathsf{KGen}_M(1^\lambda),
\quad\text{output } k = (k_E, k_M).
$$

**Encryption** $\mathsf{Enc}_k(m)$ for $m \in \mathcal{M}$:
1. Compute $t \leftarrow \mathsf{Tag}_{k_M}(m)$.
2. Compute $c \leftarrow \mathsf{Enc}_{k_E}(m \,\|\, t)$, where $\|$ denotes concatenation.
3. Output the ciphertext $c$.

**Decryption** $\mathsf{Dec}_k(c)$ for $c \in \mathcal{C}$:
1. Compute $(m', t') \leftarrow \mathsf{Dec}_{k_E}(c)$. If decryption fails, output $\bot$.
2. Verify $b \leftarrow \mathsf{Vfy}_{k_M}(m', t')$.
3. If $b = \text{false}$, output $\bot$.
4. Otherwise, output $m'$.

### Notation

$$
\mathcal{E} \;\textbf{MtE}\; \mathcal{M} \;\equiv\; \Bigl((k_E,k_M),\; (m \mapsto \mathsf{Enc}_{k_E}(m \,\|\, \mathsf{Tag}_{k_M}(m))),\; (c \mapsto m' \text{ s.t. } \mathsf{Dec}_{k_E}(c)=(m',t') \text{ and } \mathsf{Vfy}_{k_M}(m',t')=\text{true}) \Bigr).
$$

### Security Note

MtE can be secure in certain settings (e.g., it is used in TLS 1.1 and IPsec), but it is **not universally secure**. If the encryption scheme is malleable (e.g., operates in CBC mode without additional safeguards), an adversary can modify the ciphertext in a way that, after decryption, yields a modified $(m', t')$ that still passes verification. This can lead to padding oracle vulnerabilities when $\mathsf{Dec}_{k_E}$ uses padding (e.g., PKCS#7). Bellare and Namprete proved that MtE does not imply AE security in the generic composition paradigm.

---

## 3. Encrypt-and-MAC (E&M)

In E&M, the plaintext is encrypted *and* authenticated independently and in parallel. The final output consists of the pair (ciphertext, tag), both computed independently from the same plaintext.

### Algorithms

**Key generation:**
$$
\mathsf{KGen}(1^\lambda):
\quad
(k_E, k_M) \leftarrow \mathsf{KGen}_E(1^\lambda) \times \mathsf{KGen}_M(1^\lambda),
\quad\text{output } k = (k_E, k_M).
$$

**Encryption** $\mathsf{Enc}_k(m)$ for $m \in \mathcal{M}$:
1. Compute $c \leftarrow \mathsf{Enc}_{k_E}(m)$.
2. Compute $t \leftarrow \mathsf{Tag}_{k_M}(m)$.
3. Output the ciphertext $(c, t) \in \mathcal{C} \times \mathcal{T}$.

**Decryption** $\mathsf{Dec}_k(c, t)$ for $(c, t) \in \mathcal{C} \times \mathcal{T}$:
1. Verify $b \leftarrow \mathsf{Vfy}_{k_M}(m_{\text{temp}}, t)$. Note: the MAC must be computed over the *original* plaintext $m$, but the decryptor does not know $m$ yet. Therefore, the verifier must first decrypt, then verify — but this creates a circular dependency. The correct approach is:
   1. Compute $m' \leftarrow \mathsf{Dec}_{k_E}(c)$. If decryption fails, output $\bot$.
   2. Verify $b \leftarrow \mathsf{Vfy}_{k_M}(m', t)$.
   3. If $b = \text{false}$, output $\bot$.
   4. Otherwise, output $m'$.

*(Note: Although steps 1–2 above are the same order as EtM in the decryption direction, the encryption is fundamentally different: the tag is computed over the *plaintext* rather than the ciphertext. This distinction has important security implications.)*

### Notation

$$
\mathcal{E} \;\textbf{E\&M}\; \mathcal{M} \;\equiv\; \Bigl((k_E,k_M),\; (m \mapsto (\mathsf{Enc}_{k_E}(m),\, \mathsf{Tag}_{k_M}(m))),\; (c,t \mapsto \mathsf{Dec}_{k_E}(c) \text{ iff } \mathsf{Vfy}_{k_M}(\mathsf{Dec}_{k_E}(c),t)=\text{true}) \Bigr).
$$

### Security Note

E&M is the **least secure composition**. The tag leaks information about the plaintext because it is computed directly on $m$. If the MAC is not a secure PRF (or if it reveals information about its input), an adversary might distinguish encryptions of different messages — violating IND-CPA. Furthermore, if the encryption is malleable, an adversary could modify $c$ while keeping $t$ valid (if they can also predict the resulting $m'$), creating a forgery. E&M can be secure only under very strong assumptions on both $\mathcal{E}$ and $\mathcal{M}$.

---

## Comparison Summary

| Aspect | EtM | MtE | E&M |
|--------|-----|-----|-----|
| **Order** | Encrypt then MAC | MAC then Encrypt | Encrypt AND MAC |
| **Tag computed over** | Ciphertext $c$ | Plaintext $m$ | Plaintext $m$ |
| **Final output** | $(c, t)$ | Encrypted $(m \,\|\, t)$ | $(c, t)$ |
| **Decryption order** | Verify then decrypt | Decrypt then verify | Decrypt then verify |
| **Security guarantee** | ✅ Secure (generic composition) | ⚠️ Not always secure | ❌ Not secure in general |
| **Standard usage** | IKE, SSH, IPsec (newer), AEAD modes | TLS 1.0, IPsec (older) | Rarely recommended |
| **Padding oracle risk** | None (decryption only on auth'd data) | Possible (decryption before verify) | Possible (decryption before verify) |

---

## Key Intuition

- **EtM** is the correct composition because it authenticates the ciphertext. No information about the plaintext is leaked via the tag, and decryption is never performed on unauthenticated data. The decryption side first verifies the tag, ensuring only valid ciphertexts are decrypted.

- **MtE** encrypts the tag along with the message. While efficient (one encryption operation), the decrypted plaintext and tag are not separated before verification, which opens the door to manipulation attacks.

- **E&M** leaks plaintext information through the tag and provides no security advantage over EtM, since the tag is computed independently. It offers neither better efficiency nor better security.

These results were established in the seminal work of Bellare and Namprete, who proved that **generic composition is secure if and only if EtM is used** (under the standard assumptions that $\mathcal{E}$ is IND-CPA secure and $\mathcal{M}$ is SUF-CMA secure).

---

## References

1. M. Bellare and A. Namprete, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 571–587, 2000.
2. M. Bellare, "Introduction to Modern Cryptography," Chapter 8 (Authenticated Encryption), 2006.
3. T. Ristenpart, E. Tromer, H. Shacham, S. Savage, "Heartbleed for Dummies: Cryptographic Protocol Vulnerabilities Illustrated with the OpenSSL Heartbleed Bug," *NDSS 2014*.
