# Problem 2, Question A: Security Definitions for Authenticated Encryption

## AE Scheme Syntax

Let $\Pi = (\textsf{KeyGen}, \textsf{Enc}, \textsf{Dec})$ be an **authenticated encryption scheme**, where:

- $\textsf{KeyGen}(1^\lambda) \to K$: outputs a symmetric key $K$ from the security parameter $\lambda$.
- $\textsf{Enc}_K(m; r) \to c$: on input a message $m \in \{0,1\}^*$ and randomness $r$, outputs a ciphertext $c \in \{0,1\}^*$.
- $\textsf{Dec}_K(c)$: on input a ciphertext $c$, outputs either a message $m \in \{0,1\}^*$ or a special rejection symbol $\bot$.

---

## 1. IND-CPA (Indistinguishability under Chosen Plaintext Attack)

### 1.1 Intuition

IND-CPA captures **confidentiality**: an adversary who can obtain encryptions of arbitrarily chosen plaintexts should not be able to distinguish encryptions of two messages of its choice.

### 1.2 The IND-CPA Game

The IND-CPA security game is played between a challenger and a probabilistic polynomial-time (PPT) adversary $\mathcal{A}$:

1. **Setup.** The challenger runs $K \gets \textsf{KeyGen}(1^\lambda)$.

2. **Challenge-bit selection.** The adversary $\mathcal{A}$ outputs two equal-length messages $m_0, m_1 \in \{0,1\}^*$. The challenger chooses a bit $b \xleftarrow{\$} \{0,1\}$ and computes the challenge ciphertext $c^* \gets \textsf{Enc}_K(m_b)$.

3. **Guess.** The adversary $\mathcal{A}$ (who has access to an encryption oracle $\textsf{Enc}_K(\cdot)$) outputs a guess $b' \in \{0,1\}$.

4. **Outcome.** $\mathcal{A}$ wins if $b' = b$.

#### Diagram

```
Challenger                          Adversary $\mathcal{A}$
──────────                          ─────────────────
  K ← KeyGen(1^λ)
                                      ┌──────────────────────┐
  (K kept secret)                     │ Encryption Oracle    │
                                      │ Enc_K(·)             │
   │                                  │ (available anytime)  │
   │         ┌─────────────┐          │                      │
   └────────▶│   Enc_K(·)  │◀─────────┘ (queries m₁, m₂, …) │
             └─────────────┘                                    │
                                                               │
                          (m₀, m₁ chosen by A)                │
                          b ← {0,1}                            │
                          c* = Enc_K(m_b)                      │
                           │                                   │
                           │───────────────────────────────────│
                           │  c* (challenge ciphertext)        │
                           │◀──────────────────────────────────│
                                                               │
                          b' ← A's guess                       │
                           │                                   │
                           │───────────────────────────────────│
                           │  b'                               │
                           │◀──────────────────────────────────│
                                                               │
                  A wins iff b' = b
```

### 1.3 Adversary's Advantage

The advantage of an adversary $\mathcal{A}$ in the IND-CPA game is defined as:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = \Bigl| \Pr[b' = b] - \tfrac{1}{2} \Bigr|
= \tfrac{1}{2} \Bigl| \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \Bigr|.
$$

Equivalently:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = \frac{1}{2} \left| \Pr\left[\text{IND-CPA}^1_\Pi(\mathcal{A}) = 1\right] - \Pr\left[\text{IND-CPA}^0_\Pi(\mathcal{A}) = 1\right] \right|,
$$

where $\text{IND-CPA}^b_\Pi(\mathcal{A})$ denotes the view of $\mathcal{A}$ when the challenge encrypts $m_b$.

### 1.4 Security Statement

The scheme $\Pi$ is **IND-CPA secure** if for every PPT adversary $\mathcal{A}$:

$$
\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) = \text{negl}(\lambda),
$$

where $\text{negl}(\cdot)$ is a negligible function.

The adversary is constrained by its resources:

- **Time / computations:** $\mathcal{A}$ must run in polynomial time in $\lambda$.
- **Number of encryption queries:** $\mathcal{A}$ may make at most $q_e = \text{poly}(\lambda)$ queries to $\textsf{Enc}_K(\cdot)$.
- **Adaptive queries:** the adversary may choose queries adaptively (each query may depend on prior oracle responses).

---

## 2. INT-CTXT (Integrity of Ciphertexts)

### 2.1 Intuition

INT-CTXT captures **authenticity / unforgeability**: an adversary that can observe encryptions of chosen messages should not be able to produce a *new* valid ciphertext — one that decrypts to something other than $\bot$ and was never itself returned by the challenge oracle.

### 2.2 The INT-CTXT Game

The INT-CTXT security game is played between a challenger and a PPT adversary $\mathcal{A}$:

1. **Setup.** The challenger runs $K \gets \textsf{KeyGen}(1^\lambda)$.

2. **Query phase.** The adversary $\mathcal{A}$ may query an encryption oracle $\textsf{Enc}_K(\cdot)$ and receives the corresponding ciphertexts. Let $S$ denote the set of all ciphertexts returned to $\mathcal{A}$ during this phase (initially $S = \emptyset$).

3. **Forgery.** The adversary outputs a ciphertext $c^*$.

4. **Outcome.** The adversary wins (produces a valid forgery) if:

   - $\textsf{Dec}_K(c^*) \neq \bot$ (the ciphertext is valid), **and**
   - $c^* \notin S$ (the ciphertext was not previously returned by the encryption oracle).

#### Diagram

```
Challenger                          Adversary $\mathcal{A}$
──────────                          ─────────────────
  K ← KeyGen(1^λ)
                                      ┌──────────────────────┐
   │                                  │ Encryption Oracle    │
   │          ┌─────────────┐         │ Enc_K(·)             │
   └─────────▶│   Enc_K(·)  │◀───────│ (available anytime)  │
              └─────────────┘         │                      │
                │                      │                      │
                │ c = Enc_K(m)         │ (queries m₁, m₂, …) │
                │◀─────────────────────│                      │
                │                      │                      │
                │  c ∈ S (recorded)    │                      │
                │──────────────────────│                      │
                │                      │                      │
                │                      │                      │
                     ┌────────────────────────────────┐      │
                     │   Forge phase                   │      │
                     │   Output c*                     │      │
                     │────────────────────────────────│      │
                     │                                │      │
                     │  Check:                        │      │
                     │  1. Dec_K(c*) ≠ ⊥              │      │
                     │  2. c* ∉ S                     │      │
                     └────────────────────────────────┘      │
                                                               │
                  A wins if both conditions hold.
```

### 2.3 Adversary's Advantage

The advantage of an adversary $\mathcal{A}$ in the INT-CTXT game is defined as:

$$
\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) = \Pr\left[\text{INT-CTXT}_\Pi(\mathcal{A}) \text{ outputs } 1\right]
= \Pr\bigl[\,\textsf{Dec}_K(c^*) \neq \bot \;\wedge\; c^* \notin S\,\bigr].
$$

### 2.4 Security Statement

The scheme $\Pi$ is **INT-CTXT secure** (also called **UF-CMA** — unforgeable under chosen-message attack) if for every PPT adversary $\mathcal{A}$:

$$
\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) = \text{negl}(\lambda).
$$

The adversary is constrained by its resources:

- **Time / computations:** $\mathcal{A}$ must run in polynomial time in $\lambda$.
- **Number of encryption queries:** $\mathcal{A}$ may make at most $q_e = \text{poly}(\lambda)$ queries to $\textsf{Enc}_K(\cdot)$.

---

## 3. AE Security (Combining IND-CPA and INT-CTXT)

An authenticated encryption scheme $\Pi$ is said to be **secure** (often denoted **IND-CCA2** or **AE-secure**, depending on the exact variant) when it simultaneously satisfies both IND-CPA and INT-CTXT. The seminal result of Bellare and Namprempre (and its extension by Bellare, Kohno, and Rogaway) shows that:

> **Theorem.** If $\Pi$ is IND-CPA secure and INT-CTXT secure, then the generic composition $\textsf{Sym} = (\textsf{KeyGen}, \textsf{Encrypt}, \textsf{Decrypt})$ defined by
> $$
> \textsf{Encrypt}_K(m) = (\textsf{Enc}_K(m), \;\textsf{MAC}_K(m)),
\qquad
\textsf{Decrypt}_K(c, t) =
\begin{cases}
\textsf{Dec}_K(c) & \text{if } \textsf{Verify}_K(c, t) = 1,\\
\bot & \text{otherwise},
\end{cases}
$$
> is secure against chosen-ciphertext attacks (IND-CCA) when the MAC is used in a proper order (Encrypt-then-MAC).

### 3.1 Resource-Bounded Security Summary

An AE scheme $\Pi$ is considered **secure** when the following hold for all PPT adversaries $\mathcal{A}$:

| Notion | Advantage bound | Resource constraints on $\mathcal{A}$ |
|---|---|---|
| **IND-CPA** | $\text{Adv}^{\text{ind-cpa}}_{\Pi}(\mathcal{A}) \leq \text{negl}(\lambda)$ | Time $\leq \text{poly}(\lambda)$; $\leq q_e$ encryption queries |
| **INT-CTXT** | $\text{Adv}^{\text{int-ctxt}}_{\Pi}(\mathcal{A}) \leq \text{negl}(\lambda)$ | Time $\leq \text{poly}(\lambda)$; $\leq q_e$ encryption queries |

Together, these ensure that an adversary with bounded computational resources and a polynomial number of encryption queries cannot:

1. Distinguish encryptions of two messages of its choice (confidentiality via IND-CPA).
2. Forge a valid ciphertext that was not previously observed (integrity via INT-CTXT).

This is the standard security definition for authenticated encryption in the sense of the AE paradigm.
