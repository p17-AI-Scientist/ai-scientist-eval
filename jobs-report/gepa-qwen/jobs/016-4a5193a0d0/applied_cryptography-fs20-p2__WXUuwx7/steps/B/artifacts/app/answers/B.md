# Problem 2B: Generic Composition of Symmetric Encryption and MAC

## Setup

Let the symmetric encryption scheme be $\Pi_E = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ with key $k_e \leftarrow \mathsf{KGen}_E(1^\lambda)$, encryption $\mathsf{Enc}_{k_e}(m; r)$, and decryption $\mathsf{Dec}_{k_e}(c)$, where $m \in \{0,1\}^*$ is a message, $c \in \{0,1\}^*$ is a ciphertext, and $r$ denotes optional randomness.

Let the message authentication code (MAC) scheme be $\Pi_M = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ with key $k_m \leftarrow \mathsf{KGen}_M(1^\lambda)$, tag generation $t = \mathsf{Tag}_{k_m}(m)$, and verification $b = \mathsf{Vfy}_{k_m}(m, t) \in \{\top, \bot\}$, where $m \in \{0,1\}^*$ is a message and $t \in \{0,1\}^*$ is a tag.

We build an AE scheme $\Pi = (\mathsf{KGen}, \mathsf{Enc}, \mathsf{Dec})$ as follows.

---

## 1. Encrypt-then-MAC (EtM)

In Encrypt-then-MAC, encryption is performed first, and the MAC is computed over the resulting ciphertext. This is widely regarded as the **safest** generic composition and is the approach used in protocols such as IPsec and TLS 1.3.

### Key Generation

$$\mathsf{KGen}(1^\lambda):$$
1. Generate encryption key $k_e \leftarrow \mathsf{KGen}_E(1^\lambda)$.
2. Generate MAC key $k_m \leftarrow \mathsf{KGen}_M(1^\lambda)$.
3. Output composite key $k = (k_e, k_m)$.

### Encryption: $\mathsf{Enc}_k(m)$

```
1. c ← Enc_{k_e}(m);        // Encrypt the plaintext
2. t ← Tag_{k_m}(c);        // MAC the ciphertext
3. Output the AE ciphertext (c, t).
```

**Diagram:**
```
         m (plaintext)
          │
          ▼
    ┌───────────┐
    │  Enc      │───► c (ciphertext)
    │  (k_e)    │
    └───────────┘
          │
          ▼
    ┌───────────┐
    │  Tag      │───► t (MAC tag)
    │  (k_m)    │
    └───────────┘
          │
          ▼
    (c, t)  ←  AE ciphertext
```

### Decryption: $\mathsf{Dec}_k(c, t)$

```
1. b ← Vfy_{k_m}(c, t);    // Verify the MAC on the ciphertext first
2. if b ≠ ⊤ then return ⊥; // Reject on verification failure
3. m ← Dec_{k_e}(c);       // Decrypt only if MAC is valid
4. Output m (or ⊥ if decryption yields an error).
```

**Diagram:**
```
    (c, t)  ←  AE ciphertext
       │
       ▼
  ┌───────────┐
  │  Vfy      │───► b ∈ {⊤, ⊥}
  │  (k_m)    │
  └───────────┘
       │
    ⊤  │  ⊥
       │  ▼
   ┌───┘  ⊥ (rejection)
   ▼
┌───────────┐
│  Dec      │───► m (plaintext) or ⊥
│  (k_e)    │
└───────────┘
```

**Key property:** The MAC covers only the ciphertext, not the plaintext. Because verification occurs before decryption, EtM is inherently resistant to adaptive chosen-ciphertext attacks (CCA) when the underlying MAC is secure.

---

## 2. MAC-then-Encrypt (MtE)

In MAC-then-Encrypt, the MAC is computed over the plaintext first, and then both the plaintext and the tag are encrypted together. This approach was used in SSH and WEP (though with critical flaws in those contexts).

### Key Generation

$$\mathsf{KGen}(1^\lambda):$$
1. Generate encryption key $k_e \leftarrow \mathsf{KGen}_E(1^\lambda)$.
2. Generate MAC key $k_m \leftarrow \mathsf{KGen}_M(1^\lambda)$.
3. Output composite key $k = (k_e, k_m)$.

### Encryption: $\mathsf{Enc}_k(m)$

```
1. t ← Tag_{k_m}(m);        // MAC the plaintext
2. c ← Enc_{k_e}(m ∥ t);     // Encrypt the concatenation of m and t
3. Output the AE ciphertext c.
```

(Here, $\|$ denotes string concatenation. An alternative encoding $c \leftarrow \mathsf{Enc}_{k_e}((m, t))$ with a canonical pairing encoding is equally valid.)

**Diagram:**
```
         m (plaintext)
          │
          ├──┐
          ▼  ▼
    ┌───────────┐
    │  Tag      │───► t (MAC tag)
    │  (k_m)    │
    └───────────┘
          │
          ▼
    m ∥ t  (plaintext with tag)
          │
          ▼
    ┌───────────┐
    │  Enc      │───► c (ciphertext)
    │  (k_e)    │
    └───────────┘
          │
          ▼
         c   ←  AE ciphertext
```

### Decryption: $\mathsf{Dec}_k(c)$

```
1. (m ∥ t) ← Dec_{k_e}(c);   // Decrypt to recover m and t
2. if m is invalid format then return ⊥;
3. b ← Vfy_{k_m}(m, t);      // Verify the MAC on the recovered plaintext
4. if b ≠ ⊤ then return ⊥;  // Reject on verification failure
5. Output m.
```

**Diagram:**
```
         c  ←  AE ciphertext
          │
          ▼
    ┌───────────┐
    │  Dec      │───► (m ∥ t) or ⊥
    │  (k_e)    │
    └───────────┘
          │
          ▼
     ┌───────────┐
     │  Vfy      │───► b ∈ {⊤, ⊥}
     │  (k_m)    │
     └───────────┘
          │
       ⊤  │  ⊥
          │  ▼
      ┌───┘  ⊥ (rejection)
      ▼
     m (plaintext)
```

**Key property:** The MAC covers the plaintext, and then everything (including the tag) is encrypted. The decryption must be completed before MAC verification can occur, which exposes MtE to potential vulnerabilities in some settings if the encryption scheme does not provide integrity.

---

## 3. Encrypt-and-MAC (E&M)

In Encrypt-and-MAC, the plaintext is encrypted and the MAC is computed independently (in parallel) over the plaintext. Both the ciphertext and the tag are transmitted.

### Key Generation

$$\mathsf{KGen}(1^\lambda):$$
1. Generate encryption key $k_e \leftarrow \mathsf{KGen}_E(1^\lambda)$.
2. Generate MAC key $k_m \leftarrow \mathsf{KGen}_M(1^\lambda)$.
3. Output composite key $k = (k_e, k_m)$.

### Encryption: $\mathsf{Enc}_k(m)$

```
1. c ← Enc_{k_e}(m);           // Encrypt the plaintext
2. t ← Tag_{k_m}(m);           // MAC the plaintext
3. Output the AE ciphertext (c, t).
```

**Diagram:**
```
         m (plaintext)
          │
     ┌────┴────┐
     ▼         ▼
┌──────────┐ ┌───────────┐
│  Enc     │ │  Tag      │
│  (k_e)   │ │  (k_m)    │
└──────────┘ └───────────┘
     │          │
     ▼          ▼
     c          t
      \        /
       └──────┘
          │
          ▼
    (c, t)  ←  AE ciphertext
```

### Decryption: $\mathsf{Dec}_k(c, t)$

```
1. b ← Vfy_{k_m}(m', t);    // m' is not yet available — see note
```

**More precisely, decryption must first decrypt to recover m':**
```
1. m' ← Dec_{k_e}(c);        // Decrypt to recover m'
2. if m' = ⊥ then return ⊥;
3. b ← Vfy_{k_m}(m', t);     // Verify the MAC on the recovered plaintext
4. if b ≠ ⊤ then return ⊥;  // Reject on verification failure
5. Output m'.
```

**Diagram:**
```
    (c, t)  ←  AE ciphertext
       │
  ┌────┴─────┐
  ▼          │
┌───────┐    │
│  Dec  │    │
│(k_e)  │    │
└───┬───┘    │
    │        │
    ▼        │
    m' ──────┼──►
             │
      ┌──────┴──────┐
      │  Vfy        │───► b ∈ {⊤, ⊥}
      │  (k_m)      │
      └──────┬──────┘
             │
          ⊤  │  ⊥
             │  ▼
         ┌───┘  ⊥ (rejection)
         ▼
        m' (plaintext)
```

**Key property:** Both the ciphertext and the tag are derived independently from the plaintext. A potential concern is that the MAC might leak information about the plaintext (e.g., via tag malleability or side channels). Additionally, if the encryption scheme is not IND-CPA secure, the MAC output itself could leak information about the message.

---

## Summary Comparison

| Property | Encrypt-then-MAC (EtM) | MAC-then-Encrypt (MtE) | Encrypt-and-MAC (E&M) |
|----------|:---------------------:|:---------------------:|:-------------------:|
| **Tag input** | Ciphertext $c$ | Plaintext $m$ | Plaintext $m$ |
| **Enc input** | Plaintext $m$ | $(m \parallel t)$ | Plaintext $m$ |
| **Verified before Dec?** | Yes | No | No |
| **Ciphertext format** | $(c, t)$ | $c$ (includes tag) | $(c, t)$ |
| **CCA security** | ✅ Proven secure (if Enc is CPA-secure and MAC is EUF-CMA) | ⚠️ Not proven in general; requires specific conditions | ⚠️ Not recommended; MAC may leak info about plaintext |
| **Used in** | IPsec, TLS 1.3 | SSH (legacy), WEP (flawed) | Not commonly recommended |

### Notes on Security

- **EtM** is the only composition that enjoys a **provably secure** generic construction: if $\Pi_E$ is IND-CPA secure and $\Pi_M$ is EUF-CMA secure (existentially unforgeable under chosen-message attacks), then the EtM composition is IND-CCA secure (proven by Bellare and Namprempre, 2000).

- **MtE** can be insecure if the encryption scheme does not provide integrity and the MAC tag is not authenticated properly after decryption. In practice, MtE requires that the encryption scheme be a secure symmetric cipher and that the tag is embedded in the plaintext before encryption.

- **E&M** may leak information about the plaintext through the MAC tag, and both the encryption and the MAC must be secure individually — but their combination may still fail to achieve AE security because the tag itself could be distinguishable or malleable in ways that break confidentiality.
