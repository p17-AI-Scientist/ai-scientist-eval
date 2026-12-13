# Problem 2B: Generic Composition for Authenticated Encryption

## Overview

Given a symmetric encryption scheme $\Pi_E = (\text{KGen}_E, \text{Enc}_E, \text{Dec}_E)$ and a message authentication code (MAC) scheme $\Pi_M = (\text{KGen}_M, \text{Tag}, \text{Vfy})$, we can compose them into an authenticated encryption (AE) scheme. There are three canonical ways to do this, commonly known as **Encrypt-then-MAC (EtM)**, **MAC-then-Encrypt (MtE)**, and **Encrypt-and-MAC (E&M)**.

Below, I describe each composition in detail, specifying the key generation, encryption, and decryption algorithms.

---

## 1. Encrypt-then-MAC (EtM)

### Description

In the EtM paradigm, we first encrypt the message, then compute a MAC over the resulting ciphertext. The MAC tag is appended to the ciphertext. This is the composition recommended by NIST (e.g., in the AES-GCM mode of operation) and is the only generic composition proven to achieve AE security unconditionally — i.e., it provides both IND-CPA and INT-CTXT security under the minimal assumptions that the encryption scheme is IND-CPA secure and the MAC is strongly unforgeable under chosen-message attacks (SUF-CMA).

### Algorithms

Let $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and $k_M \leftarrow \text{KGen}_M(1^\lambda)$ be independently generated keys.

- **Key Generation:** $(k_E, k_M) \xleftarrow{\$} \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$

- **Encryption** $\text{Enc}((k_E, k_M), m)$:
  1. $c \leftarrow \text{Enc}_E(k_E, m)$
  2. $t \leftarrow \text{Tag}(k_M, c)$
  3. Output the ciphertext as the pair $(c, t)$

- **Decryption** $\text{Dec}((k_E, k_M), (c, t))$:
  1. If $\text{Vfy}(k_M, c, t) \neq 1$, output $\bot$ (reject).
  2. $m \leftarrow \text{Dec}_E(k_E, c)$
  3. Output $m$

### Security

The EtM composition is provably AE-secure: if $\Pi_E$ is IND-CPA secure and $\Pi_M$ is SUF-CMA secure, then the resulting composition is AE-secure (IND-CPA + INT-CTXT). The key insight is that decryption is only attempted after the MAC is verified, which prevents padding oracle and other decryption-oracle attacks.

### Diagram

```
Encryption:
    m ──┬──► Enc_E(k_E, ·) ──► c ──┬──► Tag(k_M, ·) ──► t
                                        │
                                        ▼
                                   (c, t) = ciphertext

Decryption:
    (c, t) ──┬──► Vfy(k_M, c, ·) ──► 1? ──┬──► 0 (reject)
                  │                         │
                  └──► 1 ──► Dec_E(k_E, ·) ──► m
```

---

## 2. MAC-then-Encrypt (MtE)

### Description

In the MtE paradigm, we first compute a MAC over the plaintext, then encrypt the concatenation of the message and the tag. The resulting ciphertext is the encryption of $(m, t)$. This composition was used in protocols such as SSH and IPsec.

### Algorithms

Let $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and $k_M \leftarrow \text{KGen}_M(1^\lambda)$ be independently generated keys.

- **Key Generation:** $(k_E, k_M) \xleftarrow{\$} \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$

- **Encryption** $\text{Enc}((k_E, k_M), m)$:
  1. $t \leftarrow \text{Tag}(k_M, m)$
  2. $c \leftarrow \text{Enc}_E(k_E, (m, t))$
  3. Output $c$ as the ciphertext

- **Decryption** $\text{Dec}((k_E, k_M), c)$:
  1. $(m', t') \leftarrow \text{Dec}_E(k_E, c)$
  2. If $\text{Vfy}(k_M, m', t') \neq 1$, output $\bot$ (reject).
  3. Output $m'$

### Security

MtE is **not** provably AE-secure in general. It can provide IND-CPA security (since the encryption hides both the message and the tag), but it may fail to provide INT-CTXT security. The reason is that the MAC is computed over the *plaintext*, and decryption is always attempted before checking the tag. This opens the door to attacks when the encryption scheme is not perfectly secret: an adversary may modify the ciphertext in a way that, after decryption, produces a tagged message that still verifies. For example, if the encryption is malleable (e.g., a stream cipher with bit-flipping), the adversary could flip bits in the encrypted $(m, t)$, causing corresponding bit flips in the decrypted $(m', t')$, potentially creating a valid forgery if the MAC is vulnerable to such manipulations.

That said, MtE can be secure in practice when used with encryption schemes that are resistant to such malleability attacks, and it is widely deployed. However, it lacks a clean security proof under general assumptions.

### Diagram

```
Encryption:
    m ──┬──► Tag(k_M, ·) ──► t
         │                      │
         └───► (m, t) ──► Enc_E(k_E, ·) ──► c = ciphertext

Decryption:
    c ──► Dec_E(k_E, ·) ──► (m', t')
                        │
                        └──► Vfy(k_M, m', t') ──► 1? ──┬──► m'
                                                           │
                                                           └──► ⊥ (reject)
```

---

## 3. Encrypt-and-MAC (E&M)

### Description

In the E&M paradigm, we encrypt the message and compute a MAC over the plaintext *independently and in parallel*. The resulting ciphertext is the concatenation (or pair) of the encryption of the message and the MAC tag. This composition is used, for example, in TLS 1.2's cipher suites.

### Algorithms

Let $k_E \leftarrow \text{KGen}_E(1^\lambda)$ and $k_M \leftarrow \text{KGen}_M(1^\lambda)$ be independently generated keys.

- **Key Generation:** $(k_E, k_M) \xleftarrow{\$} \text{KGen}_E(1^\lambda) \times \text{KGen}_M(1^\lambda)$

- **Encryption** $\text{Enc}((k_E, k_M), m)$:
  1. $c \leftarrow \text{Enc}_E(k_E, m)$
  2. $t \leftarrow \text{Tag}(k_M, m)$
  3. Output the ciphertext as the pair $(c, t)$

- **Decryption** $\text{Dec}((k_E, k_M), (c, t))$:
  1. $m' \leftarrow \text{Dec}_E(k_E, c)$
  2. If $\text{Vfy}(k_M, m', t') \neq 1$, output $\bot$ (reject).
  3. Output $m'$

### Security

E&M is also **not** provably AE-secure in general. The MAC tag $t$ is computed over the plaintext and is thus sent in the clear alongside the ciphertext $c$. This leaks information about the plaintext, which can break IND-CPA security. Specifically, an adversary could use the tag to distinguish between encryptions of two chosen messages if the MAC reveals any partial information about $m$. For E&M to be IND-CPA secure, the MAC must be "non-informative" about the plaintext (i.e., the tag on any message must be indistinguishable from random), which is a very strong requirement.

E&M may provide INT-CTXT security in some cases (since the tag authenticates the plaintext and the decryption oracle check will reject invalid tags), but it fails IND-CPA in general. Thus, E&M does not achieve full AE security under standard assumptions.

### Diagram

```
Encryption:
    m ──┬──► Enc_E(k_E, ·) ──► c ──┐
         │                           ├──► (c, t) = ciphertext
    m ──┴──► Tag(k_M, ·) ──► t ──┘

Decryption:
    (c, t) ──► c ──► Dec_E(k_E, ·) ──► m'
              │
              └──► t ──► Vfy(k_M, m', t) ──► 1? ──┬──► m'
                                                     │
                                                     └──► ⊥ (reject)
```

---

## Summary Comparison

| Composition | What is MAC'd? | Order | AE-Secure? | Notes |
|-------------|---------------|-------|------------|-------|
| **EtM** (Encrypt-then-MAC) | Ciphertext $c$ | Encrypt first, then MAC | **Yes** (under IND-CPA + SUF-CMA) | Recommended; used in AES-GCM; only one proven secure under general assumptions |
| **MtE** (MAC-then-Encrypt) | Plaintext $m$ | MAC first, then encrypt entire $(m, t)$ | **Not provably** | Widely deployed (SSH, IPsec); decryption before MAC check can leak info via malleability |
| **E&M** (Encrypt-and-MAC) | Plaintext $m$ | Both in parallel | **Not provably** | Tag reveals plaintext info; breaks IND-CPA; used in TLS 1.2 |

### Formal Security Statement

For a composition $\Pi = \text{Comp}(\Pi_E, \Pi_M)$:

1. **EtM**: $\text{Adv}_{\Pi}^{\text{ae}}(\mathcal{A}) \leq \text{Adv}_{\Pi_E}^{\text{ind-cpa}}(\mathcal{A}_1) + \text{Adv}_{\Pi_M}^{\text{suf-cma}}(\mathcal{A}_2)$

2. **MtE**: No general reduction. Security depends on the specific encryption scheme (e.g., requires ciphertext indistinguishability under chosen-ciphertext attacks or non-malleability).

3. **E&M**: May leak plaintext via the MAC tag; IND-CPA requires that the MAC tag be pseudorandom/uninformative about the message, which is atypical.

### References

- M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1880, pp. 571–587, Springer, 2000.
- M. Bellare and C. Namprempre, "Authenticated Encryption with Related Keys," *Lecture Notes in Computer Science*, vol. 2274, pp. 477–494, Springer, 2002.
