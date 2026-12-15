# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question A (4 points)

Security for AE schemes is defined in terms of the combination of two security notions: indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security). Give definitions of these two security notions, using diagrams to illustrate your answer if you wish. In each case, define the adversary’s advantage, and state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 2, Question A — Security Definitions for Authenticated Encryption

## The Authenticated Encryption (AE) Scheme

An AE scheme is a triplet of probabilistic algorithms $\mathcal{AE} = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$:

- $\mathsf{Gen}(1^\lambda) \to k$: On input a security parameter $1^\lambda$, outputs a symmetric key $k$.
- $\mathsf{Enc}_k(m) \to c$: On input a key $k$ and a plaintext message $m$, outputs a ciphertext $c$.
- $\mathsf{Dec}_k(c) \to m$ or $\perp$: On input a key $k$ and a ciphertext $c$, outputs either a plaintext $m$ or a special symbol $\perp$ denoting rejection.

---

## 1. IND-CPA Security (Indistinguishability under Chosen Plaintext Attacks)

### Security Game

The IND-CPA security game is played between a challenger $\mathcal{C}$ and an adversary $\mathcal{A}$. The game proceeds as follows:

```
IND-CPA Game for an AE Scheme AE = (Gen, Enc, Dec):

1.  $k \xleftarrow{\$} \mathsf{Gen}(1^\lambda)$
2.  $b \xleftarrow{\$} \{0, 1\}$
3.  $\mathcal{A}$ is given oracle access to $\mathsf{Enc}_k(\cdot)$ (the real encryption oracle).
4.  $\mathcal{A}$ may issue an arbitrary polynomial number of encryption queries $m^{(i)}$, receiving $c^{(i)} = \mathsf{Enc}_k(m^{(i)})$ in return.
5.  $\mathcal{A}$ outputs a pair of equal-length messages $(m_0, m_1)$ with $|m_0| = |m_1|$.
6.  $\mathcal{C}$ computes the challenge ciphertext $c^* \leftarrow \mathsf{Enc}_k(m_b)$ and sends $c^*$ to $\mathcal{A}$.
7.  $\mathcal{A}$ continues to have oracle access to $\mathsf{Enc}_k(\cdot)$ (it may query $m_0$ or $m_1$ after the challenge; this would yield $c^*$ again, which does not help the adversary distinguish $b$).
8.  $\mathcal{A}$ outputs a bit $b'$.
9.  $\mathcal{A}$ wins if $b' = b$.
```

### Advantage

The advantage of adversary $\mathcal{A}$ in the IND-CPA game is defined as:

$$\displaystyle \mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \bigl| \Pr[b' = b] - \tfrac{1}{2} \bigr| \;=\; \frac{1}{2} \, \bigl| \Pr[b' = 1 \mid b = 1] - \Pr[b' = 1 \mid b = 0] \bigr|.$$

Equivalently, letting $\Pr[b' = b]$ denote the probability over the random choices of $k$, $b$, and the internal coins of $\mathcal{A}$:

$$\mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \left| \Pr\!\Bigl[\,\bigl(k \xleftarrow{\$} \mathsf{Gen};\; b \xleftarrow{\$} \{0,1\};\; c \leftarrow \mathsf{Enc}_k(m_b);\; b' \leftarrow \mathcal{A}^{\mathsf{Enc}_k(\cdot)}(m_0, m_1, c) = b\Bigr)\right] - \frac{1}{2} \right|.$$

### Meaning

An AE scheme is **IND-CPA secure** if for every probabilistic polynomial-time (PPT) adversary $\mathcal{A}$, the advantage $\mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A})$ is a **negligible function** of the security parameter $\lambda$. That is, no efficient adversary can distinguish encryptions of two chosen equal-length messages from a random guess with non-negligible advantage.

---

## 2. INT-CTXT Security (Integrity of Ciphertexts)

### Security Game

The INT-CTXT security game is played between a challenger $\mathcal{C}$ and an adversary $\mathcal{A}$:

```
INT-CTXT Game for an AE Scheme AE = (Gen, Enc, Dec):

1.  $k \xleftarrow{\$} \mathsf{Gen}(1^\lambda)$
2.  $\mathcal{A}$ is given oracle access to $\mathsf{Enc}_k(\cdot)$.
3.  $\mathcal{A}$ may issue an arbitrary polynomial number of encryption queries $m^{(i)}$, receiving $c^{(i)} = \mathsf{Enc}_k(m^{(i)})$ in return.
    Let $\mathcal{S} = \{c^{(1)}, c^{(2)}, \ldots\}$ be the set of all ciphertexts returned by the oracle.
4.  $\mathcal{A}$ outputs a single ciphertext $c^*$.
5.  $\mathcal{A}$ wins if:
    - $\mathsf{Dec}_k(c^*) \neq \perp$  (the ciphertext is valid/not rejected), and
    - $c^* \notin \mathcal{S}$           (the ciphertext is "fresh", i.e., not previously returned by the encryption oracle).
```

A diagram illustrating the game flow:

```
                ┌─────────────────────────────────────────────┐
                │             Challenger                       │
                │                                              │
   ┌───────┐    │     k ← Gen(1^λ)                            │
   │       │    │                                              │
   │  A    │◄──►│     Enc_k(·) oracle                          │
   │       │    │                                              │
   └───┬───┘    │     ┌──────────────────┐                     │
       │        │     │  Output c*       │                     │
       │ c^(i)  │     └───────┬──────────┘                     │
       │◄───────┘             │                                │
       │                      ▼                                │
       │              ┌───────────────────┐                    │
       │              │ Check:            │                    │
       │              │ Dec_k(c*) ≠ ⊥  AND│                    │
       │              │ c* ∉ S            │                    │
       │              └───────────────────┘                    │
       │                      │                                │
       │                  ┌───┴───┐                            │
       │                  │ Wins  │ (A succeeds)               │
       └──────────────────┘       └────────────────────────────
```

### Advantage

The advantage of adversary $\mathcal{A}$ in the INT-CTXT game is:

$$\displaystyle \mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \Pr\bigl[\,\mathcal{A}\ \text{wins the INT-CTXT game}\,\].$$

Explicitly:

$$\mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A}) \;=\; \Pr\!\Bigl[\,\bigl(k \xleftarrow{\$} \mathsf{Gen};\; c^* \leftarrow \mathcal{A}^{\mathsf{Enc}_k(\cdot)};\; \mathsf{Dec}_k(c^*) \neq \perp \ \wedge\ c^* \notin \mathcal{S}\,\bigr)\Bigr].$$

### Meaning

An AE scheme is **INT-CTXT secure** if for every PPT adversary $\mathcal{A}$, the advantage $\mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A})$ is a negligible function of $\lambda$. That is, no efficient adversary can forge a valid ciphertext that was not produced by the encryption oracle.

---

## 3. Combined AE Security

An AE scheme $\mathcal{AE} = (\mathsf{Gen}, \mathsf{Enc}, \mathsf{Dec})$ is considered **secure** (or simply **AE-secure**) if it is both IND-CPA secure and INT-CTXT secure. In formal terms:

> For every PPT adversary $\mathcal{A}$ making at most $q$ encryption queries and running in time at most $T$, both
>
> $$\mathbf{Adv}^{\text{IND-CPA}}_{\mathcal{AE}}(\mathcal{A}) \leq \mathsf{negl}(\lambda) \quad\text{and}\quad \mathbf{Adv}^{\text{INT-CTXT}}_{\mathcal{AE}}(\mathcal{A}) \leq \mathsf{negl}(\lambda),$$
>
> where $\mathsf{negl}(\cdot)$ denotes a negligible function in the security parameter $\lambda$.

### Resources Consumed by the Adversary

The security definition constrains the adversary in the following resources:

1. **Computational power (time):** The adversary must be a PPT algorithm. Its total running time — including all oracle queries and the final output phase — must be bounded by a polynomial in $\lambda$.

2. **Number of queries:** The adversary may issue at most a polynomial (in $\lambda$) number of queries to the encryption oracle. In the IND-CPA game, this includes the query to obtain the challenge ciphertext (which is one additional "query" in practice). In the INT-CTXT game, this is simply the number of plaintexts the adversary submits to the encryption oracle before producing its forgery.

3. **Key space:** The key $k$ is chosen uniformly at random from the key space generated by $\mathsf{Gen}(1^\lambda)$, and the adversary has no prior information about $k$.

### Relationship Between IND-CPA + INT-CTXT and CCA2 Security

A foundational result in authenticated encryption (Bellare and Rogaway, 1995; Bellare and Namprempre, 2000) establishes that an AE scheme that is both IND-CPA and INT-CTXT secure achieves **indistinguishability under adaptive chosen-ciphertext attacks (IND-CCA2)**, which is the standard notion of confidentiality in the presence of an adversary that can obtain decryptions of any ciphertexts of its choice (except the challenge itself). This result justifies why the combination of IND-CPA and INT-CTXT is regarded as the gold-standard security notion for authenticated encryption schemes.

The key insight is that **INT-CTXT prevents forgery** (so any ciphertext the adversary submits to a decryption oracle must have been seen before), while **IND-CPA provides confidentiality** for the encryption of chosen plaintexts. Together, they ensure that the AE scheme resists both eavesdropping and active tampering.
