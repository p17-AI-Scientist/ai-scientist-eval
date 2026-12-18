# Problem 2, Question B — Composing Symmetric Encryption and MAC for Authenticated Encryption

Given a symmetric encryption scheme $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ and a secure MAC scheme $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$, there are three standard ways to compose them into an Authenticated Encryption (AE) scheme $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$. Below, I describe each approach in detail, including key derivation, encryption algorithm, and decryption algorithm.

---

## Notation

- $k_E \leftarrow \mathsf{KGen}_E(1^\lambda)$ — encryption key
- $k_M \leftarrow \mathsf{KGen}_M(1^\lambda)$ — MAC key
- $k = (k_E, k_M)$ — combined key pair
- $m \in \{0, 1\}^*$ — plaintext message
- $c$ — ciphertext (from encryption)
- $\tau$ — MAC tag
- $\mathsf{Enc}_{k_E}(m)$ — encryption of $m$ under key $k_E$
- $\mathsf{Tag}_{k_M}(\cdot)$ — MAC tag computation under key $k_M$
- $\mathsf{Vfy}_{k_M}(\cdot, \cdot)$ — MAC verification: returns $1$ (accept) or $0$ (reject)
- $\mathsf{Dec}_{k_E}(c)$ — decryption of ciphertext $c$ under key $k_E$
- $\perp$ — decryption failure / invalid tag indicator

---

## 1. Encrypt-then-MAC (EtM)

### Overview

In **Encrypt-then-MAC**, the plaintext is first encrypted, and then a MAC is computed over the resulting ciphertext. This is the **composition proven secure in the strongest sense** (Bellare–Namprempre 2000): EtM is AE-secure whenever $\Pi_E$ is IND-CPA secure and $\Pi_M$ is EUF-CMA secure.

### Algorithms

**Key generation:**
$$\mathsf{KGen}(1^\lambda):\quad k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda),\quad k_M \xleftarrow{\$} \mathsf{KGen}_M(1^\lambda),\quad \text{output } k = (k_E, k_M)$$

**Encryption** $\mathsf{Enc}_k(m)$:
1. $c \leftarrow \mathsf{Enc}_{k_E}(m)$
2. $\tau \leftarrow \mathsf{Tag}_{k_M}(c)$
3. Output the ciphertext: $\phantom{}(c, \tau)$

**Decryption** $\mathsf{Dec}_k(c, \tau)$:
1. If $\mathsf{Vfy}_{k_M}(c, \tau) = 0$, output $\perp$ (verification fails).
2. Otherwise, $m \leftarrow \mathsf{Dec}_{k_E}(c)$.
3. Output $m$.

### Key observation

The MAC covers the **ciphertext**, not the plaintext. Decryption is performed **only after** MAC verification succeeds. This order prevents padding oracle and related attacks, because an invalid ciphertext is rejected before any decryption takes place.

---

## 2. MAC-then-Encrypt (MtE)

### Overview

In **MAC-then-Encrypt**, a MAC is first computed over the plaintext, and then both the plaintext and the tag are encrypted together. MtE was used in protocols such as IPsec (AH+ESP). However, MtE is **not secure under all circumstances**: the encryption scheme must provide integrity of ciphertexts (or equivalently, MtE requires $\Pi_E$ to be secure against chosen-ciphertext attacks, or at minimum, MtE can leak information about the tag if the encryption scheme is not strongly authenticated). The standard result states that MtE is AE-secure only when $\Pi_E$ is itself CCA-secure (or under additional structural assumptions on $\Pi_E$).

### Algorithms

**Key generation:**
$$\mathsf{KGen}(1^\lambda):\quad k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda),\quad k_M \xleftarrow{\$} \mathsf{KGen}_M(1^\lambda),\quad \text{output } k = (k_E, k_M)$$

**Encryption** $\mathsf{Enc}_k(m)$:
1. $\tau \leftarrow \mathsf{Tag}_{k_M}(m)$
2. $c \leftarrow \mathsf{Enc}_{k_E}(m \Vert \tau)$ (encrypt the concatenation of plaintext and tag)
3. Output the ciphertext: $c$

**Decryption** $\mathsf{Dec}_k(c)$:
1. $(m', \tau') \leftarrow \mathsf{Dec}_{k_E}(c)$
2. If $\mathsf{Dec}_{k_E}(c) = \perp$, output $\perp$.
3. If $\mathsf{Vfy}_{k_M}(m', \tau') = 0$, output $\perp$ (tag verification fails).
4. Otherwise, output $m'$.

### Key observation

The MAC is computed over the **plaintext**, and both are encrypted together. A well-known issue is that if $\Pi_E$ is a malleable encryption scheme (e.g., a stream cipher or a block cipher in CTR mode), an adversary can modify $c$ in a way that transforms $m'$ in a predictable manner, and the modified ciphertext may still pass MAC verification if the transformation preserves the tag. Additionally, if decryption is performed before MAC verification (as is natural here), decryption errors can leak information about the plaintext (padding oracle attacks in the case of CBC mode).

---

## 3. Encrypt-and-MAC (E&M)

### Overview

In **Encrypt-and-MAC**, the MAC is computed over the plaintext and the plaintext is encrypted, **independently and in parallel**. The final ciphertext is the concatenation (or interleaving) of the ciphertext and the tag. This approach was used in protocols such as SSH (legacy modes). E&M provides a form of authentication and confidentiality, but it has notable drawbacks: the MAC may leak information about the plaintext (since the tag is computed on the unencrypted message), and this can undermine IND-CPA security. Thus, E&M is **generally not AE-secure** in the standard sense unless additional conditions hold.

### Algorithms

**Key generation:**
$$\mathsf{KGen}(1^\lambda):\quad k_E \xleftarrow{\$} \mathsf{KGen}_E(1^\lambda),\quad k_M \xleftarrow{\$} \mathsf{KGen}_M(1^\lambda),\quad \text{output } k = (k_E, k_M)$$

**Encryption** $\mathsf{Enc}_k(m)$:
1. $\tau \leftarrow \mathsf{Tag}_{k_M}(m)$
2. $c \leftarrow \mathsf{Enc}_{k_E}(m)$
3. Output the ciphertext: $(c, \tau)$

**Decryption** $\mathsf{Dec}_k(c, \tau)$:
1. $m' \leftarrow \mathsf{Dec}_{k_E}(c)$
2. If $\mathsf{Dec}_{k_E}(c) = \perp$, output $\perp$.
3. If $\mathsf{Vfy}_{k_M}(m', \tau) = 0$, output $\perp$.
4. Otherwise, output $m'$.

### Key observation

Both the MAC and the encryption are applied to the **plaintext** independently. The tag $\tau$ is sent in the clear (unencrypted), which means an adversary who cannot decrypt may still be able to distinguish encryptions if the MAC tag leaks information about $m$. This violates IND-CPA. Furthermore, since the tag is not protected by encryption, it provides no authentication guarantee to an adversary who cannot break the encryption, but it does not protect the ciphertext either. E&M is **not** recommended for general use as an AE construction.

---

## Summary Comparison

| Composition | MAC covers | Order of operations | Security guarantee |
|---|---|---|---|
| **EtM** (Encrypt-then-MAC) | Ciphertext $c$ | Encrypt, then MAC | Secure if $\Pi_E$ is IND-CPA and $\Pi_M$ is EUF-CMA ✅ |
| **MtE** (MAC-then-Encrypt) | Plaintext $m$ | MAC, then Encrypt | Secure only if $\Pi_E$ is CCA-secure ⚠️ |
| **E&M** (Encrypt-and-MAC) | Plaintext $m$ (independently) | Both in parallel | Not AE-secure (tag leaks info) ❌ |

**Conclusion:** EtM is the recommended composition. It provides the cleanest security proof, separates the roles of encryption (confidentiality) and MAC (integrity) cleanly, and protects against all known practical attacks (including padding oracles). This is why EtM is used in modern protocols such as TLS 1.3 (which uses AES-GCM internally as a combined AEAD, but when composed separately, uses EtM semantics).
