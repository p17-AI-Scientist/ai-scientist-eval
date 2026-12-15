# Question E: Security Notion for Nonce-Based MAC Schemes

The appropriate security notion for nonce-based MAC schemes is **strong unforgeability under nonce-based chosen-message attacks**, commonly abbreviated **nSUF-CMA** (or **SUF-CNA** in the Bellare–Tackmann notation, where "CNA" stands for *chosen-Nonce-and-Message Attacks*).

---

## 1. nSUF-CMA Security Game

Let $\Pi = (\mathsf{KGen}, \mathsf{Tag}, \mathsf{Vfy})$ be a nonce-based MAC scheme. The security game $\mathbf{Exp}_{\Pi}^{\text{nSUF-CMA}}(\mathcal{A})$ between a challenger and an adversary $\mathcal{A}$ proceeds as follows:

### 1.1 Setup

1. The challenger runs $k \xleftarrow{\$} \mathsf{KGen}(1^\lambda)$ and gives the security parameter $1^\lambda$ to $\mathcal{A}$, but keeps $k$ secret.

### 1.2 Query Phase (Tag Oracle)

2. $\mathcal{A}$ may adaptively query a tagging oracle $\mathcal{O}$ on pairs $(n, m) \in \mathcal{N} \times \mathcal{M}$. For each query:

   - **Nonce-check:** If the nonce $n$ has already been used in a prior query, the oracle returns $\bot$ (a "nonce violation" signal) and $\mathcal{A}$ **does not** win the game. This models the protocol requirement that each nonce is used at most once.
   - **Otherwise**, the oracle computes $\tau \xleftarrow{\$} \mathsf{Tag}(k, n, m)$, returns $\tau$ to $\mathcal{A}$, and records the pair $(n, m)$ as used.

3. $\mathcal{A}$ makes at most $q$ valid tag queries, producing a list $\mathcal{Q} = \{(n_1, m_1, \tau_1), \dots, (n_q, m_q, \tau_q)\}$ where all $n_i$ are distinct.

### 1.3 Forgery Phase

4. $\mathcal{A}$ outputs a forgery tuple $(m^*, n^*, \tau^*)$.

5. **$\mathcal{A}$ wins** if **all three** of the following conditions hold simultaneously:

   - **(Validity)** $\mathsf{Vfy}(k, n^*, m^*, \tau^*) = 1$.
   - **(Novel nonce)** $n^* \neq n_i$ for all $i \in \{1, \dots, q\}$. That is, the nonce in the forgery has **never been used** before.
   - **(Strongness)** If we allowed the same nonce to be queried (for analysis purposes), the output $(m^*, \tau^*)$ must be a *new* pair: $(m^*, \tau^*) \notin \{(m_1, \tau_1), \dots, (m_q, \tau_q)\}$. Equivalently, either $m^* \neq m_i$ for all $i$, or (in the hypothetical case where $n^* = n_i$ for some $i$) $\tau^* \neq \tau_i$. In practice, since condition 2 already ensures $n^*$ is fresh, condition 3 is automatically satisfied for *any* $m^*$ (whether new or reused). The strong unforgeability requirement is included to close the definition in case one analyzes relaxations where the nonce check is lifted.

> **Simplified view of the winning condition:** A valid forgery is a triple $(m^*, n^*, \tau^*)$ such that:
> 1. The tag verifies: $\mathsf{Vfy}(k, n^*, m^*, \tau^*) = 1$.
> 2. The nonce $n^*$ was never submitted to the tag oracle.
> 3. The pair $(m^*, \tau^*)$ is not equal to any $(m_i, \tau_i)$ produced by the tag oracle.

### 1.4 Advantage

The advantage of $\mathcal{A}$ is:

$$
\operatorname{Adv}_{\Pi}^{\text{nSUF-CMA}}(\mathcal{A}) \;=\; \Pr\Big[\,\mathbf{Exp}_{\Pi}^{\text{nSUF-CMA}}(\mathcal{A}) = 1\,\Big],
$$

where the probability is over the choice of $k$ and the internal randomness of $\mathcal{A}$.

---

## 2. Definition of Security

A nonce-based MAC scheme $\Pi$ is **secure** (or **nSUF-CMA secure**) if for every efficient adversary $\mathcal{A}$, the advantage $\operatorname{Adv}_{\Pi}^{\text{nSUF-CMA}}(\mathcal{A})$ is negligible in the security parameter $\lambda$.

Formally:

$$
\forall \text{ PPT } \mathcal{A}, \quad \operatorname{Adv}_{\Pi}^{\text{nSUF-CMA}}(\mathcal{A}) \;\le\; \operatorname{negl}(\lambda).
$$

---

## 3. Key Distinctions from Standard MAC Security

The nSUF-CMA notion differs from standard SUF-CMA in several important ways:

| Aspect | Standard MAC (SUF-CMA) | Nonce-Based MAC (nSUF-CMA) |
|--------|------------------------|----------------------------|
| **Oracle input** | Single message $m$ | Pair $(n, m)$ |
| **Nonce constraint** | N/A | Each nonce used at most once; oracle returns $\bot$ on repetition |
| **Forgery requirement** | New $(m, \tau)$ pair | Fresh nonce $n^*$ plus valid $(m^*, \tau^*)$ pair |
| **Security guarantee** | No prior tag can be reproduced | No forgery under *any* previously unused nonce |

### Why the nonce-check matters

The critical design feature of the nSUF-CMA game is the **nonce-check** in the query phase. When $\mathcal{A}$ submits a nonce that has already been used, the oracle returns $\bot$ *and the adversary does not win*. This is the essence of nonce-based security: the scheme is guaranteed to be unforgeable **as long as nonces are unique**. Nonce reuse is explicitly excluded from the security guarantee — its consequences are handled by the game structure (the query itself fails) rather than by requiring the adversary to produce a forgery under a reused nonce.

This is fundamentally different from a standard MAC, where the oracle always succeeds and the only requirement for a forgery is that the $(m, \tau)$ pair is novel.

---

## 4. Alternative: Weak Unforgeability (nWUF-CMA)

A weaker notion, **nWUF-CMA** (weak unforgeability under nonce-based chosen-message attacks), relaxes the strong unforgeability condition: the adversary need only produce a valid $(m^*, n^*, \tau^*)$ with a *fresh* nonce, without the strong unforgeability condition. In the nWUF-CMA game, a forgery is valid if:

1. $\mathsf{Vfy}(k, n^*, m^*, \tau^*) = 1$.
2. $n^*$ was never used in any query to the tag oracle.

This is weaker because it does not rule out the adversary producing a valid tag for a message that was previously tagged with a different nonce. All standard MAC constructions (including $\mathsf{Tag}(k, n, m) = F(k, n, m)$ for a secure PRF $F$) achieve nSUF-CMA, making the stronger notion the natural choice.

---

## 5. Summary

The nSUF-CMA security notion for nonce-based MACs requires that **no efficient adversary, given access to a tag oracle that enforces nonce uniqueness, can produce a valid tag for any new (nonce, message) pair on a never-before-seen nonce**. The "strong" variant additionally requires the forgery tag to differ from any previously generated tag for the same message, closing the definition even in analyses that relax the nonce-check condition. This notion captures the intended security guarantee: a nonce-based MAC is unforgeable provided that each nonce is used at most once.
