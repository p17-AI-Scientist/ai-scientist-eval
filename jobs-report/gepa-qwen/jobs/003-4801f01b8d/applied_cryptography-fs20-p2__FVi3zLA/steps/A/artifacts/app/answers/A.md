# Problem 2A: Security Notions for Authenticated Encryption

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### Definition

Let $\Pi = (\text{Gen}, \text{Enc}, \text{Dec})$ be an encryption scheme, where:
- $\text{Gen}$ is the key-generation algorithm (outputs a key $k$).
- $\text{Enc}_k(m)$ encrypts a message $m$ under key $k$, producing a ciphertext $c$.
- $\text{Dec}_k(c)$ decrypts a ciphertext $c$ under key $k$, producing a message $m$ or $\bot$.

For an AE scheme, the encryption and decryption algorithms are typically deterministic or randomized, and the scheme also has an associated integrity notion. In the IND-CPA game, we consider the **encryption oracle** and optionally a **decryption oracle**.

### The IND-CPA Game

The IND-CPA security game is played between a challenger and an adversary $\mathcal{A}$:

**Setup:** The challenger runs $k \xleftarrow{\$} \text{Gen}$ and gives $k$'s public parameters (if any) to $\mathcal{A}$.

**Phase 1 (Query):** $\mathcal{A}$ may query an **encryption oracle** $\text{Enc}_k(\cdot)$ on messages of its choice and receive the corresponding ciphertexts. Optionally, $\mathcal{A}$ may also query a **decryption oracle** $\text{Dec}_k(\cdot)$ on arbitrary ciphertexts (this depends on the specific variant; in the standard IND-CPA definition for symmetric encryption, only the encryption oracle is available since the adversary does not possess the secret key — however, in the broader authenticated encryption context, a decryption oracle may be provided for "clean" ciphertexts, i.e., those not created by the adversary).

**Challenge:** $\mathcal{A}$ submits two equal-length messages $m_0, m_1$ to the challenger. The challenger chooses a bit $b \xleftarrow{\$} \{0, 1\}$, computes $c^* = \text{Enc}_k(m_b)$, and sends $c^*$ to $\mathcal{A}$.

**Phase 2 (Query):** $\mathcal{A}$ may continue to query the encryption oracle (and optionally the decryption oracle, with the restriction that it cannot query $c^*$ on the decryption oracle — this is the "no cheating" condition).

**Output:** $\mathcal{A}$ outputs a bit $b'$.

**The adversary wins** if $b' = b$.

### Diagram

```
                  IND-CPA Game
─────────────────────────────────────────────────────

Challenger                        Adversary 𝒜
────────────                        ──────────
k ← Gen(k)
                                     ┌─ Enc_k(·) ──────► c
                                     │
                                     │  m₀, m₁
                                     │  └── b ← {$}
                                     │      c* = Enc_k(m_b)
                                     │  ┌─ Dec_k(·)* ───► m/⊥
                                     │
                                     │  ──────────────► b'
                                          │
                                          │  Win if b' = b
```

### Advantage

The advantage of adversary $\mathcal{A}$ in breaking IND-CPA security of $\Pi$ is defined as:

$$\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[b' = b] - \frac{1}{2} \right| = \frac{1}{2} \cdot \left| \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \right|$$

Equivalently, using the standard "real-or-random" or "left-or-right" formulation:

$$\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}) = \left| \Pr[\text{EXP}_0 = 1] - \Pr[\text{EXP}_1 = 1] \right|$$

where $\text{EXP}_b$ denotes the experiment where $b = 1$ (the "real" experiment) and $b = 0$ (the "random" experiment).

An AE scheme $\Pi$ is said to be **IND-CPA secure** if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the advantage $\text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A})$ is **negligible** in the security parameter $\lambda$.

### Resources

The resources consumed by the adversary $\mathcal{A}$ include:
- **Number of encryption queries** $q_E$: the number of distinct queries made to the encryption oracle.
- **Number of decryption queries** $q_D$ (if applicable): the number of distinct queries made to the decryption oracle in the broader IND-CCA-style setting (though in pure IND-CPA, no decryption queries are allowed).
- **Running time**: the total computational time (wall-clock or CPU time) to execute $\mathcal{A}$, including key generation overhead.
- **Adaptivity**: whether queries are made adaptively (each query may depend on previous responses) or non-adaptively.
- **Query length**: the total number of bits queried across all queries.

The security definition requires that for any PPT adversary $\mathcal{A}$ with the above resources bounded by polynomial in $\lambda$, the advantage remains negligible.

---

## 2. INT-CTXT Security (Integrity of Ciphertexts)

### Definition

INT-CTXT security (also called Ciphertext Integrity, often denoted as INT-CTXT) captures the property that an adversary cannot produce a valid ciphertext that was not previously output by the encryption oracle — a **forgery**.

### The INT-CTXT Game

The INT-CTXT security game is played between a challenger and an adversary $\mathcal{A}$:

**Setup:** The challenger runs $k \xleftarrow{\$} \text{Gen}$ and gives $k$'s public parameters to $\mathcal{A}$.

**Query Phase:** $\mathcal{A}$ may query:
- An **encryption oracle** $\text{Enc}_k(\cdot)$ on messages of its choice, receiving ciphertexts.
- A **decryption oracle** $\text{Dec}_k(\cdot)$ on arbitrary ciphertexts (to check validity), receiving plaintexts or $\bot$.

**Output:** $\mathcal{A}$ outputs a **ciphertext** $c^*$.

**The adversary wins (succeeds in forging)** if $\text{Dec}_k(c^*) \neq \bot$ **and** $c^*$ was **not** output by the encryption oracle during the query phase. That is:
1. $\text{Dec}_k(c^*) \neq \bot$ — the ciphertext is valid (decrypts to some plaintext).
2. $c^* \notin \{c_1, c_2, \dots, c_{q_E}\}$ — the ciphertext was never returned by the encryption oracle.

A subtlety: in some formulations, a ciphertext that $\mathcal{A}$ submitted to the decryption oracle is also excluded (to prevent trivial "self-verification" forgeries). The standard INT-CTXT definition (Bellare and Namprempre, 2000) typically excludes only ciphertexts returned by the encryption oracle.

### Diagram

```
                INT-CTXT Game
─────────────────────────────────────────────────────

Challenger                         Adversary 𝒜
────────────                         ──────────
k ← Gen(k)
                                      ┌─ Enc_k(·) ─────► c₁, c₂, ...
                                      │
                                      │  ┌─ Dec_k(·) ────► m/⊥
                                      │
                                      │  ───────────────────► c*
                                           │
                                      ┌────┴───────────────────┐
                                      │ Win if:                │
                                      │  • Dec_k(c*) ≠ ⊥       │
                                      │  • c* ∉ {c₁, c₂, ...} │
                                      └────────────────────────┘
```

### Advantage

The advantage of adversary $\mathcal{A}$ in breaking INT-CTXT security of $\Pi$ is defined as:

$$\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}) = \Pr[\text{Forge}]$$

where $\Pr[\text{Forge}]$ is the probability (over the choice of $k$ and any randomness in $\mathcal{A}$) that $\mathcal{A}$ outputs a valid forgery.

An AE scheme $\Pi$ is said to be **INT-CTXT secure** (or have **ciphertext integrity**) if for every PPT adversary $\mathcal{A}$, the advantage $\text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A})$ is **negligible** in the security parameter $\lambda$.

### Resources

The resources consumed by adversary $\mathcal{A}$ include:
- **Number of encryption queries** $q_E$: how many times the adversary called $\text{Enc}_k(\cdot)$.
- **Number of decryption queries** $q_D$: how many times the adversary called $\text{Dec}_k(\cdot)$.
- **Running time**: the total computation time of $\mathcal{A}$.
- **Output size**: the length of the forgery $c^*$.

As with IND-CPA, the definition requires that for any PPT adversary with resources bounded by a polynomial in $\lambda$, the forgery probability is negligible.

---

## 3. AE Security (Authenticated Encryption Security)

### Combined Security Notion

A symmetric encryption scheme $\Pi$ is an **Authenticated Encryption (AE) scheme** if it is both IND-CPA secure and INT-CTXT secure.

### Formal Statement

Formally, $\Pi$ is **AE-secure** if for every PPT adversary $\mathcal{A}$:

$$\text{Adv}_{\Pi}^{\text{ae}}(\mathcal{A}) \leq \text{Adv}_{\Pi}^{\text{ind-cpa}}(\mathcal{A}_1) + \text{Adv}_{\Pi}^{\text{int-ctxt}}(\mathcal{A}_2)$$

where:
- $\mathcal{A}_1$ is an adversary constructed from $\mathcal{A}$ that targets IND-CPA security, with resources roughly equivalent to those of $\mathcal{A}$.
- $\mathcal{A}_2$ is an adversary constructed from $\mathcal{A}$ that targets INT-CTXT security, with resources roughly equivalent to those of $\mathcal{A}$.

### Key Theorem (Generic Composition)

The fundamental theorem of authenticated encryption (Bellare and Namprempre, 2000; also known as the **AE Composition Theorem**) states:

> If a scheme is constructed via generic composition (e.g., Encrypt-then-MAC), then the scheme is AE-secure if the underlying encryption provides IND-CPA security and the underlying MAC provides EUF-CMA (Existential Unforgeability under Chosen Message Attacks) security.

More concretely, for a composition scheme $\Pi_{\text{comp}}$ built from encryption $E$ and MAC $\mathcal{M}$:

$$\text{Adv}_{\Pi_{\text{comp}}}^{\text{ae}}(\mathcal{A}) \leq \text{Adv}_{E}^{\text{ind-cpa}}(\mathcal{A}_1) + \text{Adv}_{\mathcal{M}}^{\text{euf-cma}}(\mathcal{A}_2)$$

where $\mathcal{A}_1$ and $\mathcal{A}_2$ run $\mathcal{A}$ as a subroutine, so:
- $\text{Time}(\mathcal{A}_1) \approx \text{Time}(\mathcal{A}) + \text{overhead}$
- $q_E^{(1)} \leq q_E$, and $q_E^{(2)} \leq q_E$
- The resources of the constructed adversaries are polynomially related to those of $\mathcal{A}$.

### Interpretation in Terms of Resources

When we say an AE scheme is secure, we mean:

1. **IND-CPA security**: No PPT adversary, making at most $q_E$ encryption queries and running in time $T$, can distinguish encryptions of two chosen messages with non-negligible advantage. The advantage is bounded by $\epsilon_{\text{ind-cpa}}(q_E, T)$.

2. **INT-CTXT security**: No PPT adversary, making at most $q_E$ encryption queries and $q_D$ decryption queries, running in time $T$, can produce a valid forgery with non-negligible probability. The advantage is bounded by $\epsilon_{\text{int-ctxt}}(q_E, q_D, T)$.

3. **Combined AE security**: Any PPT adversary attacking both confidentiality and integrity simultaneously has advantage at most:

$$\text{Adv}_{\Pi}^{\text{ae}}(\mathcal{A}) \leq \epsilon_{\text{ind-cpa}}(q_E, T) + \epsilon_{\text{int-ctxt}}(q_E, q_D, T)$$

where $q_E$ is the total number of encryption queries, $q_D$ is the total number of decryption queries, and $T$ is the running time. Both $\epsilon_{\text{ind-cpa}}$ and $\epsilon_{\text{int-ctxt}}$ are negligible functions in the security parameter $\lambda$.

---

## Summary Table

| Notion | Adversary Goal | Winning Condition | Advantage |
|--------|---------------|-------------------|-----------|
| **IND-CPA** | Distinguish encryption of $m_0$ from $m_1$ | $b' = b$ | $\left|\Pr[b'=b] - \tfrac{1}{2}\right|$ |
| **INT-CTXT** | Forge a valid ciphertext | $\text{Dec}(c^*) \neq \bot$ and $c^*$ not from oracle | $\Pr[\text{Forge}]$ |
| **AE** | Break confidentiality *or* integrity | Win either IND-CPA or INT-CTXT game | Sum of both advantages (negligible) |

---

## References

- M. Bellare and C. Namprempre, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1880, pp. 571–587, Springer, 2000.
- M. Bellare and P. Rogaway, "The security of triple encryption and a framework for code-based protocol analysis," *CRYPTO 2004*.
- D. Bellare, "Introduction to Modern Cryptography," Lecture notes (various versions).
