# Problem 2 — Authenticated Encryption (AE)

## Security Notions for Authenticated Encryption

An authenticated encryption (AE) scheme is a tuple of algorithms $\mathcal{AE} = (\mathsf{KeyGen}, \mathsf{Enc}, \mathsf{Dec})$ where:

- $\mathsf{KeyGen}(1^\lambda)$ outputs a secret key $K$.
- $\mathsf{Enc}_K(M)$ outputs a ciphertext $C$ (and possibly an associated tag or nonce, depending on the mode).
- $\mathsf{Dec}_K(C)$ outputs a plaintext $M$ or a special failure symbol $\bot$.

AE security is defined as the **conjunction** of two independent security notions:

1. **IND-CPA** (indistinguishability under chosen-plaintext attacks): confidentiality / semantic security.
2. **INT-CTXT** (integrity of ciphertexts): authenticity / unforgeability.

We define each notion formally below.

---

## 1. IND-CPA Security

### Game and Oracle Access

Let $\mathcal{A}$ be an adversary. The IND-CPA security game proceeds as follows:

**Setup:** The challenger runs $K \leftarrow \mathsf{KeyGen}(1^\lambda)$.

**Phase 1 — Learning queries:** $\mathcal{A}$ may submit an arbitrary number of *learning queries* $(M_0, M_1)$ where $|M_0| = |M_1|$. For each such query, the challenger chooses a bit $b \in \{0,1\}$ (fixed for the entire game), encrypts $C \leftarrow \mathsf{Enc}_K(M_b)$, and returns $C$ to $\mathcal{A}$.

**Phase 2 — Additional queries (optional):** Depending on the variant, $\mathcal{A}$ may also make encryption queries on *single* messages $M$ (obtaining $\mathsf{Enc}_K(M)$). In the basic IND-CPA notion we consider, only the oracle described above is available.

**Output:** $\mathcal{A}$ outputs a bit $b'$.

### Advantage

The advantage of $\mathcal{A}$ against $\mathcal{AE}$ in the IND-CPA game is defined as

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \bigl| \, \Pr[b' = b] \;-\; \tfrac{1}{2} \,\bigr| \;=\; \tfrac{1}{2} \, \bigl| \, \Pr[b' = 1 \mid b = 1] \;-\; \Pr[b' = 1 \mid b = 0] \,\bigr|.
$$

Equivalently, one often writes

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \bigl| \, \Pr[b' = b] \;-\; \Pr[b' \neq b] \,\bigr|.
$$

### Diagram (informal)

```
         ┌──────────────────────┐
         │       Challenger      │
         │  K ← KeyGen()         │
         │  b ∈ {0,1} chosen     │
         └────────┬──────────────┘
                  │
                  │  Learning queries (M0, M1) with |M0| = |M1|
                  │  C ← EncK(Mb)
                  │  Return C
         ┌────────▼──────────────┐
         │        Adversary A    │
         │  May ask many queries │
         └────────┬──────────────┘
                  │
                  │  Output b'
                  │
         ┌────────▼──────────────┐
         │  Win iff  b' = b      │
         └──────────────────────┘
```

### Security Definition

$\mathcal{AE}$ is **IND-CPA secure** if for all PPT adversaries $\mathcal{A}$, the advantage $\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}}(\mathcal{A})$ is a negligible function in the security parameter $\lambda$.

---

## 2. INT-CTXT Security

### Game and Oracle Access

Let $\mathcal{A}$ be an adversary. The INT-CTXT security game proceeds as follows:

**Setup:** The challenger runs $K \leftarrow \mathsf{KeyGen}(1^\lambda)$.

**Query phase:** $\mathcal{A}$ may submit encryption queries on messages $M$ of its choice. For each query, the challenger computes $C \leftarrow \mathsf{Enc}_K(M)$ and returns $C$ to $\mathcal{A}$. Let $Q$ denote the set of all ciphertexts returned to $\mathcal{A}$ (the *query set*).

**Forge attempt:** $\mathcal{A}$ outputs a *forge* ciphertext $C^\star$.

**Win condition:** $\mathcal{A}$ wins if
1. $\mathsf{Dec}_K(C^\star) \neq \bot$ (i.e., $C^\star$ is accepted and decrypts to some valid message), **and**
2. $C^\star \notin Q$ (i.e., $C^\star$ is a *fresh* ciphertext not previously returned by the challenger).

### Advantage

The advantage of $\mathcal{A}$ against $\mathcal{AE}$ in the INT-CTXT game is defined as

$$
\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \Pr[\mathcal{A} \text{ wins the INT-CTXT game}].
$$

### Diagram (informal)

```
         ┌──────────────────────┐
         │       Challenger      │
         │  K ← KeyGen()         │
         └────────┬──────────────┘
                  │
                  │  Encryption queries M → C = EncK(M)
                  │  Q = set of all returned ciphertexts
         ┌────────▼──────────────┐
         │        Adversary A    │
         │  May ask many enc. q. │
         └────────┬──────────────┘
                  │
                  │  Output C*
                  │
         ┌────────▼───────────────────────────┐
         │  A wins if:                         │
         │    DecK(C*) ≠ ⊥  AND  C* ∉ Q       │
         │    (i.e., a valid, fresh forgery)   │
         └────────────────────────────────────┘
```

### Security Definition

$\mathcal{AE}$ is **INT-CTXT secure** if for all PPT adversaries $\mathcal{A}$, the advantage $\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\mathcal{AE}}(\mathcal{A})$ is a negligible function in the security parameter $\lambda$.

---

## 3. AE Security (Combined Notion)

### Definition

An AE scheme $\mathcal{AE}$ is **secure** if it is both IND-CPA secure and INT-CTXT secure. That is, for any PPT adversary $\mathcal{A}$, both

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}}(\mathcal{A}) \quad \text{and} \quad \mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\mathcal{AE}}(\mathcal{A})
$$

are negligible in $\lambda$.

Equivalently, some authors define a combined AE security game (IND-CCA-style or AE-enc/auth game) where the adversary's advantage is bounded by a function of the individual advantages via a hybrid argument. A standard compositional result states:

$$
\mathsf{Adv}^{\mathsf{ae}}_{\mathcal{AE}}(\mathcal{A}) \;\leq\; \mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}}(\mathcal{A}_1) \;+\; \mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\mathcal{AE}}(\mathcal{A}_2),
$$

for appropriately constructed adversaries $\mathcal{A}_1, \mathcal{A}_2$ derived from $\mathcal{A}$, where the right-hand side terms are both negligible. This shows that achieving both IND-CPA and INT-CTXT implies security of the composed scheme as an authenticated encryption scheme.

### Resources Consumed by the Adversary

The security of $\mathcal{AE}$ is parameterised by the resources available to the adversary:

| Resource | Symbol | Description |
|----------|--------|-------------|
| Time (running time) | $t$ | Total CPU time of $\mathcal{A}$ (including overhead). |
| Number of encryption queries | $q_E$ | Total number of oracle queries made by $\mathcal{A}$ (in both IND-CPA and INT-CTXT games). |
| Total query length | $\sigma$ | Sum of the lengths of all messages submitted to encryption oracles. |
| Output length | $\ell$ | Length of the forged ciphertext in the INT-CTXT game. |

An AE scheme $\mathcal{AE}$ is considered secure if, for every adversary $\mathcal{A}$ running in time at most $t$ and making at most $q_E$ encryption queries on at most $\sigma$ total bits, both advantages satisfy

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}}(\mathcal{A}) \;\leq\; \mathsf{negl}(\lambda)
\qquad\text{and}\qquad
\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\mathcal{AE}}(\mathcal{A}) \;\leq\; \mathsf{negl}(\lambda),
$$

where $\mathsf{negl}(\cdot)$ denotes a negligible function. In practice, concrete bounds are often stated as

$$
\mathsf{Adv}^{\mathsf{ind\text{-}cpa}}_{\mathcal{AE}}(\mathcal{A}) \;\leq\; \epsilon_{\mathsf{prf}}(t, q_E, \sigma) \;+\; \frac{q_E^2}{2 \cdot 2^n}
\qquad\text{and}\qquad
\mathsf{Adv}^{\mathsf{int\text{-}ctxt}}_{\mathcal{AE}}(\mathcal{A}) \;\leq\; \epsilon_{\mathsf{prf}}(t, q_E, \sigma) \;+\; \frac{1}{2^n},
$$

where $\epsilon_{\mathsf{prf}}$ is the advantage of the underlying primitive (e.g., a PRF or stream cipher) and $n$ is the block/tag size. The $q_E^2/2^n$ term arises from a birthday-bound collision in the nonce or internal state, and the $1/2^n$ term from guessing a valid tag/ciphertext.

Thus, **an AE scheme is secure if and only if no efficient adversary (bounded in time, number of queries, and total data processed) can distinguish encryptions of two equal-length messages with non-negligible advantage (IND-CPA), and no efficient adversary can produce a valid ciphertext on a new message with non-negligible advantage (INT-CTXT).**

---

### Summary Table

| Notion | What it guarantees | Adversary's goal | Advantage |
|--------|-------------------|------------------|-----------|
| IND-CPA | Confidentiality (semantic security) | Distinguish $E_K(M_0)$ from $E_K(M_1)$ | $\bigl|\Pr[b' = b] - \tfrac{1}{2}\bigr|$ |
| INT-CTXT | Authenticity / unforgeability | Forge a valid ciphertext on a new message | $\Pr[\mathsf{forge}]$ |
| AE (combined) | Both confidentiality and authenticity | Either break IND-CPA or forge (both must be hard) | $\mathsf{Adv}^{\mathsf{ind\text{-}cpa}} + \mathsf{Adv}^{\mathsf{int\text{-}ctxt}}$ |
