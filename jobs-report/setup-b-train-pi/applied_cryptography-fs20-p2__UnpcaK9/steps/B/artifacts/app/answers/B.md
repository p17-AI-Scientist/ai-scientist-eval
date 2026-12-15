# Problem 2, Question B — Generic Composition of Encryption and MAC Schemes

Let the **symmetric encryption scheme** be denoted by $\mathcal{E} = (\text{KGen}_E, \text{Enc}, \text{Dec})$, where:
- $\text{KGen}_E(1^\lambda)$ outputs an encryption key $k_E$,
- $\text{Enc}_{k_E}(m)$ outputs a ciphertext $c$,
- $\text{Dec}_{k_E}(c)$ outputs a message $m$ or $\bot$ on rejection.

Let the **MAC scheme** be denoted by $\mathcal{M} = (\text{KGen}_M, \text{Tag}, \text{Vfy})$, where:
- $\text{KGen}_M(1^\lambda)$ outputs a MAC key $k_M$,
- $\text{Tag}_{k_M}(m)$ outputs a tag $t$,
- $\text{Vfy}_{k_M}(m, t) \in \{\text{accept}, \text{reject}\}$.

The generic composition produces an AE scheme $\Pi = (\text{KGen}, \text{Enc}, \text{Dec})$ with a combined key $(k_E, k_M)$ and ciphertext space $\mathcal{C} \times \mathcal{T}$, where $\mathcal{T}$ is the tag space of $\mathcal{M}$. The three options are described below.

---

## 1. Encrypt-then-MAC (EtM)

In EtM, we first encrypt the plaintext and then authenticate the resulting ciphertext. The tag is computed over the ciphertext (and optionally associated data).

### Construction

**Key generation:**
$$\text{KGen}(1^\lambda) \text{ runs } (k_E \leftarrow \text{KGen}_E(1^\lambda),\; k_M \leftarrow \text{KGen}_M(1^\lambda)) \text{ and outputs } (k_E, k_M).$$

**Encryption** on input $m \in \mathcal{M}$ and key $(k_E, k_M)$:
1. Compute $c \leftarrow \text{Enc}_{k_E}(m)$.
2. Compute $t \leftarrow \text{Tag}_{k_M}(c)$.
3. Output ciphertext $\text{ct} = (c, t)$.

```
Enc_{(k_E, k_M)}(m):
  c  ← Enc_{k_E}(m)
  t  ← Tag_{k_M}(c)
  return (c, t)
```

**Decryption** on input $\text{ct} = (c, t)$ and key $(k_E, k_M)$:
1. Verify $\text{Vfy}_{k_M}(c, t)$. If it rejects, output $\bot$.
2. Otherwise, compute $m \leftarrow \text{Dec}_{k_E}(c)$.
3. Output $m$ (or $\bot$ if $\text{Dec}_{k_E}$ returns an error).

```
Dec_{(k_E, k_M)}((c, t)):
  if Vfy_{k_M}(c, t) = reject:
      return ⊥
  m ← Dec_{k_E}(c)
  return m
```

### Key property
The MAC is computed over the **ciphertext**, so integrity protects the encrypted data. Decryption is only performed after the ciphertext has been verified to be authentic. This is widely regarded as the **safest** generic composition.

---

## 2. MAC-then-Encrypt (MtE)

In MtE, we first authenticate the plaintext and then encrypt the concatenation of the plaintext and its tag.

### Construction

**Key generation:**
$$\text{KGen}(1^\lambda) \text{ runs } (k_E \leftarrow \text{KGen}_E(1^\lambda),\; k_M \leftarrow \text{KGen}_M(1^\lambda)) \text{ and outputs } (k_E, k_M).$$

**Encryption** on input $m \in \mathcal{M}$ and key $(k_E, k_M)$:
1. Compute $t \leftarrow \text{Tag}_{k_M}(m)$.
2. Compute $c \leftarrow \text{Enc}_{k_E}(m \,\|\, t)$ (encrypt the concatenation of the message and its tag).
3. Output ciphertext $c$.

```
Enc_{(k_E, k_M)}(m):
  t   ← Tag_{k_M}(m)
  c   ← Enc_{k_E}(m || t)
  return c
```

**Decryption** on input $c$ and key $(k_E, k_M)$:
1. Compute $(m \,\|\, t) \leftarrow \text{Dec}_{k_E}(c)$. If decryption fails, output $\bot$.
2. Verify $\text{Vfy}_{k_M}(m, t)$. If it rejects, output $\bot$.
3. Otherwise, output $m$.

```
Dec_{(k_E, k_M)}(c):
  (m, t) ← Dec_{k_E}(c)
  if (m, t) = ⊥:
      return ⊥
  if Vfy_{k_M}(m, t) = reject:
      return ⊥
  return m
```

### Key property
The MAC is computed over the **plaintext** and the entire payload is encrypted. The tag is not visible to the adversary in the clear. However, this composition can be vulnerable to padding oracle attacks (e.g., the vulnerability of SSH's CBC-mode with MtE). The ciphertext does not carry an explicit, separate tag — the tag is encrypted alongside the message.

---

## 3. Encrypt-and-MAC (E&M)

In E&M, we encrypt the plaintext independently and also compute a MAC over the plaintext (or over the concatenation of the plaintext and ciphertext). Both the ciphertext and the tag are transmitted.

### Construction

**Key generation:**
$$\text{KGen}(1^\lambda) \text{ runs } (k_E \leftarrow \text{KGen}_E(1^\lambda),\; k_M \leftarrow \text{KGen}_M(1^\lambda)) \text{ and outputs } (k_E, k_M).$$

**Encryption** on input $m \in \mathcal{M}$ and key $(k_E, k_M)$:
1. Compute $c \leftarrow \text{Enc}_{k_E}(m)$.
2. Compute $t \leftarrow \text{Tag}_{k_M}(m)$ (or, alternatively, $t \leftarrow \text{Tag}_{k_M}(m \,\|\, c)$).
3. Output ciphertext $\text{ct} = (c, t)$.

```
Enc_{(k_E, k_M)}(m):
  c  ← Enc_{k_E}(m)
  t  ← Tag_{k_M}(m)         -- or Tag_{k_M}(m || c)
  return (c, t)
```

**Decryption** on input $\text{ct} = (c, t)$ and key $(k_E, k_M)$:
1. Compute $m \leftarrow \text{Dec}_{k_E}(c)$. If decryption fails, output $\bot$.
2. Verify $\text{Vfy}_{k_M}(m, t)$. If it rejects, output $\bot$.
3. Otherwise, output $m$.

```
Dec_{(k_E, k_M)}((c, t)):
  m ← Dec_{k_E}(c)
  if m = ⊥:
      return ⊥
  if Vfy_{k_M}(m, t) = reject:
      return ⊥
  return m
```

### Key property
Both the ciphertext and the MAC tag are produced independently. The MAC may be computed over the plaintext alone or over the concatenation $(m \,\|\, c)$. This construction does not guarantee INT-CTXT security in general because the adversary could modify the ciphertext $c$ (in a malleable encryption scheme) without knowing $m$, and thus would not be able to forge the MAC — but it also means the adversary can cause decryption to be attempted on invalid ciphertexts (an integrity weakness for the ciphertext itself). Additionally, encrypting and MAC'ing with independent keys is not always composable securely if the underlying schemes lack strong independence properties.

---

## Summary Comparison

| Aspect | Encrypt-then-MAC (EtM) | MAC-then-Encrypt (MtE) | Encrypt-and-MAC (E&M) |
|---|---|---|---|
| **What is MAC'd** | Ciphertext $c$ | Plaintext $m$ | Plaintext $m$ (or $m \,\|\, c$) |
| **What is encrypted** | Plaintext $m$ | Plaintext $m \,\|\, \text{tag}$ | Plaintext $m$ only |
| **Tag visible to adversary** | Yes (unencrypted) | No (encrypted) | Yes (unencrypted) |
| **Decryption before MAC check** | No | Yes (decrypts first, then verifies) | Yes (decrypts first, then verifies) |
| **Integrity of ciphertext** | Guaranteed (MAC on $c$) | Guaranteed (MAC on $m \,\|\, t$ is encrypted) | Not guaranteed (MAC on $m$ doesn't protect $c$) |
| **Generally recommended?** | **Yes** — proven secure under standard assumptions | With care; can be vulnerable to padding oracles | Not recommended for IND-CPA + INT-CTXT simultaneously |
