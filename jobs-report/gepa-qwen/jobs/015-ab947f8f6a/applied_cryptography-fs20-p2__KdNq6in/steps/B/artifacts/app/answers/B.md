# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question B: Three Composition Schemes for Building AE from Encryption + MAC

Let an encryption scheme be $\Pi_E = (\text{KGen}_E, \text{Enc}, \text{Dec})$ over message space $\mathcal{M}$, ciphertext space $\mathcal{C}$, and key space $\mathcal{K}_E$.

Let a message authentication code (MAC) scheme be $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$ over message space $\mathcal{M}$, tag space $\mathcal{T}$, and key space $\mathcal{K}_M$.

We denote:
- $k_E \xleftarrow{\$} \text{KGen}_E(\lambda)$ — encryption key
- $k_M \xleftarrow{\$} \text{KGen}_M(\lambda)$ — MAC key

The three composition schemes are described below with their encryption and decryption algorithms.

---

### 1. Encrypt-then-MAC (EtM)

EtM is the **canonical and recommended** composition. It is provably secure in the general composition framework (Bellare–Namprempre, 2000) whenever $\Pi_E$ is IND-CPA secure and $\Pi_M$ is strongly unforgeable under chosen-message attack (SUF-CMA).

#### Encryption
On input $m \in \mathcal{M}$:
$$
\begin{aligned}
c &\leftarrow \text{Enc}_{k_E}(m) \\
t &\leftarrow \text{Tag}_{k_M}(c) \\
\text{output} &\quad (c, t)
\end{aligned}
$$

In pseudocode:

```
Encrypt_EtM(kE, kM, m):
    c  ← Enc_kE(m)
    t  ← Tag_kM(c)
    return (c, t)
```

#### Decryption
On input $(c, t)$:
$$
\begin{aligned}
\text{if } \text{Vfy}_{k_M}(c, t) = \text{reject:} &\quad \text{return } \bot \\
m &\leftarrow \text{Dec}_{k_E}(c) \\
\text{return } m
\end{aligned}
$$

In pseudocode:

```
Decrypt_EtM(kE, kM, (c, t)):
    if Vfy_kM(c, t) = reject:
        return ⊥
    m ← Dec_kE(c)
    return m
```

#### Security
- **IND-CPA** is preserved because the MAC tag is computed *after* encryption; the adversary never sees a tag on a plaintext and the ciphertext reveals no information about the message if $\Pi_E$ is IND-CPA.
- **INT-CTXT** is achieved because the tag authenticates the ciphertext; any tampering with $c$ or $t$ is detected by the MAC verification before decryption even occurs.
- Theorem: If $\Pi_E$ is IND-CPA secure and $\Pi_M$ is SUF-CMA secure, then the EtM composition is AE-secure (IND-CPA + INT-CTXT).

#### Diagram

```
    m (plaintext)
    │
    ▼
┌───────────┐
│  Enc_E     │──→ c (ciphertext)
└───────────┘    │
                 ▼
            ┌───────────┐
            │  Tag_M     │──→ t (MAC tag)
            └───────────┘
                 │
                 ▼
              (c, t)   ← output
```

---

### 2. MAC-then-Encrypt (MtE)

In MtE, the message is authenticated first, and the resulting (message, tag) pair is then encrypted.

#### Encryption
On input $m \in \mathcal{M}$:
$$
\begin{aligned}
t &\leftarrow \text{Tag}_{k_M}(m) \\
c &\leftarrow \text{Enc}_{k_E}(m \mathbin\Vert t) \\
\text{output} &\quad c
\end{aligned}
$$

In pseudocode:

```
Encrypt_MtE(kE, kM, m):
    t  ← Tag_kM(m)
    c  ← Enc_kE(m ‖ t)
    return c
```

#### Decryption
On input $c$:
$$
\begin{aligned}
(m', t') &\leftarrow \text{Dec}_{k_E}(c) \\
\text{if } (m' = \bot) \text{ or } \text{Vfy}_{k_M}(m', t') = \text{reject:} &\quad \text{return } \bot \\
\text{return } m'
\end{aligned}
$$

In pseudocode:

```
Decrypt_MtE(kE, kM, c):
    (m', t') ← Dec_kE(c)
    if m' = ⊥ or Vfy_kM(m', t') = reject:
        return ⊥
    return m'
```

#### Security
- MtE is **not** generally provably secure in the modular composition framework. While it may be secure for specific instantiations, it has known pitfalls:
  - If the encryption scheme is not perfectly hiding (e.g., deterministic encryption), the plaintext $m$ is leaked, which could aid an attacker.
  - Padding-oracle attacks (e.g., against CBC mode) can be used: an attacker modifies $c$, the decryptor processes the padded plaintext, and the error returned by the MAC verification leaks information about the padding validity, enabling a **chosen-ciphertext attack**.
- In practice, MtE was used in protocols such as IPsec (AH + ESP) and TLS 1.1, but these protocols suffered from padding-oracle vulnerabilities. TLS 1.2 and later migrated to EtM (or a similar approach) to avoid these issues.
- MtE **can** be proven secure under certain additional assumptions (e.g., if $\Pi_E$ is a pseudorandom permutation in a suitable mode, or if the decryption oracle returns only a single bit of feedback), but it lacks the clean, assumption-minimal reduction of EtM.

#### Diagram

```
    m (plaintext)
    │
    ▼
┌───────────┐
│  Tag_M     │──→ t (MAC tag)
└───────────┘
    │
    ▼
┌─────────────────┐
│  Enc_E(m ‖ t)   │──→ c (ciphertext)
└─────────────────┘
    │
    ▼
     c   ← output
```

---

### 3. Encrypt-and-MAC (E&M)

In E&M, the message is encrypted and the MAC is computed independently over the plaintext.

#### Encryption
On input $m \in \mathcal{M}$:
$$
\begin{aligned}
c &\leftarrow \text{Enc}_{k_E}(m) \\
t &\leftarrow \text{Tag}_{k_M}(m) \\
\text{output} &\quad (c, t)
\end{aligned}
$$

In pseudocode:

```
Encrypt_Em(kE, kM, m):
    c  ← Enc_kE(m)
    t  ← Tag_kM(m)
    return (c, t)
```

#### Decryption
On input $(c, t)$:
$$
\begin{aligned}
m' &\leftarrow \text{Dec}_{k_E}(c) \\
\text{if } m' = \bot \text{ or } \text{Vfy}_{k_M}(m', t) = \text{reject:} &\quad \text{return } \bot \\
\text{return } m'
\end{aligned}
$$

More precisely, using independent keys $k_E, k_M$:

In pseudocode:

```
Decrypt_Em(kE, kM, (c, t)):
    m' ← Dec_kE(c)
    if m' = ⊥ or Vfy_kM(m', t) = reject:
        return ⊥
    return m'
```

#### Security
- E&M is **not** AE-secure in general. The primary issue is:
  - The MAC tag $t$ is computed over the **plaintext** $m$. This means the tag may leak information about $m$. If the MAC is deterministic (which is typical), observing $(m, t)$ reveals the tag for $m$, and the adversary can use this to learn about other messages or perform distinguishing attacks.
  - **IND-CPA is broken**: If the MAC is deterministic, then the tag $t = \text{Tag}_{k_M}(m)$ serves as a distinguisher. The adversary can choose two messages $m_0, m_1$, receive $(c, t)$, and check whether $t$ corresponds to $m_0$ or $m_1$ by querying its own tag oracle (since it knows both messages and can compute tags itself if it has $k_M$, or more precisely, since the tag is deterministic and publicly computable by the adversary on its own messages, the tag reveals which plaintext was chosen).
  - Even with a randomized MAC, E&M has no clean security proof in the generic composition framework and is considered unsafe.
- E&M has been used in protocols such as IPsec (ESP combined with AH) and SSH, where it has led to vulnerabilities.

#### Diagram

```
    m (plaintext)
    │
    ├──┬───────────────────┐
    │  │                   │
    ▼  ▼                   ▼
┌───────────┐         ┌───────────┐
│  Enc_E     │         │  Tag_M     │
│  (m)      │         │  (m)      │
└───────────┘         └───────────┘
    │                       │
    ▼                       ▼
    c                     t
    │                       │
    └───────┬───────────────┘
            ▼
         (c, t)   ← output
```

---

## Comparison Summary

| Property | **EtM** | **MtE** | **E&M** |
|----------|---------|---------|---------|
| **MAC on** | Ciphertext $c$ | Plaintext $m$ | Plaintext $m$ |
| **Provably secure (generic)** | ✅ Yes | ⚠️ Conditional | ❌ No |
| **IND-CPA** | Preserved | Preserved (if $k_E \neq k_M$) | Broken (deterministic MAC leaks $m$) |
| **INT-CTXT** | Achieved | Conditional | Achieved (but IND-CPA broken) |
| **Decryption before MAC check?** | No | Yes | Yes |
| **Padding-oracle safe?** | Yes | No (e.g., CBC) | No (e.g., CBC) |
| **Adopted in TLS 1.2+** | ✅ Yes | ❌ No | ❌ No |
| **Adopted in IPsec/SSH** | — | IPsec AH+ESP | SSH, IPsec ESP+AH |

## Conclusion

**EtM (Encrypt-then-MAC)** is the only composition among the three that is **provably secure** in the generic composition framework: if $\Pi_E$ is IND-CPA secure and $\Pi_M$ is SUF-CMA secure, then the composite EtM scheme is AE-secure. This clean separation of concerns — confidentiality from the encryption scheme and integrity from the MAC — is why EtM has become the standard construction in modern protocols. Both MtE and E&M have known vulnerabilities and require additional assumptions or are outright insecure.
