# Problem 2 — Authenticated Encryption (AE) Security Notions

## Definitions and Security Notions for AE Schemes

An *Authenticated Encryption (AE) scheme* is a tuple of algorithms $\Pi = (\mathsf{KeyGen}, \mathsf{Enc}, \mathsf{Dec})$ operating over a message space $\mathcal{M}$, a ciphertext space $\mathcal{C}$, and a key space $\mathcal{K}$. We consider the **randomised** (stateless) setting, where encryption may use fresh randomness on each invocation.

---

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### Security Game

Let $\Pi = (\mathsf{KeyGen}, \mathsf{Enc}, \mathsf{Dec})$ be an encryption scheme and let $\mathcal{A}$ be an adversary. The **IND-CPA security game**, denoted $\mathsf{Game}_{\Pi,\mathcal{A}}^{\text{ind-cpa}}$, proceeds as follows:

```
Game: IND-CPA
────────────────────────────────────────────────────────
1. k ← KeyGen()
2. (m₀, m₁, state) ← A¹(1^λ, k)
      with |m₀| = |m₁|
3. b ← {0, 1}
4. c ← Enc(k, m_b)
5. b' ← A²(c, state)
6. Return b'
────────────────────────────────────────────────────────
```

Here $\mathcal{A} = (\mathcal{A}^1, \mathcal{A}^2)$ consists of two (possibly probabilistic) algorithms. Step 1 samples the key; step 2 is the *challenge generation* phase, where $\mathcal{A}^1$ produces two equal-length messages $m_0, m_1$ (and possibly some internal state); step 3–4 is the *encryption oracle* call encrypting the challenged message $m_b$ for a uniformly random bit $b \in \{0, 1\}$; step 5 is the *guessing* phase where $\mathcal{A}^2$ outputs its guess $b'$ of the bit $b$.

### Adversary's Advantage

The **advantage** of adversary $\mathcal{A}$ in the IND-CPA game is defined as:

$$
\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{ind-cpa}}(\lambda)
\;=\;
\bigl| \Pr[\mathsf{Game}_{\Pi,\mathcal{A}}^{\text{ind-cpa}} = 1] - \tfrac{1}{2} \bigr|
\;=\;
\Bigl| \Pr[b' = b] - \tfrac{1}{2} \Bigr|.
$$

Equivalently, writing $\mathsf{Pr}_{b=0}$ and $\mathsf{Pr}_{b=1}$ for the probabilities conditioned on the challenge bit being 0 or 1 respectively:

$$
\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{ind-cpa}}(\lambda)
\;=\;
\frac{1}{2}\Bigl| \Pr[b' = 1 \mid b = 0] - \Pr[b' = 1 \mid b = 1] \Bigr|.
$$

### Definition of IND-CPA Security

The scheme $\Pi$ is **IND-CPA secure** if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the advantage $\mathsf{Adv}_{\Pi,\mathcal{A}}^{\text{ind-cpa}}(\lambda)$ is a **negligible** function in the security parameter $\lambda$. That is, for every positive polynomial $p(\cdot)$, there exists an $N$ such that for all $\lambda > N$:

$$
\mathsf{Adv}_{\Pi,\mathcal{A}}^{\text{ind-cpa}}(\lambda) < \frac{1}{p(\lambda)}.
$$

### Resource Bounds

An adversary $\mathcal{A}$ is characterised by:
- **Computational resources:** running time $t$ (polynomial in $\lambda$).
- **Query budget:** in the IND-CPA game, the adversary makes **no queries** to an encryption oracle (hence "CPA" without further qualification here denotes *passive* adversary; in some formulations a bounded number of encryption queries is allowed, and the bound is subsumed in the overall polynomial-time constraint).
- **Message length:** $|m_0| = |m_1| = \ell(\lambda)$ for some polynomial $\ell$.

The security statement asserts that **no** PPT adversary can achieve non-negligible advantage within these resource bounds.

---

## 2. INT-CTXT Security (Integrity of Ciphertexts)

### Security Game

Let $\Pi = (\mathsf{KeyGen}, \mathsf{Enc}, \mathsf{Dec})$ be an encryption scheme with an associated verification (decryption) algorithm. The **INT-CTXT security game**, denoted $\mathsf{Game}_{\Pi,\mathcal{A}}^{\text{int-ctxt}}$, proceeds as follows:

```
Game: INT-CTXT
────────────────────────────────────────────────────────
1. k ← KeyGen()
2. (c*, state) ← A¹^{Enc(k,·)}(1^λ)
3. Let S = the set of all ciphertexts returned to A¹ during step 2
4. If c* ∉ S, output 1 (forge succeeded); else output 0
────────────────────────────────────────────────────────
```

Here $\mathcal{A} = (\mathcal{A}^1, \mathcal{A}^2)$ (where $\mathcal{A}^2$ is unused). In step 2, $\mathcal{A}^1$ has **adaptive access to an encryption oracle** $\mathcal{O}_k(m) = \mathsf{Enc}(k, m)$ and can obtain any number of ciphertexts. The adversary outputs a candidate ciphertext $c^*$ along with its internal state.

In the standard formulation (Bellare–Rogaway, Bellare–Namprete), the adversary wins (outputs 1) if:
1. $c^*$ was **not** previously returned by the encryption oracle (a *fresh* ciphertext), **and**
2. $\mathsf{Dec}(k, c^*) \neq \bot$, i.e., the decryption/verification algorithm accepts $c^*$ as valid.

The game above captures this by defining "forge succeeded" as producing a fresh, accepted ciphertext.

### Adversary's Advantage

The **advantage** of adversary $\mathcal{A}$ in the INT-CTXT game is defined as:

$$
\mathsf{Adv}_{\Pi, \mathcal{A}}^{\text{int-ctxt}}(\lambda)
\;=\;
\Pr\bigl[\mathsf{Game}_{\Pi,\mathcal{A}}^{\text{int-ctxt}} = 1\bigr].
$$

That is, the advantage is simply the **probability** that $\mathcal{A}$ produces a valid, fresh ciphertext.

### Definition of INT-CTXT Security

The scheme $\Pi$ is **INT-CTXT secure** if for every PPT adversary $\mathcal{A}$, the advantage $\mathsf{Adv}_{\Pi,\mathcal{A}}^{\text{int-ctxt}}(\lambda)$ is negligible in $\lambda$.

### Resource Bounds

An adversary $\mathcal{A}$ is characterised by:
- **Computational resources:** running time $t$ (polynomial in $\lambda$).
- **Encryption queries:** $q_e$ queries to the encryption oracle $\mathsf{Enc}(k, \cdot)$, where $q_e \le q(\lambda)$ for some polynomial $q$.
- **Ciphertext length:** the output ciphertext $c^*$ has polynomial length in $\lambda$.

The security statement asserts that **no** PPT adversary, making at most $q(\lambda)$ encryption queries, can produce a valid, fresh ciphertext except with negligible probability.

---

## 3. Combined AE Security from IND-CPA + INT-CTXT

### The Composition Theorem

The following standard composition result (Bellare–Namprete, 2000) connects the two notions:

> **Theorem.** Let $\Pi = (\mathsf{KeyGen}, \mathsf{Enc}, \mathsf{Dec})$ be an AE scheme. If $\Pi$ is IND-CPA secure and INT-CTXT secure, then $\Pi$ is **AE-secure** (i.e., secure against adaptive chosen-ciphertext attacks in the authenticated-encryption sense). More precisely, for any adversary $\mathcal{B}$ against the AE security notion, there exist adversaries $\mathcal{A}_{\text{cpa}}$ and $\mathcal{A}_{\text{ctxt}}$ such that:
>
> $$
> \mathsf{Adv}_{\Pi, \mathcal{B}}^{\text{ae}}(\lambda)
> \;\le\;
> \mathsf{Adv}_{\Pi, \mathcal{A}_{\text{cpa}}}^{\text{ind-cpa}}(\lambda)
> \;+\;
> \mathsf{Adv}_{\Pi, \mathcal{A}_{\text{ctxt}}}^{\text{int-ctxt}}(\lambda),
> $$
>
> where the reduction adversaries $\mathcal{A}_{\text{cpa}}$ and $\mathcal{A}_{\text{ctxt}}$ run in time essentially the same as $\mathcal{B}$ and make the same number of queries.

### What It Means for an AE Scheme to Be Secure

An AE scheme $\Pi$ is considered **secure** if **both** of the following hold:

1. **Confidentiality:** $\Pi$ is IND-CPA secure — no efficient adversary can distinguish encryptions of two chosen plaintexts.
2. **Authenticity / Integrity:** $\Pi$ is INT-CTXT secure — no efficient adversary can forge a valid ciphertext (a fresh ciphertext that the decryption algorithm accepts).

In terms of resources consumed by the adversary:

- **Time:** The adversary runs in polynomial time $t(\lambda) = \mathsf{poly}(\lambda)$.
- **Queries:** The adversary makes at most $q_e(\lambda) = \mathsf{poly}(\lambda)$ encryption queries (for INT-CTXT) and an arbitrary number of decryption queries (in the full AE-CCA game, though INT-CTXT does not grant decryption oracle access).
- **Advantage:** The combined advantage is bounded by the sum of the individual advantages, each of which is negligible. Therefore the total advantage is also negligible.

### Summary Table

| Notion | Property | Adversary Goal | Advantage | Security Condition |
|--------|----------|----------------|-----------|--------------------|
| IND-CPA | Confidentiality | Distinguish encryptions of $m_0$ vs $m_1$ (no oracle access) | $\bigl|\Pr[b'=b] - \frac{1}{2}\bigr|$ | Negligible for all PPT $\mathcal{A}$ |
| INT-CTXT | Authenticity / Integrity | Forge a valid, fresh ciphertext (with encryption oracle access) | $\Pr[\text{forge}]$ | Negligible for all PPT $\mathcal{A}$ |

An AE scheme is **secure** precisely when it is secure in **both** senses simultaneously, ensuring that an adversary cannot gain any information about the plaintexts (IND-CPA) nor can it fabricate undetectable ciphertexts (INT-CTXT).

---

## Appendix: Conceptual Diagram

```
                    ┌──────────────────────────────────────┐
                    │         Encryption Oracle            │
                    │         Enc(k, m) → c                │
                    │                                      │
       IND-CPA      │  ┌──────┐  ┌──────┐  ┌──────┐       │
   (Confidentiality)│  │ m_0  │  │ m_1  │  │ m_i  │  ...  │  A^1 produces (m_0, m_1)
                    │  └──┬───┘  └──┬───┘  └──┬───┘       │
                    └─────┼────────┼────────┼─────────────┘
                          │   b    │        │
                          ▼        ▼        ▼
                        ┌────────────────────────┐
                        │     Challenger          │
                        │  c = Enc(k, m_b)       │
                        └──────────┬─────────────┘
                                   │
                                   ▼ c
                          ┌────────────────────────┐
                          │     Adversary A^2       │
                          │  Output: b' (guess of b)│
                          └────────────────────────┘
                    Advantage = |Pr[b' = b] - 1/2|

                    ┌──────────────────────────────────────┐
                    │         Encryption Oracle            │
                    │         Enc(k, m) → c                │
                    │                                      │
       INT-CTXT     │  ┌──────┐  ┌──────┐  ┌──────┐       │
   (Authenticity)   │  │ m_1  │  │ m_2  │  │ m_i  │  ...  │ A^1 queries and collects S = {c_1, c_2, ..., c_q}
                    │  └──┬───┘  └──┬───┘  └──┬───┘       │
                    │     │        │        │             │
                    └─────┼────────┼────────┼─────────────┘
                          ▼        ▼        ▼
                        ┌────────────────────────┐
                        │     Adversary           │
                        │  Output: c* (forgery)   │
                        │  Win if c* ∉ S and     │
                        │    Dec(k, c*) ≠ ⊥       │
                        └────────────────────────┘
                    Advantage = Pr[Forge succeeds]
```

---

## References

1. M. Bellare and A. Namprete, "Authenticated Encryption: Relations among Notions and Analysis of the Generic Composition Paradigm," *Lecture Notes in Computer Science*, vol. 1833, pp. 571–587, 2000.
2. M. Bellare and P. Rogaway, "Authenticated Encryption with Relations among Notions and Analysis of the Generic Composition Paradigm," *CRYPTO 2000*, Lecture Notes in Computer Science, vol. 1880, pp. 531–545, 2000.
3. C. Paar and J. Pelzl, *Understanding Cryptography: A Textbook for Students and Practitioners*, Springer, 2010, Chapter 10 (Authenticated Encryption).
