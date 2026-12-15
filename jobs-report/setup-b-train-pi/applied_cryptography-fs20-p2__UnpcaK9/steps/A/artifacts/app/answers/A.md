# Problem 2, Question A — Authenticated Encryption Security Notions

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### 1.1 Game Definition

Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be a symmetric-key encryption scheme over key space $\mathcal{K}$, message space $\mathcal{M}$, and ciphertext space $\mathcal{C}$.

The **IND-CPA game** between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

```
Step 1 (Key generation):
  k ← 𝒦   (uniform random)

Step 2 (Challenge):
  𝒜 is given oracle access to Enc_k(·) — it may query this oracle on
  arbitrary messages m₁, m₂, … ∈ ℳ and receive ciphertexts
  c₁ = Enc_k(m₁), c₂ = Enc_k(m₂), …

Step 3 (Challenge encryption):
  𝒜 outputs two equal-length messages m₀, m₁ ∈ ℳ with |m₀| = |m₁|.
  A bit b ← {0, 1} is chosen uniformly at random.
  The challenger computes c* = Enc_k(m_b) and sends c* to 𝒜.

Step 4 (Guess):
  𝒜 may continue to query the Enc_k(·) oracle on additional messages.
  Finally, 𝒜 outputs a bit b'.

The game outputs 1 (success) if b' = b, and 0 otherwise.
```

> **Note:** In the standard IND-CPA definition for AE, the decryption oracle is **not** available to the adversary in Phase 3 (after the challenge), because AE is typically contrasted with IND-CCA2. In the simpler IND-CPA game, the adversary has **no oracle access to decryption** at all — only to encryption, which is already available before the challenge.

### 1.2 Adversary's Advantage

The advantage of an adversary $\mathcal{A}$ in the IND-CPA game is defined as:

$$\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) \;=\; \left| \Pr[b' = b] \;-\; \tfrac{1}{2} \right| \;=\; \tfrac{1}{2}\,\bigl| \Pr[b' = 1 \mid b = 1] \;-\; \Pr[b' = 1 \mid b = 0] \bigr|.$$

Equivalently, using the standard notation $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = \left| \Pr[\text{Game outputs } 1] - \tfrac{1}{2} \right|$.

### 1.3 Security Definition

The scheme $\Pi$ is said to be **IND-CPA secure** if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the advantage $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A})$ is **negligible** in the security parameter $\lambda$. That is, for every PPT $\mathcal{A}$ there exists a negligible function $\text{negl}(\cdot)$ such that:

$$\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) \leq \text{negl}(\lambda).$$

### 1.4 Resources Consumed by the Adversary

The resources of $\mathcal{A}$ are measured by:
- **Running time** $t$ (wall-clock or CPU time),
- **Number of encryption queries** $q_e$ (i.e., the number of calls to $\text{Enc}_k(\cdot)$),
- **Total length** of queried messages $\sigma = \sum_i |m_i|$.

An AE scheme is IND-CPA secure if for all adversaries $\mathcal{A}$ running in time $t$ and making at most $q_e$ queries totalling $\sigma$ bits, their advantage is negligible.

---

## 2. INT-CTXT Security (Integrity of Ciphertexts)

### 2.1 Game Definition

Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be a symmetric-key encryption scheme.

The **INT-CTXT game** between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

```
Step 1 (Key generation):
  k ← 𝒦   (uniform random)

Step 2 (Encryption oracle):
  𝒜 is given oracle access to Enc_k(·).
  𝒜 may query this oracle on arbitrary messages m₁, m₂, … ∈ ℳ
  and receive ciphertexts c₁ = Enc_k(m₁), c₂ = Enc_k(m₂), …
  Let S denote the set of all ciphertexts returned by the oracle:
    S = {c₁, c₂, …}.

Step 3 (Forgery attempt):
  𝒜 outputs a ciphertext c* ∈ 𝒞.

The game checks two conditions:
  (a) VALID(c*, k) = True   — i.e., Dec_k(c*) ≠ ⊥ (the ciphertext is "valid");
  (b) c* ∉ S              — i.e., c* was not previously returned by the oracle.

If both conditions hold, the game outputs 1 (forge succeeded).
Otherwise, the game outputs 0 (forge failed).
```

> **Note:** The validity check is formally $\text{Dec}_k(c^*) \neq \bot$. In some formulations, the decryption oracle $\text{Dec}_k(\cdot)$ is also given to the adversary in Phase 2; this stronger notion is called INT-PXT (integrity of plaintexts). INT-CTXT only requires that the adversary cannot produce a ciphertext that decrypts to *anything* other than $\bot$ and that is new.

### 2.2 Adversary's Advantage

The advantage of an adversary $\mathcal{A}$ in the INT-CTXT game is defined as the probability that the game outputs 1:

$$\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) \;=\; \Pr[\text{Game outputs } 1] \;=\; \Pr\bigl[\,\text{Dec}_k(c^*) \neq \bot \;\wedge\; c^* \notin S\,\bigr].$$

### 2.3 Security Definition

The scheme $\Pi$ is said to be **INT-CTXT secure** if for every PPT adversary $\mathcal{A}$, the advantage $\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A})$ is **negligible** in the security parameter $\lambda$. That is, for every PPT $\mathcal{A}$ there exists a negligible function $\text{negl}(\cdot)$ such that:

$$\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) \leq \text{negl}(\lambda).$$

### 2.4 Resources Consumed by the Adversary

The resources of $\mathcal{A}$ are measured by:
- **Running time** $t$,
- **Number of encryption queries** $q_e$,
- **Total length** of queried messages $\sigma$.

An AE scheme is INT-CTXT secure if for all adversaries $\mathcal{A}$ running in time $t$ and making at most $q_e$ queries totalling $\sigma$ bits, their advantage is negligible.

---

## 3. Combined Security of an AE Scheme

### 3.1 Formal Statement

An **Authenticated Encryption (AE) scheme** $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ is secure if and only if it is both IND-CPA secure **and** INT-CTXT secure. Formally, for every PPT adversary $\mathcal{A}$:

$$\text{Adv}^{\text{ae}}_{\Pi}(\mathcal{A}) \;\leq\; \text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}_1) \;+\; \text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}_2)$$

where $\mathcal{A}_1$ and $\mathcal{A}_2$ are adversaries constructed from $\mathcal{A}$ with comparable resources (time, query count, message length). Thus, $\Pi$ is AE-secure if both terms on the right-hand side are negligible.

### 3.2 Resource Bounds

If an adversary $\mathcal{A}$ attacks the combined AE security in time $t$ and makes $q_e$ encryption queries (and possibly $q_d$ decryption queries, depending on the exact AE game formulation) totalling $\sigma$ bits, then:
- The IND-CPA reduction produces an adversary $\mathcal{A}_1$ running in approximately the same time $t$ and making the same number of queries, with advantage $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}_1)$.
- The INT-CTXT reduction produces an adversary $\mathcal{A}_2$ running in approximately the same time $t$ and making the same number of queries, with advantage $\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}_2)$.

Consequently, $\Pi$ is AE-secure if for all PPT $\mathcal{A}$ with the above resources, the combined advantage is negligible.

---

## Summary Table

| Notion | Full Name | What the Adversary Does | Advantage | Goal of Security |
|---|---|---|---|---|
| IND-CPA | Indistinguishability under Chosen Plaintext Attacks | Distinguish $\text{Enc}_k(m_0)$ from $\text{Enc}_k(m_1)$ | $\left|\Pr[b'=b] - \frac{1}{2}\right|$ | Ciphertexts reveal no information about plaintexts |
| INT-CTXT | Integrity of Ciphertexts | Forge a new valid ciphertext | $\Pr[\text{valid} \wedge \text{new}]$ | Adversary cannot create a ciphertext that passes decryption |
