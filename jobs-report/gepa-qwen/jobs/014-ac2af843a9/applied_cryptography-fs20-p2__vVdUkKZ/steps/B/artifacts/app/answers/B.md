# Problem 2, Question B: Three Composition Methods for Authenticated Encryption

Let the **symmetric encryption scheme** be $\Pi_E = (\textsf{KGen}_E, \textsf{Enc}, \textsf{Dec})$ and the **message authentication code (MAC) scheme** be $\Pi_M = (\textsf{KGen}_M, \textsf{Tag}, \textsf{Vfy})$. We assume both may use independent keys: $K_E \gets \textsf{KGen}_E(1^\lambda)$ and $K_M \gets \textsf{KGen}_M(1^\lambda)$.

Each composition produces a new scheme $\Pi_{\textsf{AE}} = (\textsf{KGen}, \textsf{Encrypt}, \textsf{Decrypt})$ with:

- $\textsf{KGen}(1^\lambda) \to (K_E, K_M)$: derive two independent keys.
- $\textsf{Encrypt}_{(K_E, K_M)}(m) \to (c, t)$: output a ciphertext–tag pair.
- $\textsf{Decrypt}_{(K_E, K_M)}(c, t) \to m \text{ or } \bot$: verify authenticity, then decrypt.

---

## 1. Encrypt-then-MAC (EtM)

### 1.1 Description

The sender first encrypts the plaintext to obtain a ciphertext, then computes a MAC over the ciphertext alone. Decryption first verifies the MAC on the received ciphertext; only if the verification succeeds is the ciphertext decrypted.

### 1.2 Algorithms

$$
\textsf{Encrypt}^{\text{EtM}}_{(K_E, K_M)}(m) = (c, t),
$$

where:

$$
c = \textsf{Enc}_{K_E}(m), \qquad t = \textsf{Tag}_{K_M}(c).
$$

$$
\textsf{Decrypt}^{\text{EtM}}_{(K_E, K_M)}(c, t) =
\begin{cases}
\textsf{Dec}_{K_E}(c) & \text{if } \textsf{Vfy}_{K_M}(c, t) = 1, \\
\bot & \text{otherwise}.
\end{cases}
$$

### 1.3 Security Properties

EtM is the **composition recommended by Bellare and Namprempre** (2000). It is provably secure (yielding IND-CCA2) whenever the encryption scheme is IND-CPA secure and the MAC is unforgeable (UF-CMA), **for any order of composition**. The MAC is applied *after* encryption, so no information about the plaintext is leaked through the tag, and the encryption layer is protected by the MAC's integrity guarantee.

Key properties:
- The MAC covers the **ciphertext**, so tampering is detected before decryption.
- It provides strong integrity: any modification of $c$ is detected.
- No interaction between the MAC and encryption key is needed.

### 1.4 Interaction Diagram

```
Sender: m ──Enc────────▶ c ──Tag────────▶ (c, t)  ──send──▶

Receiver:  (c, t) ──Vfy──▶ valid? ──Dec──▶ m  or  ⊥
```

---

## 2. MAC-then-Encrypt (MtE)

### 2.1 Description

The sender first computes a MAC over the plaintext, then encrypts the concatenation of the plaintext and the tag. The receiver decrypts the ciphertext to recover the plaintext and the tag, then verifies the tag.

### 2.2 Algorithms

$$
\textsf{Encrypt}^{\text{MtE}}_{(K_E, K_M)}(m) = (c, t),
$$

where:

$$
t = \textsf{Tag}_{K_M}(m), \qquad c = \textsf{Enc}_{K_E}(m \,\|\, t).
$$

$$
\textsf{Decrypt}^{\text{MtE}}_{(K_E, K_M)}(c, t) =
\begin{cases}
m' & \text{if } (m' \,\|\, t') = \textsf{Dec}_{K_E}(c) \text{ and } \textsf{Vfy}_{K_M}(m', t') = 1, \\
\bot & \text{otherwise}.
\end{cases}
$$

### 2.3 Security Properties

MtE was used in **IPsec (ESP)** and in **TLS 1.0 / 1.1** (CBC mode). It is **not generally provably secure** without additional assumptions about the encryption scheme.

Known issues:
- **Padding oracle attacks**: When the encryption is CBC mode (e.g., TLS 1.0 with CBC), MtE exposes the plaintext's padding to a chosen-ciphertext adversary. An attacker who can distinguish valid padding from invalid padding (a padding oracle) can iteratively recover the plaintext without the key — the **Vaudenay attack** (2002).
- **Length exposure**: If the encryption scheme leaks the plaintext length (e.g., no padding, or a known padding scheme), the MAC tag length is revealed, potentially leaking information.
- MtE *can* be secure when the encryption is a **secure stream cipher** (one-time pad or PRF-based) applied to $(m \,\|\, t)$, since the ciphertext reveals nothing about the plaintext or tag, and the MAC verification after decryption provides integrity. However, this is a stronger assumption than needed by EtM.

Key properties:
- The MAC covers the **plaintext**, so it verifies the semantic content.
- Vulnerable to chosen-ciphertext attacks when combined with malleable encryption (e.g., CBC).
- Single key material is encrypted; only one decryption operation is performed.

### 2.4 Interaction Diagram

```
Sender: m ──Tag────────▶ (m, t) ──Enc────────▶ c  ──send──▶

Receiver:  c ──Dec──▶ (m', t') ──Vfy──▶ m'  or  ⊥
```

---

## 3. Encrypt-and-MAC (E&M)

### 3.1 Description

The sender independently encrypts the plaintext *and* computes a MAC over the plaintext, producing both the ciphertext and the tag. Both are sent to the receiver, who independently verifies the tag and decrypts the ciphertext.

### 3.2 Algorithms

$$
\textsf{Encrypt}^{\text{E\&M}}_{(K_E, K_M)}(m) = (c, t),
$$

where:

$$
c = \textsf{Enc}_{K_E}(m), \qquad t = \textsf{Tag}_{K_M}(m).
$$

$$
\textsf{Decrypt}^{\text{E\&M}}_{(K_E, K_M)}(c, t) =
\begin{cases}
\textsf{Dec}_{K_E}(c) & \text{if } \textsf{Vfy}_{K_M}(m_{\text{cand}}, t) = 1 \text{ for } m_{\text{cand}} = \textsf{Dec}_{K_E}(c), \\
\bot & \text{otherwise}.
\end{cases}
$$

(Practically, the tag is verified *after* decryption so that the same plaintext value is available for the verification function.)

### 3.3 Security Properties

E&M is the **simplest composition** but the **least secure** of the three in general.

Issues:
- **Information leakage**: The MAC is computed over the plaintext $m$. If the MAC scheme is not a secure PRF, the tag $t$ may leak information about $m$, compromising the confidentiality of the encryption. Even with a secure PRF, if the MAC is deterministic (e.g., a block cipher in ECB mode), two identical messages produce identical tags, leaking equality information.
- **Redundant work**: Both encryption and MAC are applied to the plaintext independently, so the receiver must perform both operations.
- E&M **can** be secure if the MAC is a **secure PRF** (pseudorandom function) and the encryption is IND-CPA secure, because the tag then leaks no information about $m$. However, this requires the MAC to be a PRF, which is a stronger requirement than the UF-CMA property needed by EtM and MtE.

Key properties:
- The MAC covers the **plaintext** (same as MtE).
- Provides **both** confidentiality and integrity in a single pass (both computed independently).
- The MAC tag is always sent (never secret), so if the MAC is not a PRF, it can leak information about the plaintext.
- No known general proof that E&M yields IND-CCA2, even with secure components.

### 3.4 Interaction Diagram

```
Sender: m ─┬──Enc───────▶ c
           │
           └──Tag───────▶ t
              (c, t)  ──send──▶

Receiver:  c ──Dec──▶ m'
           t ──Vfy(m', t)──▶  valid?  m'  or  ⊥
```

---

## Summary Comparison

| Property | EtM | MtE | E&M |
|---|---|---|---|
| **MAC covers** | Ciphertext $c$ | Plaintext $m \,\|\, t$ | Plaintext $m$ |
| **Decrypt first?** | No (verify then decrypt) | Yes (decrypt then verify) | Either order works |
| **Provable IND-CCA2** | Yes (generic proof) | No (needs extra assumptions) | No (needs MAC = PRF) |
| **Padding oracle risk** | None | High (CBC mode) | Low |
| **Practical usage** | SSH, TLS 1.2+ (AEAD) | IPsec, TLS 1.0/1.1 (CBC) | Rare / academic |
| **Recommended?** | **Yes** | Caution | Generally no |

The **Encrypt-then-MAC** composition is the preferred and provably secure approach. It is the composition underlying the modern AEAD paradigm (e.g., AES-GCM, ChaCha20-Poly1305) and is recommended by the IETF and NIST for new protocol designs.
