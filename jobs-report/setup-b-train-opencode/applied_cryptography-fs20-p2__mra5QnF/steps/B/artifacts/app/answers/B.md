# Problem 2, Question B — Generic Composition of Encryption and MAC Schemes

Let the symmetric encryption scheme be $\mathcal{SE} = (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})$ with message space $\mathcal{M}$ and ciphertext space $\mathcal{C}$, and let the MAC scheme be $\mathcal{M}\mathcal{A}\mathcal{C} = (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})$ with message space $\mathcal{M}$ and tag space $\mathcal{T}$.

The composed AE scheme $\mathcal{AE}$ takes **two keys**: an encryption key $k_E$ and a MAC key $k_M$. We write $(k_E, k_M) \leftarrow \mathsf{KeyGen}(1^\lambda)$ as

$$
(k_E, k_M) \leftarrow \mathsf{KGen}_E(1^\lambda);\quad k_M \leftarrow \mathsf{KGen}_M(1^\lambda).
$$

For brevity we often denote the combined key as $K = (k_E, k_M)$.

---

## 1. Encrypt-then-MAC (EtM)

**Idea:** Encrypt the message first, then authenticate the resulting ciphertext. This is the **recommended** composition by Bellare and Namprempre (2000) and is provably secure (IND-CCA2 + EUF-CMA $\Rightarrow$ AE-CCA) in the generic model.

### Algorithms

**Key generation:**
$$
(k_E, k_M) \leftarrow \mathsf{KGen}_E(1^\lambda) \times \mathsf{KGen}_M(1^\lambda).
$$

**Encryption** $\mathsf{Enc}_K(M)$:
$$
C \leftarrow \mathsf{Enc}_{k_E}(M);\qquad \tau \leftarrow \mathsf{Tag}_{k_M}(C);\qquad \text{output } (C, \tau).
$$

**Decryption** $\mathsf{Dec}_K(C, \tau)$:
1. Verify the tag: if $\mathsf{Vfy}_{k_M}(C, \tau) \neq 1$, output $\bot$.
2. Otherwise, decrypt: $M \leftarrow \mathsf{Dec}_{k_E}(C)$.
3. Output $M$.

### Diagram

```
        M ──► [ Enc_kE ] ──► C ──► [ Tag_kM ] ──► (C, τ)

        (C, τ) ──► [ Vfy_kM ] ──if valid──► [ Dec_kE ] ──► M
                              │
                              └─if invalid──► ⊥
```

### Security notes

EtM is the **only** composition that is secure against chosen-ciphertext attacks (IND-CCA2) without imposing additional requirements on the underlying encryption scheme. The MAC protects the ciphertext, so any tampering is detected before decryption. The proof in Bellare–Namprempre shows:

$$
\mathsf{Adv}^{\mathsf{ae\text{-}cca}}_{\mathcal{AE}_{\text{EtM}}}(\mathcal{A}) \leq \mathsf{Adv}^{\mathsf{ind\text{-}cca}}_{\mathcal{SE}}(\mathcal{A}_1) + \mathsf{Adv}^{\mathsf{euf\text{-}cma}}_{\mathcal{MAC}}(\mathcal{A}_2),
$$

where $\mathcal{A}_1, \mathcal{A}_2$ are simulators constructed from $\mathcal{A}$. No assumptions beyond IND-CCA2 of $\mathcal{SE}$ and EUF-CMA of $\mathcal{MAC}$ are needed.

---

## 2. MAC-then-Encrypt (MtE)

**Idea:** Authenticate the message first, then encrypt the concatenation of the message and the tag.

### Algorithms

**Key generation:**
$$
(k_E, k_M) \leftarrow \mathsf{KGen}_E(1^\lambda) \times \mathsf{KGen}_M(1^\lambda).
$$

**Encryption** $\mathsf{Enc}_K(M)$:
$$
\tau \leftarrow \mathsf{Tag}_{k_M}(M);\qquad C \leftarrow \mathsf{Enc}_{k_E}(M \mathbin\Vert \tau);\qquad \text{output } C.
$$

**Decryption** $\mathsf{Dec}_K(C)$:
1. Decrypt: $(M, \tau) \leftarrow \mathsf{Dec}_{k_E}(C)$. If decryption fails, output $\bot$.
2. Verify the tag: if $\mathsf{Vfy}_{k_M}(M, \tau) \neq 1$, output $\bot$.
3. Otherwise, output $M$.

### Diagram

```
        M ──► [ Tag_kM ] ──► τ
        M,τ ──► [ Enc_kE ] ──► C

        C ──► [ Dec_kE ] ──► (M, τ) ──► [ Vfy_kM ] ──► M or ⊥
```

### Security notes

MtE can be secure but **requires care**:

- The encryption scheme must hide the tag (i.e., it must be IND-CPA or stronger) to prevent the adversary from distinguishing a valid tag from random bits after decryption.
- MtE is not automatically IND-CCA2 secure. A decryption oracle that does not check the tag before returning a plaintext could leak information (e.g., padding oracle attacks on CBC mode).
- In practice, if the encryption scheme provides only IND-CPA confidentiality and the MAC provides only EUF-CMA authenticity, MtE yields IND-CPA + INT-CTXT security for the composed AE scheme. However, MtE **does not** in general yield IND-CCA2 security without additional assumptions.
- Famous counterexample: AES-CBC with HMAC in MtE mode is **not** secure against chosen-ciphertext attacks due to padding oracle vulnerabilities (Vaudenay 2002), even though the underlying primitives are individually secure.

Bellare–Namprempre show that MtE is AE-secure when the encryption scheme is IND-CCA2, but the security reduction is looser than EtM.

---

## 3. Encrypt-and-MAC (E&M)

**Idea:** Encrypt the message **and** compute a MAC on the message independently; the ciphertext is the pair $(C, \tau)$.

### Algorithms

**Key generation:**
$$
(k_E, k_M) \leftarrow \mathsf{KGen}_E(1^\lambda) \times \mathsf{KGen}_M(1^\lambda).
$$

**Encryption** $\mathsf{Enc}_K(M)$:
$$
C \leftarrow \mathsf{Enc}_{k_E}(M);\qquad \tau \leftarrow \mathsf{Tag}_{k_M}(M);\qquad \text{output } (C, \tau).
$$

**Decryption** $\mathsf{Dec}_K(C, \tau)$:
1. Decrypt: $M \leftarrow \mathsf{Dec}_{k_E}(C)$. If decryption fails, output $\bot$.
2. Verify the tag: if $\mathsf{Vfy}_{k_M}(M, \tau) \neq 1$, output $\bot$.
3. Otherwise, output $M$.

### Diagram

```
        M ──► [ Enc_kE ] ──► C
        M ──► [ Tag_kM ] ──► τ
        C,τ ─────────────────► (C, τ)

        (C, τ) ──► [ Dec_kE ] ──► M ──► [ Vfy_kM ] ──► M or ⊥
```

### Security notes

E&M has several important issues:

- **No IND-CCA2 security:** Because the MAC is computed on the plaintext, an adversary who wins the integrity game (INT-CTXT) can potentially win the IND-CPA game. In particular, if the MAC tag leaks information about the plaintext (even a single bit), the IND-CPA advantage can be non-negligible.
- **No INT-CTXT security in general:** E&M is generally **not** INT-CTXT secure. An adversary can submit a valid ciphertext–tag pair $(C, \tau)$ as a "forge" on a different but equal-length message, since the tag binds to the message, not the ciphertext. More precisely, if the adversary queries $M$ and obtains $(C, \tau)$, they can present $(C, \tau)$ as a forgery for a related message if the encryption scheme is malleable. The tag does not protect the ciphertext itself.
- The best E&M can achieve is IND-CPA security **assuming** the MAC output is indistinguishable from random (i.e., the MAC acts as a PRF on the message). This holds for some MACs (e.g., HMAC with a secure hash) but not all.
- E&M may reveal partial plaintext information in the tag even before decryption, violating semantic security in many settings.

Bellare–Namprempre show that E&M is **not** generally AE-secure and is the weakest of the three compositions. It should be used with caution and only when both the encryption and the MAC are suitably strong (e.g., the MAC output is pseudorandom).

---

## Summary Comparison Table

| Composition | Encryption input | MAC input | Output | Security |
|---|---|---|---|---|
| **EtM** | $M$ | $C$ (ciphertext) | $(C, \tau)$ | ✅ IND-CCA2 + EUF-CMA ⇒ AE-CCA (proven secure) |
| **MtE** | $(M, \tau)$ | $M$ | $C$ | ⚠️ Requires IND-CCA2 encryption for AE-CCA; padding oracle risk |
| **E&M** | $M$ | $M$ | $(C, \tau)$ | ❌ Not generally AE-secure; no INT-CTXT guarantee |

**Key takeaway:** EtM is the only composition that is provably and generally secure as an authenticated encryption scheme without additional assumptions. This is why modern authenticated encryption standards (e.g., AES-GCM, ChaCha20-Poly1305) follow the EtM paradigm (encrypt, then authenticate, where authentication is built in).
