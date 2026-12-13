# Problem 2 — Authenticated Encryption (AE)

## Question A

---

### 1. Preliminaries: Syntax of an AE Scheme

An **authenticated encryption (AE) scheme** is a tuple of deterministic algorithms
$\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ defined over message space $\mathcal{M}$,
ciphertext space $\mathcal{C}$, and key space $\mathcal{K}$:

- $\mathsf{Gen}(1^\lambda) \to k$: Outputs a secret key $k \in \mathcal{K}$.
- $\mathsf{Enc}_k(m) \to c$: On input a message $m \in \mathcal{M}$, outputs a ciphertext $c \in \mathcal{C}$.
- $\mathsf{Dec}_k(c) \to m$ or $\bot$: On input a ciphertext $c \in \mathcal{C}$, outputs a message or the special symbol $\bot$ indicating rejection.

Correctness requires that for every $k \leftarrow \mathsf{Gen}$ and every $m \in \mathcal{M}$,
$\mathsf{Dec}_k(\mathsf{Enc}_k(m)) = m$.

In the standard generic-composition picture, we may think of $\mathsf{Enc}$ and $\mathsf{Dec}$
as being built from a symmetric encryption scheme $\mathsf{SE} = (\mathsf{Enc}_{\mathsf{enc}}, \mathsf{Dec}_{\mathsf{enc}})$
and a MAC scheme $\mathsf{MAC} = (\mathsf{Mac}, \mathsf{Vrfy})$ via **Encrypt-then-MAC** (or MAC-then-Encrypt,
etc.).  The security definitions below are **scheme-independent**: they apply to any AE
primitive regardless of its internal composition.

---

### 2. IND-CPA Security (Indistinguishability under Chosen-Plaintext Attack)

#### 2.1 Security Game

Let $\Pi = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ be an AE scheme.
The IND-CPA game between a challenger $\mathcal{C}$ and an adversary $\mathcal{A}$ proceeds as follows:

1. **Key generation.** $\mathcal{C}$ chooses $k \leftarrow \mathsf{Gen}(1^\lambda)$ and gives $k$ to $\mathcal{A}$.

2. **Left-or-right encryption oracle.** $\mathcal{A}$ is given oracle access to a
   $\mathsf{LR}(m_0, m_1)$ subroutine satisfying:
   - On input $(m_0, m_1)$ with $|m_0| = |m_1|$, $\mathcal{C}$ picks a challenge bit
     $b \xleftarrow{\$} \{0,1\}$ (fixed for the entire game) and returns
     $c \leftarrow \mathsf{Enc}_k(m_b)$.

3. **Output.** $\mathcal{A}$ outputs a bit $b' \in \{0,1\}$.

The **view** of $\mathcal{A}$ consists of its internal randomness and the sequence of
ciphertexts returned by the $\mathsf{LR}$ oracle.

```
                    ┌──────────────────────────────────────────┐
                    │          Challenger (holds k)             │
                    │                                           │
                    │   ┌─────────────────────────────────┐    │
                    │   │  LR(m0, m1):                     │    │
                    │   │    b ← $ {0,1}                  │    │
                    │   │    return Enc_k(m_b)             │    │
                    │   └─────────────────────────────────┘    │
                    │           ▲  │                            │
                    │           │  ▼                            │
   ─────────────────┼───────────┼──┼────────────────────────────┼────────────────
                    │           │  │                            │
                    │   ┌───────┴──┴───────────────────────┐   │
                    │   │           Adversary A             │   │
                    │   │                                    │   │
                    │   │   1. Receives k                    │   │
                    │   │   2. Queries LR(·,·) many times    │   │
                    │   │   3. Outputs b'                    │   │
                    │   └────────────────────────────────────┘   │
                    └───────────────────────────────────────────┘
```

#### 2.2 Advantage

The **advantage** of $\mathcal{A}$ in the IND-CPA game is defined as:

$$
\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{A}) \;=\;
\Bigl| \, \Pr[\,b' = b\,] \;-\; \tfrac{1}{2} \Bigr| \;\cdot\; 2
\;=\; \bigl| \; 2 \cdot \Pr[\,b' = b\,] \;-\; 1 \; \bigr|.
$$

Equivalently, writing $\mathsf{Priv}_{\mathcal{A},\Pi}^{\mathsf{ind\text{-}cpa}} = \Pr[\,b' = b\,]$:

$$
\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{A}) \;=\; \Bigl| \Pr[\,b'=1 \mid b=1\,]
\;-\; \Pr[\,b'=1 \mid b=0\,] \Bigr|.
$$

The second formulation follows from the law of total probability.  A perfectly
indistinguishable scheme would yield advantage $0$; a scheme for which $\mathcal{A}$
always wins would yield advantage $1$.

#### 2.3 Security Definition

The scheme $\Pi$ is **IND-CPA secure** if for every PPT adversary $\mathcal{A}$,

$$
\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{A}) \;\le\; \mathsf{negl}(\lambda),
$$

where $\mathsf{negl}(\cdot)$ is a negligible function.

#### 2.4 Resources Consumed by the Adversary

An adversary $\mathcal{A}$ is characterized by:
- $\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{A})$: the distinguishing advantage (above).
- $q_E$: the number of queries to the $\mathsf{LR}$ oracle.
- $\sigma$: the total number of message bits queried (sum of lengths of all
  $(m_0, m_1)$ pairs).
- $t$: the running time of $\mathcal{A}$.

IND-CPA security requires that for **all** PPT $\mathcal{A}$ with any polynomial
number of queries and polynomial total message length, the advantage is negligible.

---

### 3. INT-CTXT Security (Integrity of Ciphertexts)

#### 3.1 Security Game

The INT-CTXT game (also called **ciphertext-integrity**, denoted $\mathsf{CUA}$ or
$\mathsf{INT\text{-}CTXT}$) between a challenger $\mathcal{C}$ and an adversary $\mathcal{A}$ proceeds as follows:

1. **Key generation.** $\mathcal{C}$ chooses $k \leftarrow \mathsf{Gen}(1^\lambda)$ and gives $k$ to $\mathcal{A}$.

2. **Encryption oracle.** $\mathcal{A}$ is given oracle access to
   $\mathsf{Enc}_k(\cdot)$, which on input $m \in \mathcal{M}$ returns
   $c \leftarrow \mathsf{Enc}_k(m)$.

3. **Forgery.** $\mathcal{A}$ outputs a ciphertext $c^\star \in \mathcal{C}$.

4. **Winning condition.** $\mathcal{A}$ wins if
   - $\mathsf{Dec}_k(c^\star) \neq \bot$ (the ciphertext is accepted), **and**
   - $c^\star$ was **not** output by the encryption oracle in step 2.
     (This is the **freshness** condition: $c^\star$ must be a *new* ciphertext.)

The event that $\mathcal{A}$ wins is denoted $\mathsf{Forge}_{\mathcal{A},\Pi}^{\mathsf{ctxt}}$.

```
                    ┌──────────────────────────────────────────┐
                    │          Challenger (holds k)             │
                    │                                           │
                    │   ┌─────────────────────────────────┐    │
                    │   │  Enc(m):                         │    │
                    │   │    return Enc_k(m)               │    │
                    │   └─────────────────────────────────┘    │
                    │           ▲  │                            │
                    │           │  ▼                            │
   ─────────────────┼───────────┼──┼────────────────────────────┼────────────────
                    │           │  │                            │
                    │   ┌───────┴──┴───────────────────────┐   │
                    │   │           Adversary A             │   │
                    │   │                                    │   │
                    │   │   1. Receives k                    │   │
                    │   │   2. Queries Enc(·) many times     │   │
                    │   │      → receives c1, c2, …          │   │
                    │   │   3. Outputs ciphertext c⋆         │   │
                    │   │                                    │   │
                    │   │   Wins if:                         │   │
                    │   │     Dec(c⋆) ≠ ⊥  AND               │   │
                    │   │     c⋆ ∉ {c1, c2, …}              │   │
                    │   └────────────────────────────────────┘   │
                    └───────────────────────────────────────────┘
```

#### 3.2 Advantage

The **advantage** of $\mathcal{A}$ in the INT-CTXT game is:

$$
\mathsf{Adv}_{\Pi}^{\mathsf{int\text{-}ctxt}}(\mathcal{A}) \;=\; \Pr\bigl[\, \mathsf{Forge}_{\mathcal{A},\Pi}^{\mathsf{ctxt}} \,\bigr].
$$

A scheme is INT-CTXT insecure if some PPT adversary can produce such a forgery with
non-negligible probability.

#### 3.3 Security Definition

The scheme $\Pi$ is **INT-CTXT secure** if for every PPT adversary $\mathcal{A}$,

$$
\mathsf{Adv}_{\Pi}^{\mathsf{int\text{-}ctxt}}(\mathcal{A}) \;\le\; \mathsf{negl}(\lambda).
$$

#### 3.4 Resources Consumed by the Adversary

An adversary $\mathcal{A}$ is characterized by:
- $\mathsf{Adv}_{\Pi}^{\mathsf{int\text{-}ctxt}}(\mathcal{A})$: the forgery probability (above).
- $q_E$: the number of queries to the $\mathsf{Enc}$ oracle.
- $\sigma$: the total number of message bits submitted to the oracle.
- $q_D$: the number of (possibly adaptive) decryption queries (in the stronger
  $\mathsf{INT\text{-}PCTXT}$ variant; for pure INT-CTXT this is typically zero).
- $t$: the running time of $\mathcal{A}$.

---

### 4. Security of Authenticated Encryption

A celebrated result of Bellare and Namprempre (2000) states that an AE scheme is secure
against **chosen-ciphertext attacks** (IND-CCA2 / INT-CTXT combined) if and only if it
is both IND-CPA secure and INT-CTXT secure.  More precisely:

> **Theorem (generic composition).**  If an AE scheme $\Pi$ is IND-CPA secure and
> INT-CTXT secure, then $\Pi$ is IND-CCA2 secure (and, equivalently, secure in the
> combined notion CCA2 = indistinguishability under adaptive chosen-ciphertext attack
> with ciphertext integrity).

Formally, for any PPT adversary $\mathcal{A}$ against IND-CCA2 security there exist
PPT adversaries $\mathcal{B}_1$ and $\mathcal{B}_2$ such that:

$$
\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cca2}}(\mathcal{A}) \;\le\;
\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{B}_1)
\;+\; \mathsf{Adv}_{\Pi}^{\mathsf{int\text{-}ctxt}}(\mathcal{B}_2)
\;+\; \mathsf{negl}(\lambda),
$$

where $\mathcal{B}_1$ and $\mathcal{B}_2$ consume roughly the same resources (running time,
number of queries) as $\mathcal{A}$.

Thus, **an AE scheme is secure when both conditions hold**:

| Notion | What it guarantees | Adversary resources |
|---|---|---|
| **IND-CPA** | Confidentiality: ciphertexts reveal no information about the plaintexts, even under adaptive chosen-plaintext queries. | Number of LR queries $q_E$, total message length $\sigma$, running time $t$ |
| **INT-CTXT** | Integrity: no PPT adversary can produce a new, valid ciphertext. | Number of encryption queries $q_E$, total message length $\sigma$, running time $t$ |

An AE scheme $\Pi$ is said to be **secure** (often written $\mathsf{IND\text{-}CCA2}$ secure,
or simply "secure AE") if **both**

$$
\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{A}) \;\le\; \mathsf{negl}(\lambda)
\quad \text{and} \quad
\mathsf{Adv}_{\Pi}^{\mathsf{int\text{-}ctxt}}(\mathcal{A}) \;\le\; \mathsf{negl}(\lambda)
$$

hold for all PPT adversaries $\mathcal{A}$, where the advantage bounds hold with respect
to the adversary's running time, number of queries, and total input/output length,
all of which are bounded by some fixed polynomial in the security parameter $\lambda$.

In the **generic composition** paradigm (e.g., Encrypt-then-MAC, MAC-then-Encrypt,
Encrypt-and-MAC), the IND-CPA property is provided by the underlying symmetric
encryption scheme, while the INT-CTXT property is provided by the underlying MAC.
The combination yields a scheme that is secure against adaptive chosen-ciphertext
attacks — the strongest standard notion for symmetric encryption.

---

### 5. Summary of Notations

| Symbol | Meaning |
|---|---|
| $\mathsf{Adv}_{\Pi}^{\mathsf{ind\text{-}cpa}}(\mathcal{A})$ | Distinguishing advantage in the IND-CPA game |
| $\mathsf{Adv}_{\Pi}^{\mathsf{int\text{-}ctxt}}(\mathcal{A})$ | Forgery probability in the INT-CTXT game |
| $q_E$ | Number of encryption / LR queries |
| $\sigma$ | Total length of all messages queried |
| $t$ | Adversary running time |
| $\mathsf{negl}(\lambda)$ | A negligible function in the security parameter $\lambda$ |

An AE scheme is **secure** if both advantages are negligible for all PPT adversaries
bounded by polynomial resources in $\lambda$.
