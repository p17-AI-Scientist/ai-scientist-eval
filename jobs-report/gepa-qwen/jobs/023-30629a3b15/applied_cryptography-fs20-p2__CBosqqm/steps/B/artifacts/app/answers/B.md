# Problem 2B: Generic Composition for Authenticated Encryption

We are given:

- A **symmetric encryption scheme** $\mathcal{SE} = (\mathcal{K}_E, \mathcal{E}, \mathcal{D})$ with algorithms:
  - $\mathcal{K}_E(1^\lambda)$ — key generation, outputs key $k_E$.
  - $\mathcal{E}_{k_E}(m)$ — encryption, outputs ciphertext $C$.
  - $\mathcal{D}_{k_E}(C)$ — decryption, outputs plaintext $m$ or $\bot$.

- A **MAC scheme** $\mathcal{M} = (\mathcal{K}_M, \mathcal{T}, \mathcal{V})$ with algorithms:
  - $\mathcal{K}_M(1^\lambda)$ — key generation, outputs key $k_M$.
  - $\mathcal{T}_{k_M}(m)$ — tag generation, outputs a tag $\tau$.
  - $\mathcal{V}_{k_M}(m, \tau)$ — verification, outputs $1$ (accept) or $0$ (reject).

Each composition produces an AE scheme $\mathcal{AE} = (\mathcal{K}, \mathcal{E}, \mathcal{D})$ with a combined key $k$ and combined encrypt/decrypt algorithms.

---

## 1. Encrypt-then-MAC (EtM)

This is the **composition order that is provably secure** under standard assumptions. The encryption is performed first, then a MAC is computed over the resulting ciphertext.

### Key Generation

```
k_E ← K_E(1^λ)
k_M ← K_M(1^λ)
k = (k_E, k_M)    // pair both keys
```

### Encryption

On input a key $k = (k_E, k_M)$ and a message $m$:

```
C ← E_{k_E}(m)          // 1. Encrypt the message
τ ← T_{k_M}(C)          // 2. MAC the ciphertext
return (C, τ)           // 3. Output the pair (ciphertext, tag)
```

### Decryption

On input a key $k = (k_E, k_M)$ and a ciphertext $(C, \tau)$:

```
if V_{k_M}(C, τ) = 0:     // 1. First verify the MAC tag
    return ⊥              //    Reject if the tag is invalid
else:
    m ← D_{k_E}(C)        // 2. Only then decrypt the ciphertext
    return m
```

### Security Note

EtM is **secure** (achieves INT-CTXT and IND-CPA, hence IND-CCA2) provided the encryption scheme is IND-CPA secure and the MAC is strongly unforgeable (SUF-CMA). The order matters critically: verifying the MAC before decryption prevents padding-oracle and other chosen-ciphertext attacks that target the decryption oracle. This was the central result of Bellare and Namprempre (2000).

---

## 2. MAC-then-Encrypt (MtE)

In this approach, a MAC tag is first computed over the plaintext, and then the concatenation of the message and the tag is encrypted.

### Key Generation

```
k_E ← K_E(1^λ)
k_M ← K_M(1^λ)
k = (k_E, k_M)
```

### Encryption

On input a key $k = (k_E, k_M)$ and a message $m$:

```
τ ← T_{k_M}(m)           // 1. MAC the message
C ← E_{k_E}(m || τ)     // 2. Encrypt the concatenation of message and tag
return C                 // 3. Output the single ciphertext
```

### Decryption

On input a key $k = (k_E, k_M)$ and a ciphertext $C$:

```
(m || τ) ← D_{k_E}(C)    // 1. First decrypt
if V_{k_M}(m, τ) = 0:    // 2. Then verify the MAC tag
    return ⊥             //    Reject if the tag is invalid
else:
    return m
```

### Security Note

MtE **can be insecure** when combined with certain encryption schemes. Specifically, when the encryption scheme uses a stream cipher (e.g., AES-CTR) or CBC mode, the MAC tag is encrypted under an XOR-based mode, and an adversary who knows part of the structure of $m \mathbin{\|} \tau$ can manipulate the ciphertext and thereby flip bits in the tag after decryption. This breaks the integrity guarantee. MtE was used in protocols such as IPsec (ESP) and TLS 1.0/1.1, which is why those protocols were vulnerable to certain attacks. MtE is secure if the underlying encryption provides ciphertext integrity (or if a proper mode like encrypting the padded concatenation with a secure block cipher mode is used), but it is **not universally secure** as a generic composition.

---

## 3. Encrypt-and-MAC (E&M)

In this approach, both the encryption and the MAC are computed independently over the plaintext, and the outputs are concatenated.

### Key Generation

```
k_E ← K_E(1^λ)
k_M ← K_M(1^λ)
k = (k_E, k_M)
```

### Encryption

On input a key $k = (k_E, k_M)$ and a message $m$:

```
C ← E_{k_E}(m)          // 1. Encrypt the message
τ ← T_{k_M}(m)          // 2. MAC the plaintext
return (C, τ)           // 3. Output the pair (ciphertext, tag)
```

### Decryption

On input a key $k = (k_E, k_M)$ and a ciphertext $(C, \tau)$:

```
m ← D_{k_E}(C)          // 1. Decrypt the ciphertext
if V_{k_M}(m, τ) = 0:   // 2. Verify the MAC tag over the plaintext
    return ⊥
else:
    return m
```

### Security Note

E&M **can leak information** about the plaintext to an adversary who observes ciphertexts, because the MAC tag $\tau = \mathcal{T}_{k_M}(m)$ is a deterministic function of the message (for most MAC constructions). Even without the decryption oracle, the tag may reveal information about $m$, breaking IND-CPA. Additionally, E&M does not necessarily provide INT-CTXT because the decryption is performed before verification, allowing the decryption oracle to be queried with maliciously constructed ciphertexts.

E&M is **not a secure generic composition** in general. Theoretically, it provides confidentiality only if the encryption is IND-CPA secure **and** the MAC is deterministic but leaks no information about the message (which is incompatible with EUF-CMA security for most MACs). The simultaneous IND-CCA2 security of E&M was shown to hold under very strong assumptions, making it impractical as a general-purpose construction.

---

## Comparison Summary

| Aspect | EtM | MtE | E&M |
|--------|-----|-----|-----|
| **MAC computed over** | Ciphertext $C$ | Message $m$ | Message $m$ |
| **Encryption of** | Only $m$ | $m \mathbin{\|} \tau$ | Only $m$ |
| **Verify before decrypt?** | **Yes** | No (decrypt first) | No (decrypt first) |
| **Generic composition secure?** | **Yes** | Conditional | No (generally insecure) |
| **Ciphertext size** | $|C| + |\tau|$ | $|E(m \mathbin{\|} \tau)|$ | $|C| + |\tau|$ |
| **Used in practice** | IPsec (auth header), GCM (structurally) | IPsec ESP, TLS (deprecated) | Rare / not recommended |

---

## Formal Composition Algorithms

For completeness, here are the combined algorithms for each composition:

### EtM
$$
\begin{aligned}
\mathcal{K}(1^\lambda) &: (k_E, k_M) \leftarrow \mathcal{K}_E(1^\lambda),\; \mathcal{K}_M(1^\lambda);\;\text{return }(k_E, k_M) \\
\mathcal{E}_{(k_E,k_M)}(m) &: C \leftarrow \mathcal{E}_{k_E}(m),\; \tau \leftarrow \mathcal{T}_{k_M}(C);\;\text{return }(C, \tau) \\
\mathcal{D}_{(k_E,k_M)}(C, \tau) &: \text{if } \mathcal{V}_{k_M}(C, \tau) = 0 \text{ return } \bot; \\
&\quad\text{return } \mathcal{D}_{k_E}(C)
\end{aligned}
$$

### MtE
$$
\begin{aligned}
\mathcal{K}(1^\lambda) &: (k_E, k_M) \leftarrow \mathcal{K}_E(1^\lambda),\; \mathcal{K}_M(1^\lambda);\;\text{return }(k_E, k_M) \\
\mathcal{E}_{(k_E,k_M)}(m) &: \tau \leftarrow \mathcal{T}_{k_M}(m),\; C \leftarrow \mathcal{E}_{k_E}(m \mathbin{\|} \tau);\;\text{return } C \\
\mathcal{D}_{(k_E,k_M)}(C) &: (m, \tau) \leftarrow \mathcal{D}_{k_E}(C);\; \text{if } \mathcal{V}_{k_M}(m, \tau) = 0 \text{ return } \bot; \\
&\quad\text{return } m
\end{aligned}
$$

### E&M
$$
\begin{aligned}
\mathcal{K}(1^\lambda) &: (k_E, k_M) \leftarrow \mathcal{K}_E(1^\lambda),\; \mathcal{K}_M(1^\lambda);\;\text{return }(k_E, k_M) \\
\mathcal{E}_{(k_E,k_M)}(m) &: C \leftarrow \mathcal{E}_{k_E}(m),\; \tau \leftarrow \mathcal{T}_{k_M}(m);\;\text{return }(C, \tau) \\
\mathcal{D}_{(k_E,k_M)}(C, \tau) &: m \leftarrow \mathcal{D}_{k_E}(C);\; \text{if } \mathcal{V}_{k_M}(m, \tau) = 0 \text{ return } \bot; \\
&\quad\text{return } m
\end{aligned}
$$
