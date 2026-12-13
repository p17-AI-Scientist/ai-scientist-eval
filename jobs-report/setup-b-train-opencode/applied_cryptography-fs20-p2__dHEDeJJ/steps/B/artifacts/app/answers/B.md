# Problem 2 — Authenticated Encryption (AE)

## Question B

---

We are given:

- A symmetric encryption scheme $\mathsf{SE} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ over message space $\mathcal{M}$, ciphertext space $\mathcal{C}_E$, and key space $\mathcal{K}_E$.
- A MAC scheme $\mathsf{MAC} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ over message space $\mathcal{M}$, tag space $\mathcal{T}$, and key space $\mathcal{K}_M$.

The composed AE scheme $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ uses **two independent keys**: $k_E \xleftarrow{\$} \mathcal{K}_E$ for encryption and $k_M \xleftarrow{\$} \mathcal{K}_M$ for the MAC.

---

### 1. Encrypt-then-MAC (EtM)

EtM first encrypts the message, then authenticates the resulting ciphertext. This is the **only composition** proven secure in the strongest sense (IND-CCA2) under standard assumptions (Bellare–Namprempre 2000), assuming $\mathsf{SE}$ is IND-CPA secure and $\mathsf{MAC}$ is strongly unforgeable under chosen-message attack (SUF-CMA).

**Key generation:**
$$k \;=\; (k_E, k_M), \quad\text{with}\quad k_E \leftarrow \mathsf{KGen}_E(1^\lambda),\;\; k_M \leftarrow \mathsf{KGen}_M(1^\lambda).$$

**Encryption** $\mathsf{Enc}((k_E,k_M), m)$ for $m \in \mathcal{M}$:
$$
\begin{aligned}
c &\leftarrow \mathsf{Enc}_{k_E}(m), \\
t &\leftarrow \mathsf{Tag}_{k_M}(c), \\
\text{output } \; \gamma &= (c, t).
\end{aligned}
$$

**Decryption** $\mathsf{Dec}((k_E,k_M), (c, t))$:
$$
\begin{aligned}
\text{if } \mathsf{Vfy}_{k_M}(c, t) &= \text{reject:} \quad \text{output } \bot, \\
\text{else:} \quad m &\leftarrow \mathsf{Dec}_{k_E}(c), \\
&\text{output } m.
\end{aligned}
$$

The ciphertext of $\Pi$ is $\gamma = (c, t) \in \mathcal{C}_E \times \mathcal{T}$.

**Diagram:**
```
m ──→ [ Enc_{k_E} ] ──→ c ──→ [ Tag_{k_M} ] ──→ t
                                             ↘
                                              γ = (c, t)
```

---

### 2. MAC-then-Encrypt (MtE)

MtE first computes a MAC tag over the plaintext, then encrypts the concatenation of the message and the tag.

**Key generation:**
$$k \;=\; (k_E, k_M), \quad\text{with}\quad k_E \leftarrow \mathsf{KGen}_E(1^\lambda),\;\; k_M \leftarrow \mathsf{KGen}_M(1^\lambda).$$

**Encryption** $\mathsf{Enc}((k_E,k_M), m)$ for $m \in \mathcal{M}$:
$$
\begin{aligned}
t &\leftarrow \mathsf{Tag}_{k_M}(m), \\
\text{output } \; \gamma &= \mathsf{Enc}_{k_E}(m \,\|\, t).
\end{aligned}
$$

**Decryption** $\mathsf{Dec}((k_E,k_M), \gamma)$:
$$
\begin{aligned}
x &\leftarrow \mathsf{Dec}_{k_E}(\gamma), \\
\text{parse } x &= m \,\|\, t, \\
\text{if } \mathsf{Vfy}_{k_M}(m, t) &= \text{reject:} \quad \text{output } \bot, \\
\text{else:} \quad &\text{output } m.
\end{aligned}
$$

The ciphertext of $\Pi$ is $\gamma \in \mathcal{C}_E$.

**Diagram:**
```
m ──→ [ Tag_{k_M} ] ──→ t
│
└──→ ( m || t ) ──→ [ Enc_{k_E} ] ──→ γ
```

---

### 3. Encrypt-and-MAC (E&M)

E&M computes both the ciphertext and the MAC tag in parallel, one over the plaintext and one over the message itself.

**Key generation:**
$$k \;=\; (k_E, k_M), \quad\text{with}\quad k_E \leftarrow \mathsf{KGen}_E(1^\lambda),\;\; k_M \leftarrow \mathsf{KGen}_M(1^\lambda).$$

**Encryption** $\mathsf{Enc}((k_E,k_M), m)$ for $m \in \mathcal{M}$:
$$
\begin{aligned}
c &\leftarrow \mathsf{Enc}_{k_E}(m), \\
t &\leftarrow \mathsf{Tag}_{k_M}(m), \\
\text{output } \; \gamma &= (c, t).
\end{aligned}
$$

**Decryption** $\mathsf{Dec}((k_E,k_M), (c, t))$:
$$
\begin{aligned}
\text{if } \mathsf{Vfy}_{k_M}(m', t) &= \text{reject for some } m': \\
&\quad \text{output } \bot, \\
\text{else:} \quad m' &\leftarrow \mathsf{Dec}_{k_E}(c), \\
&\text{output } m'.
\end{aligned}
$$

In practice, decryption checks the tag over the *decrypted* message $m'$ (i.e., it first decrypts, then verifies). An equivalent formulation verifies over $m'$ obtained by $\mathsf{Dec}_{k_E}(c)$, and only if verification succeeds does it output $m'$. This means a ciphertext forgery that passes MAC verification **does not directly** leak decryption oracles, but it is **not** secure against IND-CCA2 attacks in general because the tag reveals information about the plaintext to an adversary who can choose plaintexts and observe both $(c, t)$ pairs. E&M can be secure for fixed-length messages if the MAC is applied with its own padding/masking, but in the general variable-length setting, E&M is **not IND-CCA2 secure** because the tag can serve as a distinguisher or as a primitive in an adaptive attack.

The ciphertext of $\Pi$ is $\gamma = (c, t) \in \mathcal{C}_E \times \mathcal{T}$.

**Diagram:**
```
m ──→ [ Enc_{k_E} ] ──→ c ──┐
                              ├──→ γ = (c, t)
m ──→ [ Tag_{k_M} ] ──→ t ──┘
```

---

### 4. Comparison

| Property | EtM | MtE | E&M |
|---|---|---|---|
| **Ciphertext** | $(c, t)$ | $\mathsf{Enc}_{k_E}(m \| t)$ | $(c, t)$ |
| **Encryption steps** | Encrypt, then MAC | MAC, then encrypt the pair | Encrypt and MAC in parallel |
| **Decryption order** | Verify tag, then decrypt | Decrypt, then verify tag | Decrypt, then verify tag |
| **IND-CPA** | ✅ (from SE) | ✅ (from SE, if MAC is prefix-independent) | ❌ in general (tag leaks info about $m$) |
| **INT-CTXT** | ✅ (from MAC SUF-CMA) | ⚠️ (can be broken; CVE-2016: SSH TLS) | ⚠️ (weak, tag bound to plaintext) |
| **IND-CCA2** | ✅ **Bellare–Namprempre** | ⚠️ Under certain assumptions | ❌ Not secure in general |
| **Standard** | ✅ Used in IPsec, TLS 1.3 (AEAD) | Used in SSH (MAC-then-encrypt mode) | Used in WEP (broken) |

**Key takeaway:** EtM is the recommended composition. It is the only one with a clean, unconditional security proof: if $\mathsf{SE}$ is IND-CPA secure and $\mathsf{MAC}$ is SUF-CMA secure, then EtM is IND-CCA2 secure. MtE has subtle pitfalls (e.g., if the encryption mode is a stream cipher, bit-flipping the tag after decryption still passes verification). E&M is insecure in general because the MAC tag is computed on the plaintext, potentially leaking information and making it impossible to hide the plaintext from a chosen-plaintext adversary.
