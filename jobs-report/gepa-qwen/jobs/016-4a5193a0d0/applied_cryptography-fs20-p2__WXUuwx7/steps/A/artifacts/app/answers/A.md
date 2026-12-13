# Problem 2A: Security Notions for Authenticated Encryption

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### Security Game

Let $\Pi = (\mathsf{Gen}, \mathcal{E}, \mathcal{D})$ be an encryption scheme. The IND-CPA security game between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

```
┌──────────────────────────────────────────────────────────────────┐
│                      IND-CPA Security Game                       │
│                                                                  │
│  1. (sk) ← Gen(1^λ)                                              │
│      The challenger generates a key sk.                          │
│                                                                  │
│  2. Adversary Phase 1:                                          │
│      $\mathcal{A}$ is given oracle access to Enc_sk(·).         │
│      $\mathcal{A}$ may issue adaptive queries m₁, …, m_q.       │
│      The challenger returns c_i = Enc_sk(m_i) for each query.   │
│                                                                  │
│  3. Challenge:                                                   │
│      $\mathcal{A}$ outputs two messages m₀, m₁ with |m₀| = |m₁|.│
│      The challenger picks b ← {0, 1} uniformly.                 │
│      The challenger returns c* = Enc_sk(m_b).                    │
│                                                                  │
│  4. Adversary Phase 2:                                          │
│      $\mathcal{A}$ may continue querying Enc_sk(·).              │
│      (Phase 2 is absent in the non-adaptive/standard definition│
│       but included in the fully adaptive definition.)           │
│                                                                  │
│  5. Guess:                                                       │
│      $\mathcal{A}$ outputs a bit b'.                             │
│      $\mathcal{A}$ wins if b' = b.                               │
└──────────────────────────────────────────────────────────────────┘
```

### Adversary's Advantage

The advantage of adversary $\mathcal{A}$ in the IND-CPA game is defined as:

$$\mathbf{Adv}_{\Pi}^{\mathsf{ind-cpa}}(\mathcal{A}) = \left| \Pr\left[b' = b\right] - \frac{1}{2} \right|$$

An equivalent form, using $\Pr[b'=0\mid b]$ (the probability the adversary guesses 0), is:

$$\mathbf{Adv}_{\Pi}^{\mathsf{ind-cpa}}(\mathcal{A}) = \frac{1}{2} \left| \Pr\left[b' = 0 \;\middle|\; b = 0\right] - \Pr\left[b' = 0 \;\middle|\; b = 1\right] \right|$$

Equivalently in terms of the success probabilities under each choice of $b$:

$$\mathbf{Adv}_{\Pi}^{\mathsf{ind-cpa}}(\mathcal{A}) = \frac{1}{2} \left| \Pr\left[b' = 0 \;\middle|\; b = 0\right] - \Pr\left[b' = 1 \;\middle|\; b = 1\right] \right|$$

The advantage measures how much better $\mathcal{A}$ does compared to random guessing (which succeeds with probability $1/2$).

### Definition of IND-CPA Security

An encryption scheme $\Pi$ is **IND-CPA secure** if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the advantage $\mathbf{Adv}_{\Pi}^{\mathsf{ind-cpa}}(\mathcal{A})$ is a **negligible function** in the security parameter $\lambda$. That is, for every PPT $\mathcal{A}$, there exists a negligible function $\mathsf{negl}(\cdot)$ such that:

$$\mathbf{Adv}_{\Pi}^{\mathsf{ind-cpa}}(\mathcal{A}) \leq \mathsf{negl}(\lambda)$$

Intuitively, IND-CPA security guarantees that ciphertexts reveal no information about which of two equally-long plaintexts was encrypted, even when the adversary can observe encryptions of arbitrarily many chosen plaintexts (before and/or after receiving the challenge ciphertext).

---

## 2. INT-CTXT Security (Integrity of Ciphertexts)

### Security Game

Let $\Pi = (\mathsf{Gen}, \mathcal{E}, \mathcal{D})$ be an encryption scheme with ciphertext space $\mathcal{C}$ and decryption function $\mathcal{D}_{sk}(\cdot) : \mathcal{C} \to \mathcal{M} \cup \{\bot\}$. The INT-CTXT security game between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

```
┌──────────────────────────────────────────────────────────────────┐
│                     INT-CTXT Security Game                       │
│                                                                  │
│  1. (sk) ← Gen(1^λ)                                              │
│      The challenger generates a key sk.                          │
│                                                                  │
│  2. Query Phase:                                                │
│      $\mathcal{A}$ is given oracle access to Enc_sk(·).         │
│      $\mathcal{A}$ may issue adaptive queries m₁, …, m_q.       │
│      The challenger returns c_i = Enc_sk(m_i) for each query.   │
│      Let V = {c₁, …, c_q} be the set of ciphertexts returned.  │
│                                                                  │
│  3. Forgery:                                                     │
│      $\mathcal{A}$ outputs a ciphertext c*.                      │
│                                                                  │
│  4. Winning Condition:                                           │
│      $\mathcal{A}$ wins if:                                       │
│        (a) c* ∉ V  (c* was not returned by the encryption        │
│              oracle), AND                                       │
│        (b) $\mathcal{D}_{sk}(c^*) \neq \bot$  (decryption        │
│              of c* does not reject).                             │
│                                                                  │
│      The adversary wins iff both conditions (a) and (b) hold.   │
└──────────────────────────────────────────────────────────────────┘
```

**Key point:** The forgery $c^*$ must be **fresh** (not previously returned by the oracle). A valid ciphertext for a message that the adversary already saw encrypted does not constitute a forgery, even if the adversary can produce it. The adversary must produce a *new* ciphertext that the decryption algorithm accepts.

### Adversary's Advantage

The advantage of adversary $\mathcal{A}$ in the INT-CTXT game is defined as:

$$\mathbf{Adv}_{\Pi}^{\mathsf{int-ctxt}}(\mathcal{A}) = \Pr\left[\mathcal{A} \text{ wins the INT-CTXT game}\right]$$

This is simply the probability that $\mathcal{A}$ successfully produces a valid forgery (a fresh ciphertext that passes decryption).

### Definition of INT-CTXT Security

An encryption scheme $\Pi$ is **INT-CTXT secure** (or **unforgeable under chosen plaintext attacks**) if for every PPT adversary $\mathcal{A}$, the advantage $\mathbf{Adv}_{\Pi}^{\mathsf{int-ctxt}}(\mathcal{A})$ is a negligible function in $\lambda$:

$$\mathbf{Adv}_{\Pi}^{\mathsf{int-ctxt}}(\mathcal{A}) \leq \mathsf{negl}(\lambda)$$

Intuitively, INT-CTXT security guarantees that no efficient adversary can produce a new ciphertext that the decryption algorithm will accept. The adversary can learn encryptions of arbitrary chosen messages but cannot forge a ciphertext for any *new* message.

---

## 3. AE Security in Terms of Adversary Resources

### Combined Definition

An **Authenticated Encryption (AE)** scheme is secure if and only if it is both IND-CPA secure and INT-CTXT secure. That is, for every PPT adversary $\mathcal{A}$:

$$\mathbf{Adv}_{\Pi}^{\mathsf{ind-cpa}}(\mathcal{A}) \leq \mathsf{negl}_1(\lambda) \quad \text{and} \quad \mathbf{Adv}_{\Pi}^{\mathsf{int-ctxt}}(\mathcal{A}) \leq \mathsf{negl}_2(\lambda)$$

### Adversary Resources

The security definition bounds the resources consumed by any adversary $\mathcal{A}$ attempting to break the AE scheme:

| Resource | Notation | Description |
|----------|----------|-------------|
| **Time** | $t$ | The running time of $\mathcal{A}$ (including all oracle queries and computation) |
| **Query count** | $q_e$ | The number of encryption oracle queries made by $\mathcal{A}$ |
| **Query length** | $\sigma$ | The total number of bits across all encryption queries |

An AE scheme $\Pi$ with key generation $\mathsf{Gen}(1^\lambda)$ is secure if for every adversary $\mathcal{A}$ running in time at most $t$, making at most $q_e$ encryption queries totalling at most $\sigma$ bits, we have:

$$\mathbf{Adv}_{\Pi}^{\mathsf{ind-cpa}}(\mathcal{A}) \leq \mathsf{negl}(t, q_e, \sigma, \lambda)$$

$$\mathbf{Adv}_{\Pi}^{\mathsf{int-ctxt}}(\mathcal{A}) \leq \mathsf{negl}(t, q_e, \sigma, \lambda)$$

where $\mathsf{negl}(\cdot)$ is a negligible function in the security parameter $\lambda$. The advantage must be simultaneously negligible in all parameters $(t, q_e, \sigma, \lambda)$, meaning that no efficient adversary (bounded in time, queries, and data) can achieve non-negligible advantage in breaking either property.

### Intuition

These resource bounds formalize the computational security model: security holds against any adversary whose computational power, query budget, and data exposure are all polynomially bounded in the security parameter. The "negligible" threshold means the probability of breaking the scheme becomes vanishingly small as $\lambda$ increases, faster than the inverse of any polynomial in $\lambda$.

---

## 4. Summary of Notions

| Notion | Property | Advantage Definition | Security Requirement |
|--------|----------|---------------------|---------------------|
| **IND-CPA** | Confidentiality | $\displaystyle \left|\Pr[b' = b] - \frac{1}{2}\right|$ | Advantage $\leq \mathsf{negl}(\lambda)$ |
| **INT-CTXT** | Integrity / Auth. | $\Pr[\mathcal{A} \text{ forges a valid ciphertext}]$ | Advantage $\leq \mathsf{negl}(\lambda)$ |
| **AE (combined)** | Both above | Both advantages | Both $\leq \mathsf{negl}(\lambda)$ |

An AE scheme that achieves both IND-CPA and INT-CTXT security provides **confidentiality** (no plaintext information leaks) and **authenticity/integrity** (any tampering is detected). Generic composition of a CPA-secure symmetric cipher with a secure MAC (Encrypt-then-MAC) is the canonical way to achieve AE security.
