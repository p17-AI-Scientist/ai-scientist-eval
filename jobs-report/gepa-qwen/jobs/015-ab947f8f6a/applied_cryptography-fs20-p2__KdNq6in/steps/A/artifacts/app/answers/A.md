# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question A: Definitions of IND-CPA and INT-CTXT Security

An **authenticated encryption (AE) scheme** is a tuple of algorithms $\Pi = (\text{KeyGen}, \text{Enc}, \text{Dec})$ operating over message space $\mathcal{M}$, ciphertext space $\mathcal{C}$, key space $\mathcal{K}$, and nonce space $\mathcal{N}$ (if nonce-based; we treat the nonce-based setting here, which is the standard modern model).

---

### 1. IND-CPA Security

#### 1.1 Game Definition

The IND-CPA game models indistinguishability under chosen-plaintext attacks. The adversary $\mathcal{A}$ interacts with two oracles, $\text{LeftOrRight}(\cdot, \cdot)$ and $\text{Verify}(\cdot)$, though only $\text{LeftOrRight}$ is relevant for IND-CPA.

**Setup:** The challenger computes $k \xleftarrow{\$} \mathcal{K}$ and gives $\mathcal{A}$ access to the following oracles.

**Left-or-right oracle $\text{LoR}(m_0, m_1)$:**

| Input | | | Output |
|-------|---|---|--------|
| $(m_0, m_1)$ with $|m_0| = |m_1|$ | $\xrightarrow{\mathcal{A}}$ | | $c \xleftarrow{\$} \text{Enc}_k(m_b)$ |

Here $b \in \{0, 1\}$ is a **secret bit** chosen uniformly at the start of the game and fixed throughout.

The adversary may query $\text{LoR}$ adaptively, receiving $c = \text{Enc}_k(m_0)$ when $b = 0$ or $c = \text{Enc}_k(m_1)$ when $b = 1$.

**Diagram:**

```
         Challenger (secret bit b ∈ {0,1})
        ┌──────────────────────────────┐
        │  b ← $ {0,1}                 │
        │  k ← $ K                     │
        │                              │
        │     ┌──────────────────────┐ │
b=0  ────► │  Enc_k(m_0)           │ │
        │     └──────────────────────┘ │
        │                              │
b=1  ────► │  Enc_k(m_1)           │ │
        │     └──────────────────────┘ │
        │                              │
        └──────────────────────────────┘
                ▲       │
                │       ▼
                │   c (ciphertext)
                │
      ┌─────────┘
      │
      ▼  Adversary A
  (LoR oracle access)
```

**Finish:** After any number of queries, $\mathcal{A}$ outputs a bit $b' \in \{0, 1\}$.

#### 1.2 Advantage

The advantage of an IND-CPA adversary $\mathcal{A}$ against $\Pi$ is defined as:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) \;=\; \Big|\, \Pr\big[b' = b\big] \;-\; \tfrac{1}{2} \,\Big| \;=\; \frac{1}{2}\,\Big|\, \Pr[b'=1\mid b=1] \;-\; \Pr[b'=1\mid b=0] \,\Big|
$$

Equivalently, letting $\text{Real}_b$ denote the view of $\mathcal{A}$ when the secret bit is $b$:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) \;=\; \frac{1}{2}\,\big|\, \Pr[\text{Real}_0 \Rightarrow 1] \;-\; \Pr[\text{Real}_1 \Rightarrow 1] \,\big|
$$

#### 1.3 Resource Constraints

An AE scheme $\Pi$ is said to be **IND-CPA secure** if for every efficient adversary $\mathcal{A}$, $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A})$ is negligible. Specifically, the adversary is bounded by:

- $q$ — the total number of $\text{LoR}$ oracle queries,
- $\ell$ — the total number of bits queried across all messages,
- $t$ — the running time of $\mathcal{A}$ (including oracle simulation).

Formally: $\Pi$ is IND-CPA secure if for all PPT adversaries $\mathcal{A}$, there exists a negligible function $\text{negl}(\cdot)$ such that for all sufficiently large security parameters:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) \;\leq\; \text{negl}(\lambda).
$$

---

### 2. INT-CTXT Security

#### 2.1 Game Definition

The INT-CTXT game models integrity of ciphertexts. The adversary $\mathcal{A}$ has access to an encryption oracle and then must produce a **valid, fresh** ciphertext.

**Setup:** The challenger computes $k \xleftarrow{\$} \mathcal{K}$ and gives $\mathcal{A}$ access to $\text{Encrypt}(\cdot)$.

**Encryption oracle $\text{Enc}(\cdot)$:**

| Input | | Output |
|-------|---|--------|
| $m$ | $\xrightarrow{\mathcal{A}}$ | $c \leftarrow \text{Enc}_k(m)$ |

The adversary may query $\text{Enc}$ adaptively and collects a set of ciphertexts $\{(m_i, c_i)\}_{i=1}^q$.

**Diagram:**

```
         Challenger (key k unknown to A)
        ┌──────────────────────────────┐
        │  k ← $ K                     │
        │                              │
        │     ┌──────────────────────┐ │
m_i  ──► │  Enc_k(m_i)           │ │
        │     └──────────────────────┘ │
        │         ↕ (c_i returned)     │
        └──────────────────────────────┘
                ▲       │
                │       ▼
                │   c_i (ciphertexts)
                │
      ┌─────────┘
      │
      ▼  Adversary A
  (Enc oracle access)
```

**Output phase:** The adversary $\mathcal{A}$ outputs a pair $(m^*, c^*)$.

**Winning condition:** $\mathcal{A}$ wins (the experiment outputs 1) if and only if **both** of the following hold:

1. **Valid:** $\text{Dec}_k(c^*) \neq \bot$ (the decryption of $c^*$ is not the failure symbol).
2. **Fresh:** $(m^*, c^*)$ was **not** output by the $\text{Encrypt}$ oracle as an $(m, c)$ pair on any prior query. That is, $(m^*, c^*) \notin \{(m_i, c_i) : 1 \leq i \leq q\}$.

Formally, the advantage is:

$$
\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) \;=\; \Pr\Big[\,\text{IntCtxt}^{\Pi}(\mathcal{A}) = 1\,\Big].
$$

#### 2.2 Advantage

$$
\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) \;=\; \Pr\Big[\,\text{Dec}_k(c^*) \neq \bot \;\wedge\; (m^*, c^*) \notin \{(m_i, c_i)\}_{i=1}^q\,\Big].
$$

An AE scheme $\Pi$ is said to be **INT-CTXT secure** if for every efficient adversary $\mathcal{A}$, $\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A})$ is negligible.

#### 2.3 Resource Constraints

The adversary is bounded by:

- $q$ — the total number of $\text{Encrypt}$ oracle queries,
- $\ell$ — the total number of bits queried,
- $t$ — the running time of $\mathcal{A}$.

Formally: $\Pi$ is INT-CTXT secure if for all PPT adversaries $\mathcal{A}$, there exists a negligible function $\text{negl}(\cdot)$ such that:

$$
\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) \;\leq\; \text{negl}(\lambda).
$$

---

### 3. AE Security (Combined Notion)

#### 3.1 Definition

An AE scheme $\Pi$ is **secure** (or simply **AE-secure**) if it is both IND-CPA secure and INT-CTXT secure.

Equivalently, we define the combined advantage:

$$
\text{Adv}^{\text{ae}}_{\Pi}(\mathcal{A}) \;=\; \max\Big\{\, \text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}'),\; \text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}'') \,\Big\},
$$

where $\mathcal{A}'$ ranges over IND-CPA adversaries and $\mathcal{A}''$ ranges over INT-CTXT adversaries.

#### 3.2 Resource Accounting

If an adversary $\mathcal{A}$ against the combined notion makes $q_e$ encryption queries and $q_d$ decryption queries (in the combined AE game with both $\text{LoR}$ and a verification/oracle), then the security bound typically takes the form:

$$
\text{Adv}^{\text{ae}}_{\Pi}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}') \;+\; \text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}'')
$$

where:
- $\mathcal{A}'$ makes at most $q_e$ queries, runs in time $t' \leq t + O(q_e \cdot \text{enc\_cost})$,
- $\mathcal{A}''$ makes at most $q_e + q_d$ encryption-equivalent queries, runs in time $t'' \leq t + O((q_e + q_d) \cdot \text{enc\_cost})$.

An AE scheme is considered **secure** if for all adversaries $\mathcal{A}$ running in time at most $t$ and making at most $q$ queries totalling at most $\ell$ bits, we have $\text{Adv}^{\text{ae}}_{\Pi}(\mathcal{A})$ is negligible in the security parameter.

#### 3.3 General Security Theorem (Generic Composition)

A fundamental result in authenticated encryption (Bellare and Namprempre, 2000; Boneh and Shoup, 2023) states:

> **Theorem.** Let $\Pi = (\text{Enc}, \text{Dec})$ be an AE scheme. For any adversary $\mathcal{A}$ against the AE security of $\Pi$, there exist adversaries $\mathcal{A}_{\text{ind-cpa}}$ and $\mathcal{A}_{\text{int-ctxt}}$ such that:
>
> $$
> \text{Adv}^{\text{ae}}_{\Pi}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}_{\text{ind-cpa}}) \;+\; \text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}_{\text{int-ctxt}}),
> $$
>
> where the resources of $\mathcal{A}_{\text{ind-cpa}}$ and $\mathcal{A}_{\text{int-ctxt}}$ are closely bounded by those of $\mathcal{A}$ (same running time order, at most the same number of queries).

This theorem justifies the **generic composition** approach: to build an AE scheme, one can separately construct a ciphertext-indistinguishable symmetric encryption scheme (IND-CPA) and an integrity-protecting mechanism (e.g., a MAC), then combine them (encrypt-then-MAC being the canonical correct composition). The security of the composite scheme reduces to the security of each component.

---

## Summary Table

| Notion | Oracle(s) Adversary Access | Goal | Advantage Definition |
|--------|---------------------------|------|---------------------|
| **IND-CPA** | $\text{LoR}(m_0, m_1)$ | Distinguish $b=0$ from $b=1$ | $\frac{1}{2}\big|\Pr[b'=1\mid b=1] - \Pr[b'=1\mid b=0]\big|$ |
| **INT-CTXT** | $\text{Enc}(\cdot)$ | Forge a fresh valid ciphertext | $\Pr[\text{Dec}(c^*) \neq \bot \,\wedge\, (m^*,c^*) \text{ fresh}]$ |
| **AE (combined)** | Both (in the combined game) | Both indistinguishability AND integrity | $\max(\text{Adv}^{\text{ind-cpa}}, \text{Adv}^{\text{int-ctxt}})$ |

An AE scheme is **secure** when both components are secure — i.e., every efficient adversary has only negligible advantage in each game, bounded in terms of its running time, number of queries, and total query length.
